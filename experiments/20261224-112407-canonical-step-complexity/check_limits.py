"""Two-control product signatures and an exact distance/variation inequality."""
from collections import Counter
from itertools import product, combinations
from fractions import Fraction as F
from math import comb
from check_roots import gates, word_product, emit


def exposure(n,m):
    gs = gates(n)
    pairs = [(1<<a)|(1<<b) for z in range(n)
             for a,b in combinations([i for i in range(n) if i!=z],2)]
    parts = [pairs[i]|(1<<(i//comb(n-1,2))) for i in range(len(gs))]
    hist=Counter()
    good_counts=Counter()
    revealed=0
    elig=0
    for x in product(range(len(gs)),repeat=m):
        image = word_product(gs,x)
        B=k=0
        for j,g in enumerate(x):
            bad=sum(i!=j and pairs[h]&parts[g]==pairs[h] for i,h in enumerate(x))
            B+=bad
            if bad==0:
                assert image[pairs[g]]==parts[g]
                k+=1
                revealed+=1
        hist[B]+=1
        if 2*k>=m:
            good_counts[tuple(pairs[g] for g in x),image]+=1
            elig+=1
    total=len(gs)**m
    mean=F(sum(j*c for j,c in hist.items()),total)
    var=F(sum(j*j*c for j,c in hist.items()),total)-mean**2
    assert mean==F(3*m*(m-1),comb(n,2)) and var<=2*mean
    max_count=max(good_counts.values(),default=0)
    assert max_count <= 2**m*(n-2)**(m//2)
    emit("block exposure",n=n, m=m, words=total, revealed=revealed, good=elig,
         E=mean, variance=var, largest_same_controls_and_product=max_count)


def line(R,t):
    # Independent check on a path with each adjacent edge a two-state heat bath.
    # Off-edge marks redraw from a singleton. The kernel has an extra half hold.
    N=2*R+4*t+6
    m=N-1
    Q=[[F(a==b) for b in range(N)] for a in range(N)]
    for _ in range(t):
        Q=[[q[i]+sum((q[j]-q[i])/(4*m) for j in (i-1,i+1) if 0<=j<N)
            for i in range(N)] for q in Q]
    assert all(sum(q)==1 for q in Q)
    gap={}
    for i in range(m):
        TV=sum(abs(a-b) for a,b in zip(Q[i],Q[i+1]))/2
        for x in (i,i+1):
            gap[x,i]=sum(abs(Q[x][k]-(Q[i][k]+Q[i+1][k])/2) for k in range(N))/2
        assert TV==gap[i,i]+gap[i+1,i]
    outside=Counter()
    for z in range(N):
        end=0 if z*2>=N-1 else N-1
        other=2*t+1 if end==0 else N-2*t-2
        assert not any(a*b for a,b in zip(Q[end],Q[other]))
        lo,hi=sorted([end,other])
        assert all(abs(z-i)>R for i in range(lo,hi+1))
        assert sum(gap[i,i]+gap[i+1,i] for i in range(lo,hi))>=1
        outside[z]=sum(v for (x,i),v in gap.items() if abs(z-x)>R)/(N*m)
        assert outside[z]>=F(1,N*m)
    emit("distance", radius=R, lag=t, vertices=N,
         minimum_outside=min(outside.values()), centers=len(outside))


for n,m in ((3,2),(4,3),(4,4),(5,3),(6,3)):
    exposure(n,m)
for r,t in ((0,0),(1,1),(3,2),(4,4)):
    line(r,t)
