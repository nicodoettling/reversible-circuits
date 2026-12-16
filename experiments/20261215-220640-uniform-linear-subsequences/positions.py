"""Uniform identity position sets. Rightmost first, zero-based indices.

certified uses an exact envelope for every host. The lighter arbitrary-order
method uses a specified cap and may have clipping bias. It only needs draws
of fresh uniform short words. No local chain occurs in either method.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, isqrt, lcm
from pathlib import Path
import importlib.util
import sys

# Reuse the previously checked cycle-type recurrence and factorial fallback.
path = Path(__file__).resolve().parents[1] / '20261215-184458-short-identity-extraction/sampler.py'
spec = importlib.util.spec_from_file_location('short_reference', path)
short = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = short
spec.loader.exec_module(short)


def edges(n):
    return tuple(combinations(range(n), 2))


def draw(weights, rng):
    den = lcm(*(x.denominator for x in weights))
    return short.choose([x.numerator*(den//x.denominator) for x in weights], rng)


def flip(x, rng):
    assert 0 <= x <= 1
    return rng.randrange(x.denominator) < x.numerator


def swap(t, a):
    return t[1] if a == t[0] else t[0] if a == t[1] else a


def conj(t, x):
    return short.edge(swap(t, x[0]), swap(t, x[1]))


def replace_pair(w, i, j, t):
    """Replace two copies of b by t and conjugate the intervening factors."""
    i,j = sorted((i,j))
    b = w[i]
    assert b == w[j]
    return w[:i]+(t,)+tuple(conj(t,conj(b,x)) for x in w[i+1:j])+(t,)+w[j+1:]


def pop(w, i):
    """Pass the selected letter to the front, then erase it."""
    return tuple(conj(w[i],x) for x in w[:i])+w[i+1:]


def emissions(n, w):
    """Yield (weight, emitted letter, residual). The weights need not sum to one."""
    r, d = len(w), n*(n-1)//2
    indexed = defaultdict(list)
    for i,b in enumerate(w):
        indexed[b].append(i)
    for i,b in enumerate(w):
        pos = indexed[b]
        if len(pos)==1 or r>d:
            yield F(1,r),b,pop(w,i)
        elif len(pos)==2:
            j=pos[1] if i==pos[0] else pos[0]
            lo,hi=sorted(pos)
            # Letters excluded in the reverse choice of a fresh pair.
            counts=Counter(w[:lo]+w[hi+1:])
            counts.update(conj(b,x) for x in w[lo+1:hi])
            fresh=d-len(counts)
            for t in edges(n):
                x=replace_pair(w,i,j,t)
                yield F(1,r*fresh*(1+counts[t])),t,pop(x,i)


def insertions(n, host, used, lo=0, hi=None):
    """Group available positions by the change they cause to the current product."""
    if hi is None:
        hi=len(host)
    p=list(range(n))
    out=defaultdict(list)
    for j in range(hi-1,lo-1,-1):
        a,b=host[j]
        if j in used:
            # p is the inverse of the product of used letters to the right.
            p[a],p[b]=p[b],p[a]
        else:
            out[short.edge(p[a],p[b])].append(j)
    return out


class BridgeCounts:
    """One cycle-type table for all products of all lengths up to m."""
    def __init__(self,n,m):
        self.n, self.m = n,m
        self.e=tuple(range(n))
        self.abc=edges(n)
        self.d=len(self.abc)
        self.tail=short.Tail(n,m,self.e,self.e)
        self.mass=self.tail.count
        self.hit=F(self.mass,self.d**m)

    def word(self,rng):
        return self.tail.sample(rng)

    def advance(self,p,t):
        q=list(p)
        a,b=t
        q[a],q[b]=q[b],q[a]
        return tuple(q)

    def weights(self,p,r):
        den=self.tail.table[r][short.cycle_type(p)]
        assert den
        for t in self.abc:
            q=self.advance(p,t)
            num=self.tail.table[r-1][short.cycle_type(q)]
            if num:
                yield F(num,den),t,q


def light_trial(n, host, word, cap, rng):
    """One trial with an independent uniform word. Return mask or None, and weight."""
    M, d, w=len(host),n*(n-1)//2,word
    used=set()
    z=F(1)
    while w:
        choices=insertions(n,host,used)
        row=[(a*len(choices[t]),t,v) for a,t,v in emissions(n,w) if choices.get(t)]
        if not row:
            return None,F(0)
        weights=[e[0] for e in row]
        z*=F(d,M-len(used))*sum(weights)
        _,t,w=row[draw(weights,rng)]
        used.add(rng.choice(choices[t]))
    mask=tuple(sorted(used))
    return (mask if flip(min(1,z/cap),rng) else None),z


def light(n,host,m,draw_word,rng,cap,tries):
    """Limited retries on this same host. Approximate unless the cap dominates."""
    if m<0 or m%2 or m>len(host):
        return None
    if cap<1:
        raise ValueError('cap must be at least one')
    for _ in range(tries):
        word=draw_word()
        if len(word)!=m or short.product(n,word)!=tuple(range(n)):
            raise ValueError('invalid bridge draw')
        mask,_=light_trial(n,host,word,F(cap),rng)
        if mask is not None:
            return mask
    return None


def top_bound(counts,r,d):
    # p(t) <= (1+r/sqrt(d))/r, rounded conservatively.
    s=max(1,(r*isqrt(d))//(isqrt(d)+r))
    sizes=sorted((len(v) for v in counts.values()),reverse=True)
    return F(sum(sizes[:s]),s)


class Certified:
    """Count envelopes using unordered selections within consecutive blocks.

    Each block has a fixed number of selected ranks. The last selected
    position of each block is a delimiter. It is processed last.
    """
    def __init__(self,n,host,m,b,table=None):
        if n<2 or b<1 or m<0 or m%2 or len(host)<m:
            raise ValueError('infeasible parameters')
        self.n,self.host,self.m,self.b=n,tuple(host),m,b
        self.M=len(host)
        self.table=table if table is not None else BridgeCounts(n,m)
        self.d=self.table.d
        self.parts=[min(b,m-i) for i in range(0,m,b)]
        self.layers=[]
        # U indexed by (number of selected ranks still to fill, first usable site).
        tail={i:F(1) for i in range(self.M+1)}
        r=0
        for size in reversed(self.parts):
            r+=size
            layer={}
            for lo in range(m-r,self.M-r+1):
                options=[]
                for end in range(lo+size-1,self.M-(r-size)):
                    caps=self.block_caps(lo,end,size,r)
                    # All (size-1)! orders spell the same selected subset.
                    u=tail[end+1]/factorial(size-1)
                    for c in caps:
                        u*=c
                    options.append((u,end,caps))
                layer[lo]=options
            self.layers.append(layer)
            tail={lo:sum(x[0] for x in options) for lo,options in layer.items()}
        self.layers.reverse()
        self.bound=tail[0]

    def block_caps(self,lo,end,size,r):
        caps=[]
        for k in range(size-1):
            caps.append(max(top_bound(insertions(self.n,self.host,set(js),lo,end),
                                      r-k,self.d) for js in combinations(range(lo,end),k)))
        # A forced final position has probability at most one.
        return caps+[F(1)]

    def trial(self,rng):
        p,r,lo=self.table.e,self.m,0
        mask=[]
        for layer in self.layers:
            options=layer[lo]
            _,end,caps=options[draw([x[0] for x in options],rng)]
            used=set()
            for k,cap in enumerate(caps):
                opts=({self.host[end]:[end]} if k==len(caps)-1 else
                      insertions(self.n,self.host,used,lo,end))
                row=[(a*len(opts[t]),t,q) for a,t,q in self.table.weights(p,r) if t in opts]
                weights=[e[0] for e in row]
                if not row or not flip(sum(weights)/cap,rng):
                    return None
                _,t,p=row[draw(weights,rng)]
                used.add(rng.choice(opts[t]))
                r-=1
            mask.extend(sorted(used))
            lo=end+1
        assert p==self.table.e
        return tuple(mask)

    def sample(self,rng,attempts=None):
        if attempts is None:
            # With X at least one quarter of its reference mean the fallback
            # probability is exponentially small. The cap for computing time
            # on atypical hosts is the exact witness DP cost.
            ratio=self.bound*self.d**self.m/comb(self.M,self.m)
            limit=4*self.M**2*max(1,-(-ratio.numerator//ratio.denominator))
            attempts=min(limit,factorial(self.n))
        for _ in range(attempts):
            z=self.trial(rng)
            if z is not None:
                return z
        return short.uniform_witness(self.n,self.host,self.m,rng)


def exact(n,host,m,rng,b=None):
    """Always exact on this host. None precisely when no witness exists."""
    if m<0 or m%2 or m>len(host):
        return None
    if not m:
        return ()
    if n==2:
        return tuple(sorted(rng.sample(range(len(host)),m)))
    if b is None:
        if n<=6:
            # At bounded degree the exact skip/take table is polynomial in M
            # and avoids enumerating position subsets even on long hosts.
            return short.uniform_witness(n,host,m,rng)
        L=max(1,n.bit_length())
        if len(host)>=n**3*m:
            b=1+isqrt(n)
        else:
            b=1
            while b**3*L<n*n:
                b+=1
    return Certified(n,host,m,b).sample(rng)


def support_ceiling(n,m,v):
    """Integer upper bound on the number of identities on exactly v of n labels."""
    k=(v+1)//2
    return comb(n,v)*comb(m,k)*v**k*comb(v,2)**(m-k)


class ShortSource:
    """Lazy support-size rejection, followed by full-support cycle decoding.

    The proposal uses exact sizes for all but a provably light tail.
    No precomputed connected counts or real-valued arithmetic are needed.
    """
    def __init__(self,n,m):
        if n<2 or m<2 or m%2:
            raise ValueError('positive even identity length required')
        self.n,self.m=n,m
        s=min(n,max(2,m//n.bit_length()))
        self.tables={}
        self.vs=list(range(2,min(m,n)+1))
        self.uppers=[]
        for v in self.vs:
            u=support_ceiling(n,m,v)
            if (u<<m)*factorial(s)>=comb(s,2)**m:
                u=comb(n,v)*self.full_count(tuple(range(v)),v,m)
            self.uppers.append(u)

    def full_count(self,p,left,r):
        # The 'left' vertices still to hit are fixed points of p.
        shape=short.cycle_type(p)
        u=len(p)
        value=0
        for j in range(left+1):
            v=u-j
            if v<2:
                z=int(r==0)
            else:
                if v not in self.tables:
                    self.tables[v]=BridgeCounts(v,self.m)
                z=self.tables[v].tail.table[r][shape[j:]]
            value+=(-1)**j*comb(left,j)*z
        assert value>=0
        return value

    def word(self,rng):
        while True:
            i=short.choose(self.uppers,rng)
            v=self.vs[i]
            p=tuple(range(v))
            exact_mass=comb(self.n,v)*self.full_count(p,v,self.m)
            assert exact_mass<=self.uppers[i]
            if rng.randrange(self.uppers[i])<exact_mass:
                break
        labels=sorted(rng.sample(range(self.n),v))
        unused=set(range(v))
        T=self.tables[v]
        out=[]
        for r in range(self.m-1,-1,-1):
            row=[]
            for a,b in T.abc:
                q=T.advance(p,(a,b))
                row.append(self.full_count(q,len(unused-{a,b}),r))
            a,b=T.abc[short.choose(row,rng)]
            p=T.advance(p,(a,b))
            unused.difference_update((a,b))
            out.append((labels[a],labels[b]))
        assert not unused and p==T.e
        return tuple(out)


def typical(n,host,m,rng):
    """Fast version for the long random host schedules, cap N and N^2 trials.

    May return None. See the proof for exceptional hosts and clipping bias.
    """
    if n<2 or m<0 or m%2 or m>len(host):
        return None
    if not m:
        return ()
    if n==2:
        return tuple(sorted(rng.sample(range(len(host)),m)))
    if m==2:
        return short.uniform_witness(n,host,m,rng)
    source=ShortSource(n,m)
    return light(n,host,m,lambda:source.word(rng),rng,n,n*n)
