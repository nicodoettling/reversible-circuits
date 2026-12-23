"""Finite identities for the clock comparison, using full rational transition laws."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb
import json
import sys


def report(**record):
    print(json.dumps(record, sort_keys=True, default=str), flush=True)


def signature(word):
    # Three positive Toffolis. A letter gives its target.
    def act(s):
        for j in reversed(word):
            if (s | 1<<j) == 7:
                s ^= 1<<j
        return s
    return tuple(map(act, range(8)))


class Chain:
    def __init__(self,m):
        self.m = m
        self.w = m-3
        self.words = list(product(range(3),repeat=m))
        self.n = len(self.words)
        self.R = []
        for j in range(self.w):
            groups = defaultdict(list)
            for a,x in enumerate(self.words):
                groups[x[:j],signature(x[j:j+4]),x[j+4:]].append(a)
            row = [None]*self.n
            for g in groups.values():
                for x in g:
                    row[x] = g
                    assert signature(self.words[x])==signature(self.words[g[0]])
            self.R.append(row)
        self.blocks = []
        for i in range(self.w):
            self.blocks.append([g for j,g in enumerate(self.R[i]) if j==g[0]])

    def proj(self,u,i):
        out = [None]*self.n
        for g in self.blocks[i]:
            val = Q(sum(u[x] for x in g), len(g))
            for x in g:
                out[x] = val
        return out

    def redraw(self,u):
        return [Q(sum(row),self.w) for row in zip(*(self.proj(u,i) for i in range(self.w)))]

    def step(self,u):
        return [Q(a+b,2) for a,b in zip(u,self.redraw(u))]

    def powers(self,u,t):
        out = [u]
        for _ in range(t):
            out.append(self.step(out[-1]))
        return out


def checks(m):
    chain = Chain(m)
    n,w = chain.n,chain.w
    # Finite quadratic identities for real functions, never estimating security.
    dot = lambda u,v: Q(sum(a*b for a,b in zip(u,v)),n)
    tests = 0
    bitchecks = 0
    cases = 0
    for j in range(5):
        a = [int((i*17+j*i*i+3*j)%13<5) for i in range(n)]
        b = [int((i*i+17*j*i+3)%19<8) for i in range(n)]
        p = chain.powers(b,10)
        v = [dot(b,t) for t in p]
        for T in (0,1,2,4):
            for h in range(1,T+1):
                mag = 0
                for i in range(w):
                    diff = [u-y for u,y in zip(p[T],chain.proj(p[T],i))]
                    assert dot(a,diff)**2 <= dot(diff,diff)
                    assert h*dot(diff,diff) <= 2*w*(v[T]-v[T+h])
                    mag += dot(diff,diff)
                    cases += 1
                assert h*mag <= 2*w*(v[T]-v[T+h])
            for seq in product((0,1), repeat=T+1):
                for i in range(T+1):
                    alt = b
                    for k in range(T+1):
                        if k==i or seq[k]:
                            alt = chain.redraw(alt)
                    z = b
                    for _ in range(sum(seq)+1-seq[i]):
                        z = chain.redraw(z)
                    assert alt==z
                    bitchecks += 1
            base = dot(a,p[T])
            assert (base+dot(a,chain.redraw(p[T])))/2 == dot(a,p[T+1])
            for h in (1,2):
                for r in (1,2,3):
                    g = [[u-y for u,y in zip(a,chain.proj(a,i))] for i in range(w)]
                    B = [sum(dot(p[T+h*l],u) for u in g)/w for l in range(r+1)]
                    s0 = sum(B[:r])/2
                    s1 = sum(Q(r-1-l,2*r)*(B[l]-B[l+1]) for l in range(r))
                    assert 2*(s0/r+s1)==B[0]
                    tests += 1
    report(test='kernels', m=m,n=n,w=w,bitchecks=bitchecks, gram_checks=cases,
           time_identities=tests)


def literal():
    # Independently enumerate a nontrivial product class, fixing each possible y.
    chain = Chain(5)
    groups = defaultdict(list)
    for i,x in enumerate(chain.words):
        groups[signature(x)].append(i)
    cell = min((c for c in groups.values() if len(c)>=8),key=len)
    # Reverse sampling given the successor tests exchangeability on every fiber.
    count = 0
    for y,k,i in product(cell,cell,range(2)):
        g = chain.R[i][k]
        f = lambda z: int((z*7+z*y+3*y+i)%11<6)
        dist = Counter(f(a)-f(b) for a,b in product(g,repeat=2))
        assert dist[-1]==dist[1] and sum(dist.values())==len(g)**2
        count += len(g)**2
    # Propagate path masses and scores including all choices of the spare rank.
    # Work in one invariant cell; stationarity and reversal hold there as well.
    def transitions(x):
        yield (x,None,None,Q(1,2))
        for i in range(2):
            g = chain.R[i][x]
            for a,b in product(g,repeat=2):
                yield (a,b,i,Q(1,4*len(g)**2))
    kernel = {x:list(transitions(x)) for x in cell}
    for x in cell:
        assert sum(p for a,b,i,p in kernel[x])==1
    mass = {(i,i):Q(1,len(cell)) for i in cell}
    # f is a fixed table for an algebraic identity.
    bit = lambda a,i,y: int((7*a*a+a*y+11*i*y+5*i)%13<6)
    signed = []
    launches = {}
    for t in range(7):
        if t in (1,3):
            launches[t] = mass.copy()
        value = 0
        for (x,y),p in mass.items():
            for i in range(2):
                g = chain.R[i][x]
                value += p*(bit(x,i,y)-Q(sum(bit(a,i,y) for a in g),len(g)))/2
        signed.append(value)
        nxt = Counter()
        for (x,y),p in mass.items():
            nxt[x,y] += p/2
            for i in range(2):
                g = chain.R[i][y]
                for a in g:
                    nxt[x,a] += p/(4*len(g))
        mass = dict(nxt)
    sums = {}
    for base,init in launches.items():
        obs = init
        for j in range(3):
            nxt = Counter()
            dif = Q(0)
            for (x,y),p in obs.items():
                for a,b,i,weight in kernel[x]:
                    nxt[a,y] += p*weight
                    if i is not None:
                        dif += p*weight*(bit(x,i,y)-bit(b,i,y))
            assert 2*dif==signed[base+j]
            sums[base,j] = dif
            obs = nxt
    assert signed[1]==sums[1,0]+sums[1,2]+sums[1,0]-sums[3,0]
    report(test='literal',m=5,cell=len(cell),reverse_pairs=count,
           signed_nontrivial=any(signed),marginals=len(sums))


if __name__ == '__main__':
    report(test='metadata', version=sys.version.split()[0], seed=None,
           base_commit='2fd03c2d382715024983f6dbe1bc3a86f889259d')
    for m in (4,5):
        checks(m)
    literal()
