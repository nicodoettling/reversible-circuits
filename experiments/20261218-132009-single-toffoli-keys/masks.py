"""Finite permutation reference model. Rightmost factor acts first.
The tables in this file are intentionally explicit. They are for small domains.
"""
from itertools import combinations
from collections import deque


def ident(n):
    return tuple(range(1 << n))


def compose(a,b):
    return tuple(a[x] for x in b)


def inverse(a):
    t = [0]*len(a)
    for i,x in enumerate(a):
        t[x] = i
    return tuple(t)


def value(word,e):
    y = e
    for a in word:
        y = compose(y,a)
    return y


def toff(n,c,d,t):
    assert len({c,d,t})==3 and min(c,d,t)>=0 and max(c,d,t)<n
    return tuple(i ^ (((i >> c) & (i >> d) & 1) << t) for i in ident(n))


def gates(n,S=None):
    if S is None:
        S=range(n)
    return tuple(toff(n,i,j,k) for k in sorted(S)
                 for i,j in combinations(sorted(set(S)-{k}),2))


def subwords(gens,e):
    """Breadth first. First representative per local product."""
    q=deque([e])
    words={e:()}
    while q:
        x=q.popleft()
        for i,g in enumerate(gens):
            y=compose(x,g)
            if y not in words:
                q.append(y)
                words[y]=words[x]+(i,)
    return words


def factors(w,cuts,e):
    assert len(w)==len(cuts)+1
    a=e
    out=[]
    for g,b in zip(w,(*cuts,e),strict=True):
        out.append(compose(inverse(a),compose(g,b)))
        a=b
    return tuple(out)


def transfer(w,v,cuts,e):
    """Return unique changes d_i=prefix(w)^-1 prefix(v) and d_i^-1 k_i."""
    assert len(w)==len(v)==len(cuts)+1
    d=e
    shifts=[]
    for x,y in zip(w,v,strict=True):
        d=compose(inverse(x),compose(d,y))
        shifts.append(d)
    assert shifts.pop()==e
    return tuple(shifts),tuple(compose(inverse(d),k) for d,k in zip(shifts,cuts,strict=True))


def slots(wire_sets,r=4):
    """Public supports at internal cuts, zero-based half-open slices."""
    return tuple(frozenset().union(*wire_sets[max(0,i-r+1):i+r-1])
                 for i in range(1,len(wire_sets)))


def collapse(w,e,center=False):
    """For each step return the cut, generator and new tuple of blocks."""
    x=list(w)
    assert len(x)==4
    schedule=[(2,1),(1,1),(2,1),(0,1),(1,1),(2,1)]
    if center:
        schedule=[(0,1),(1,-1),(2,-1),(1,-1)]
    for i,direction in schedule:
        j=i if direction==1 else i+1
        g=x[j]
        x[i],x[i+1]=compose(x[i],g),compose(g,x[i+1])
        assert x[j]==e
        yield i,g,tuple(x)


def partial(g,step):
    """Disjoint swaps ordered by lower endpoint. Return every prefix."""
    pairs=[(x,y) for x,y in enumerate(g) if x<y]
    assert len(pairs)%step==0
    d=list(range(len(g)))
    yield tuple(d)
    for i in range(0,len(pairs),step):
        for a,b in pairs[i:i+step]:
            assert g[b]==a
            d[a],d[b]=b,a
        yield tuple(d)


def mono(n,C,t):
    """Synthesize a positive monomial toggle using any dirty spare."""
    if len(C)==2:
        return (toff(n,*C,t),)
    h=next(j for j in range(n) if j not in C and j!=t)
    m=(len(C)+1)//2
    a=mono(n,C[:m],h)
    b=mono(n,(h,)+C[m:],t)
    return (a+b)*2
