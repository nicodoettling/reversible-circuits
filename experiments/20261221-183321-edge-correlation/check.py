"""Finite exact identities behind the edge-feature bounds."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb, prod
import json


def report(**record):
    print(json.dumps(record, sort_keys=True, default=str))


def clipped(base, h, tests):
    eps=Q(1,64)
    def dot(g,f):
        return sum(a*x*y for a,x,y in zip(base,g,f))
    def diff(g,f):
        return [x-y for x,y in zip(g,f)]
    def norm(g):
        return dot(g,g)
    def clip(x):
        return max(-Q(1,4),min(Q(1,4),x))
    g=[Q(0)]*len(h)
    h0=list(map(clip,h))
    ones=[1]*len(h)
    assert dot(ones,h)==0
    count=0
    while True:
        candidates=tests+[ones,g]
        f=max(candidates,key=lambda x:abs(dot(x,diff(h0,g))))
        val=dot(f,diff(h0,g))
        if abs(val)<=eps:
            break
        nxt=[clip(x+(eps if val>0 else -eps)*y) for x,y in zip(g,f)]
        assert norm(diff(h0,nxt))<=norm(diff(h0,g))-eps**2
        g=nxt
        count+=1
        assert count<=1/eps**2
    u=[x-dot(g,ones) for x in g]
    tail=sum(p*abs(x-y) for p,x,y in zip(base,h,h0))
    assert dot(u,ones)==0 and max(map(abs,u))<=Q(1,2)
    assert all(abs(dot(diff(h,u),f))<=2*(eps+tail) for f in candidates)
    r=dot(h,u)**2/norm(u) if norm(u) else Q()
    assert norm(u)<=r+2*(eps+tail)
    report(test='bounded_proxy',moves=count,letters=len(base),residual_energy=norm(diff(h,u)),
           feature_power=r,tail=tail)


def graph(m, v):
    edges=list(combinations(range(m),2))
    cycles=list(combinations(range(m),3))
    def tm(t):
        return list(combinations(t,2))
    ratio=sum(prod(1+v*x[i]*x[j] for i,j in edges)
              for x in product((-1,1),repeat=m))/2**m
    # +/-1 symmetric edge alphabet with conditional expectation a times the sign.
    # Square the null density for an independent confirmation at small sizes.
    a=Q(1,4)
    if m<=4:
        assert v==a*a
        sec=Q(0)
        triangle=triangle2=Q(0)
        for w in product((-1,1),repeat=len(edges)):
            wt=dict(zip(edges,w))
            den=sum(prod(1+a*x[i]*x[j]*wt[i,j] for i,j in edges)
                    for x in product((-1,1),repeat=m))/2**m
            sec+=den**2/2**len(edges)
            stat=sum(prod(wt[e] for e in tm(t)) for t in cycles)
            triangle+=den*stat/2**len(edges)
            triangle2+=den*stat**2/2**len(edges)
        assert sec==ratio
        assert triangle==len(cycles)*a**3
        assert triangle2-triangle**2==len(cycles)*(1-a**6)+len(edges)*(m-2)*(m-3)*a**4*(1-a**2)
    assert ratio>=1
    # A globally complemented label vector is identified with the original.
    for x in product((-1,1),repeat=m):
        y=[tuple(a*(-1 if j==i else 1) for j,a in enumerate(x)) for i in range(m)]
        assert len({tuple(a*b[0] for a in b) for b in y})==m
        for z in y:
            assert sum(x[i]*x[j]!=z[i]*z[j] for i,j in edges)==m-1
    report(test='second_moment',vertices=m,chi_square=ratio-1,flip_neighbors=m)


def trace(m,k):
    counts=Counter()
    for seq in product(range(m),repeat=2*k):
        if any(x==y for x,y in zip(seq,seq[1:]+seq[:1])):
            continue
        edge=Counter(tuple(sorted((x,y))) for x,y in zip(seq,seq[1:]+seq[:1]))
        if min(edge.values())<2:
            continue
        v=len(set(seq))
        assert v-1<=len(edge)<=k
        counts[v]+=1
    for v,n in counts.items():
        assert n<=m**v*4**k*(2*k)**(2*k-v+1)
    report(test='even_walks',vertices=m,power=2*k,walks=dict(counts))


if __name__=='__main__':
    tests=list(product((0,1),repeat=4))
    clipped([Q(1,4)]*4,[Q(-1,4),Q(1,4),Q(-1,5),Q(1,5)],tests)
    clipped([Q(1,2),Q(1,4),Q(1,8),Q(1,8)],[Q(0),Q(1,4),Q(-1,4),Q(-1,4)],tests[:5])
    clipped([Q(1,4)]*4,[Q(-1,3),Q(1,3),Q(0),Q(0)],tests)
    clipped([Q(1,4)]*4,[Q(-1,1024),Q(1,1024),Q(0),Q(0)],tests)
    for m in (3,4,5,7,9):
        graph(m,Q(1,16))
    for m,k in [(2,1),(3,2),(4,3),(4,4)]:
        trace(m,k)
