"""Exact controls for first-nonzero projections. No cryptographic instances."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from check_prefix import emit


def first(x):
    return next((a for a in x if a!=0),0)


def kernel(x,n):
    r=len(x)
    row=defaultdict(Q)
    row[x]=1-Q(r,2*n)
    for i in range(r):
        old=x[i:i+2]
        opts=[a for a in product((-1,0,1),repeat=len(old))
              if len(old)==1 or first(old)==first(a)]
        if len(old)==2:
            assert len(opts)==(4 if first(old) else 1)
        for a in opts:
            row[x[:i]+a+x[i+len(old):]]+=Q(1,2*n*len(opts))
    return dict(row)


def prefix(n,r):
    words=list(product((-1,0,1),repeat=r))
    K={x:kernel(x,n) for x in words}
    sign={x:first(x) for x in words}
    energy=Q()
    for x,row in K.items():
        assert sum(row.values())==1
        for y,p in row.items():
            assert K[y][x]==p
            energy+=p*(sign[x]-sign[y])**2/(2*len(words))
    assert energy==Q(1,n*3**r)
    def step(v):
        return {x:sum(w*v[y] for y,w in row.items()) for x,row in K.items()}
    z=(0,)*(r-1)+(1,)
    p={x:Q(x==z) for x in words}
    for _ in range(r*n):
        p=step(p)
    assert min(p.values())>=Q(1,128**r)
    f=sign
    for _ in range(5):
        h=step(f)
        gap=sum(sign[x]*(f[x]-h[x]) for x in words)/len(words)
        assert gap>=Q(1,4*r*n*128**(2*r))
        f=h
    emit("prefix classes, reverse access and energy",n=n,r=r,words=len(words),energy=str(energy))


if __name__=="__main__":
    for r in range(2,6):
        prefix(2*r,r)
    for n in range(4,193):
        assert Q(1,8)*(1-Q(3,2*n))**(n-1)>=Q(1,128)
        assert (1-Q(1,n))**n>=Q(1,128)
        assert Q(1,6)*(1-Q(1,n))**(n-1)>=Q(1,128)
    emit("frozen interval, move and final-site proposal bounds",cases=189)
