"""Finite energy bounds on the native n=3 model and exact segment programs."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import comb
from check_prefix import emit
from check_global import alphabet


def action(word,n):
    out=[]
    for z in range(1<<n):
        for a,b,c in reversed(word):
            z^=(((z>>a)&(z>>b))&1)<<c
        out.append(z)
    return tuple(out)


def energy(m):
    gates=alphabet(3)
    d=len(gates)
    w=m-3
    words=list(product(range(d),repeat=m))
    ext=list(product(range(d),repeat=m-2))
    def h(t):
        return 2+sum((j+1)*v for j,v in enumerate(t))%13
    cls={}
    for t in product(range(d),repeat=4):
        cls[t]=action([gates[x] for x in t],3)
    I=Q()
    for i in range(w):
        fib=defaultdict(list)
        for t in words:
            fib[t[:i],t[i+4:],cls[t[i:i+4]]].append(h(t))
        I+=sum(2*(sum(x*x for x in a)-Q(sum(a)**2,len(a))) for a in fib.values())/len(words)
    I/=2*w
    def z(i,a,t):
        return h(t[:i]+(a,a)+t[i:])
    for j in range(m-1):
        for g in range(d):
            v=Q(sum((z(j,a,t)-z(j,g,t))**2 for t in ext for a in range(d)),len(ext)*d)
            assert v<=8*d*d*w*I
        for i in range(m-1):
            v=Q(sum((z(j,a,t)-z(i,a,t))**2 for t in ext for a in range(d)),len(ext)*d)
            assert v<=24*d*(abs(i-j)+1)*w*I
    dist=Counter(sum(x==y for x,y in zip(t,t[1:])) for t in words)
    for k in range(m):
        assert dist[k]==d*comb(m-1,k)*(d-1)**(m-1-k)
    emit("native named and moving energy, binomial count",length=m,words=len(words),energy=str(I))


def segments():
    a,b=(0,1,2),(3,4,5)
    cases=0
    for g in alphabet(6):
        if g in (a,b):
            continue
        base=[a,b,a,b]
        for j in range(5):
            out=base[:j]+[g,g]+base[j:]
            assert action(out,6)==tuple(range(64))
            assert [i for i in range(5) if out[i]==out[i+1]]==[j]
            cases+=1
    emit("six-slot native segment, every offset",cases=cases)
    positions=0
    for m in range(18,50):
        for j,k in combinations(range(m-1),2):
            if k-j<12:
                continue
            x,y=min(j,m-6),min(k,m-6)
            assert x<=j and j+1<x+6<y<=k and k+1<y+6<=m
            positions+=1
    emit("boundary and interior spacing for two prescribed pairs",cases=positions)


def requests():
    for m in range(15,100):
        for j in range(m-1):
            for r in (Q(1,16),Q(1,64),Q(5,128)):
                assert sum(12*r*(j%12==a) for a in range(12))/12==r
    emit("residue selection marginal",lengths=85)


if __name__=="__main__":
    for m in range(4,8):
        energy(m)
    segments()
    requests()
