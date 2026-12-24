"""Finite controls for the black-box reduction bound. Standard library only."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb, prod
from collections import Counter
from check_step import emit


def exposed():
    for q in (1,2,3,4):
        t=Q(1,8)
        f=Counter()
        g=Counter()
        b=(1,-1,1,-1,-1,1)
        for word in product((-1,1),repeat=len(b)):
            idx=0
            tr=[]
            for j in range(q):
                v=word[idx]
                tr.append((idx,v))
                idx=(idx*(j+2)+v+j+1)%len(b)
            f[tuple(tr)]+=Q(1,2**len(b))
            g[tuple(tr)]+=prod((1+t*x*y)/2 for x,y in zip(word,b))
        assert sum(g.values())==sum(f.values())==1
        tv=sum(abs(f[z]-g[z]) for z in f)/2
        second=sum(g[z]**2/f[z] for z in f)
        assert 4*tv**2<=second-1<=(1+t**2)**q-1
        assert all(g[z]/f[z]==prod(1+t*b[i]*v for i,v in set(z)) for z in f)
        emit("adaptive transcript",questions=q,transcripts=len(f),tv=str(tv),second=str(second))


def variance():
    for bits in (8,10):
        w=[Q((-1)**i*(i+1),bits*(bits+1)) for i in range(bits)]
        r=Q(1,4)
        moments=[0,0,0]
        for x in product((-1,1),repeat=bits):
            p=prod((1+r*v*(1 if u>0 else -1))/2 for u,v in zip(w,x))
            score=sum(a*b for a,b in zip(w,x))
            for j in range(3):
                moments[j]+=p*score**j
        assert moments[0]==1 and moments[1]==r/2
        assert moments[2]-moments[1]**2==(1-r**2)*sum(a*a for a in w)
        emit("table moments",bits=bits,mean=str(moments[1]),variance=str(moments[2]-moments[1]**2))


def independent():
    # Uniform even parity gives (l-1)-wise independence on signs.
    for q in (1,2,3):
        n=2*q+1
        support=[x for x in product((-1,1),repeat=n) if prod(x)==1]
        subsets=0
        for d in range(1,2*q+1):
            for S in combinations(range(n),d):
                assert sum(prod(v[i] for i in S) for v in support)==0
                subsets+=1
        emit("degree bound",q=q,strings=len(support),moments=subsets)


if __name__=="__main__":
    exposed()
    variance()
    independent()
