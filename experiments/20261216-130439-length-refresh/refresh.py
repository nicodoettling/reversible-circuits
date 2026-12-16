"""Independent refresh branches for rightmost-first identity words.

Sparse state is an explicit tuple of edges on 0,...,n-1. Code ranks are
zero-based. The reference intentionally favors exactness over speed.
"""
from functools import lru_cache
from itertools import product, combinations
from math import comb, isqrt
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(1, str(Path(__file__).resolve().parents[1] /
                       '20261216-114740-reversible-cap-jump'))
from connected import Connected
from small_support import Tables
import jump
from flagged import direct  # Section 22 backend


@lru_cache(maxsize=2)
def six(v):
    assert v in (3, 4)
    labels = tuple(range(v))
    return tuple(w for w in product(combinations(labels, 2), repeat=6)
                 if direct.product(v, w) == labels
                 and len(jump.tree_positions(w)) == v-1)


def slots(k, v):
    if k == 3 and v in (3, 4):
        return len(six(v))
    return jump.component_size(k, v)


def piece(labels, k, rank):
    if k == 3 and len(labels) in (3, 4):
        return tuple((labels[a], labels[b]) for a,b in six(len(labels))[rank])
    return jump.component(labels, k, rank)


class Code:
    """One index for every word, plus detectable unused indices."""
    def __init__(self, n, length, exact_limit=None, support_limit=None):
        if n < 2 or length < 0 or length % 2:
            raise ValueError('require n>=2 and nonnegative even length')
        self.n, self.h = n, length//2
        limit = n.bit_length()
        self.limit = limit if exact_limit is None else min(limit,exact_limit)
        self.small = Connected()
        cap = limit**2
        self.support_limit = cap if support_limit is None else min(support_limit,cap)
        self.full = Tables()
        self.use_full = set()
        self.store = {}
        self.mass = {(u,0): 1 for u in range(n+1)}
        for j in range(1, self.h+1):
            for u in range(n+1):
                self.mass[u,j] = sum(b for _,_,b in self.choices(u,j))
        self.size = self.mass[n,self.h]
        self.bits = (self.size-1).bit_length()

    def width(self,k,v):
        if (k,v) not in self.store:
            self.store[k,v] = (self.small.size(v,2*k) if v<=self.limit and k>=4
                               else slots(k,v))
            if k>=4 and self.limit<v<=self.support_limit and v>=3:
                size = self.full.required((1,)*v,2*k,v)
                if size<self.store[k,v]:
                    self.store[k,v] = size
                    self.use_full.add((k,v))
        return self.store[k,v]

    def full_piece(self,group,k,c):
        # The old decoder restricted the first letter. Use just its
        # first slice and transport it to any desired first letter.
        v = len(group)
        index, rest = divmod(c,self.width(k,v)//comb(v,2))
        w = self.full.decode(group,2*k,v,rest,jump.choose)
        if len(jump.groups(w)) != 1:
            return None
        first = tuple(combinations(group,2))[index]
        src = sorted(set(w[0])-set(first))
        dst = sorted(set(first)-set(w[0]))
        swap = dict(zip(src+dst,dst+src))
        return tuple(jump.edge(swap.get(x,x),swap.get(y,y)) for x,y in w)


    def choices(self, u, j):
        for k in range(1, j+1):
            ways = comb(2*j-1,2*k-1)
            for v in range(2,min(k+1,u)+1):
                b = self.mass[u-v,j-k]
                if b:
                    yield k,v,ways*comb(u,v)*self.width(k,v)*b

    def decode(self, i):
        if i < 0 or i >= self.size:
            return None
        u, j = self.n, self.h
        labels = tuple(range(u))
        pos = tuple(range(2*j))
        out = [None]*(2*j)
        while j:
            for k,v,count in self.choices(u,j):
                if i < count:
                    break
                i -= count
            else:
                raise ArithmeticError('inconsistent code size')
            local,i = divmod(i,self.mass[u-v,j-k])
            local,c = divmod(local,self.width(k,v))
            start,l = divmod(local,comb(u,v))
            group = jump.choose(labels,v,l)
            where = (pos[0],)+jump.choose(pos[1:],2*k-1,start)
            if (k,v) in self.use_full:
                w = self.full_piece(group,k,c)
            elif v<=self.limit and k>=4:
                w = self.small.decode(group,2*k,c)
            else:
                w = piece(group,k,c)
            if w is None:
                return None
            for site,t in zip(where,w):
                out[site] = t
            labels = tuple(x for x in labels if x not in group)
            pos = tuple(x for x in pos if x not in where)
            u,j = u-v,j-k
        return tuple(out)

    def trial(self, rng):
        return self.decode(rng.getrandbits(self.bits))

    def sample(self, rng):
        while True:
            w = self.trial(rng)
            if w is not None:
                return w


def count_table(n, limit):
    """C(v,2j), Z(v,2j) using (SC.2) and the component of slot one."""
    h = limit//2
    C = [[0]*(h+1) for _ in range(n+1)]
    C[1][0] = 1
    Z = [[1]+[0]*h for _ in range(n+1)]
    # Binomial convolution of even exponential generating functions.
    bc = [[comb(2*k,2*i) for i in range(k+1)] for k in range(h+1)]
    for v in range(2,min(n,h+1)+1):
        for a in range(1,v):
            b = v-a
            factor = 2*comb(v,a)*a*b*b
            powers = [0]+[a**(2*i) for i in range(1,h+1)]
            for j in range(v-2,h):
                t = factor*sum(bc[j][i]*C[a][i]*C[b][j-i]
                               for i in range(a-1,j-b+2))
                if t:
                    for k in range(j+1,h+1):
                        C[v][k] += t*bc[k][j]*powers[k-j]
        for k in range(v-1,h+1):
            C[v][k], rem = divmod(C[v][k], v*v*(v-1))
            assert not rem
    for v in range(2,n+1):
        for k in range(1,h+1):
            Z[v][k] = sum(comb(2*k-1,2*j-1)*comb(v,s)*C[s][j]*Z[v-s][k-j]
                          for j in range(1,k+1) for s in range(2,min(v,j+1)+1))
    return C,Z


def floor_cuberoot(x):
    a,b = 0,x+1
    while b-a>1:
        y=(a+b)//2
        if y**3<=x:
            a=y
        else:
            b=y
    return a


def basic_bounds(n):
    l = n.bit_length()
    s = 2*(floor_cuberoot(n*n*l**4)//12)
    root = isqrt(n-1)+1
    B = direct.threshold(n)
    return max(2,s-2*root),s,B,B+2*root*l*l


@lru_cache(maxsize=32)
def bounds(n):
    # The code cutoffs depend on n alone. One table covers all smaller
    # lengths with the same per-component policies.
    l = n.bit_length()
    limit = 2*(floor_cuberoot(n*n*l**4)//10)
    Z = count_table(n,limit)[1][n]
    table = Code(n,limit)
    s = 0
    for j in range(1,limit//2+1):
        if table.mass[n,j]>2*Z[j]:
            break
        s = 2*j
    root = isqrt(n-1)+1
    B = direct.threshold(n)
    return max(2,s-2*root),s,B,B+2*root*l*l


def weights(counts, fraction):
    """Integer weights proportional to Z_(a+2j) z^j at rational z."""
    p,q = fraction.numerator, fraction.denominator
    return [c*p**i*q**(len(counts)-1-i) for i,c in enumerate(counts)]


def select(w, num, denom):
    total = sum(w)*num
    acc = 0
    for j,c in enumerate(w):
        acc += c*denom
        if acc > total:
            return j
    return len(w)-1


class Lengths:
    """Gibbs law at an integer or rational mean. No floating point."""
    def __init__(self, a, counts, mean):
        self.a, self.counts = a, tuple(counts)
        self.mean = Fraction(mean)
        if a<0 or a%2 or not counts or min(counts)<=0:
            raise ValueError('bad length interval')
        if not a <= self.mean <= a+2*(len(counts)-1):
            raise ValueError('infeasible mean')
        self.degenerate = (self.mean in (a,a+2*(len(counts)-1)))
        if not self.degenerate:
            self.lo,self.hi = Fraction(0),Fraction(1)
            while self.residual(self.hi)<0:
                self.hi *= 2

    def residual(self, z):
        x,y = self.mean.numerator,self.mean.denominator
        return sum(((self.a+2*i)*y-x)*c for i,c in enumerate(weights(self.counts,z)))

    def refine(self):
        z = (self.lo+self.hi)/2
        e = self.residual(z)
        if e <= 0:
            self.lo = z
        if e >= 0:
            self.hi = z

    def sample(self, rng):
        if self.degenerate:
            return int(self.mean)
        # Keep the initial bracket independent of the random threshold.
        lo,hi = self.lo,self.hi
        num,den = 0,1
        while True:
            num = 2*num+rng.getrandbits(1)
            den *= 2
            z = (lo+hi)/2
            e = self.residual(z)
            if e <= 0:
                lo = z
            if e >= 0:
                hi = z
            i = select(weights(self.counts,lo),num,den)
            j = select(weights(self.counts,hi),num+1,den)
            if i==j:
                return self.a+2*i


class Mean:
    """Full support in the missing interval, nearest lengths elsewhere."""
    def __init__(self,n,mean,lower=None):
        if n<2 or mean<0:
            raise ValueError('invalid degree or mean')
        self.n = n
        mu = Fraction(mean)
        a,self.s,self.B,b = bounds(n)
        if lower is not None:
            if lower<0 or lower>a or lower%2:
                raise ValueError('lower must be even and at most the default lower bound')
            a=lower
        if lower is not None or max(2,self.s)<mu<self.B:
            _,Z = count_table(n,b)
            self.law = Lengths(a,Z[n][a//2:b//2+1],mu)
        else:
            a = 2*(mu//2)
            # On two adjacent lengths the mean fixes both probabilities.
            self.law = Lengths(a,[1,1],mu)

    def at_length(self,r,rng):
        if r<=self.s:
            return Code(self.n,r).sample(rng)
        # Below B the reference bridge routine uses the full cycle table.
        return direct.bridge(self.n,r,tuple(range(self.n)),rng)

    def sample(self,rng):
        return self.at_length(self.law.sample(rng),rng)


def step(w, source, rng, thin_bits=0):
    """Half hold, quarter pair, quarter refresh thinned by 2^-thin_bits.

    source is a Code or a Mean. Supply a valid word from its state space.
    """
    branch = rng.getrandbits(2)
    if branch < 2:
        return w
    if branch == 2:
        if not w:
            return w
        i = rng.randrange(len(w)-1)
        a,b = w[i:i+2]
        if a==b:
            x,y = rng.randrange(source.n),rng.randrange(source.n-1)
            pair = (jump.edge(x, y+(y>=x)),)*2
        else:
            opts = jump.pairs((),a,b)
            pair = opts[rng.randrange(len(opts))]
        return w[:i]+pair+w[i+2:]
    if any(rng.getrandbits(1) for _ in range(thin_bits)):
        return w
    y = source.trial(rng) if isinstance(source,Code) else source.sample(rng)
    return w if y is None else y
