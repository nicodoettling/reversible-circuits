"""Finite two-row tests and schedule arithmetic for the additive corollary."""
from math import comb, factorial as fac, log, exp
from fractions import Fraction as F
from collections import Counter
from check import emit
from long_refresh import Design
from refresh import count_table


def diagrams(n,k):
    if not n:
        yield ()
    for i in range(1,min(n,k)+1):
        for j in diagrams(n-i,i):
            yield (i,)+j


def dimension(shape):
    hooks=1
    for i,r in enumerate(shape):
        for j in range(r):
            hooks*=r-j+sum(s>j for s in shape[i+1:])
    a,b=divmod(fac(sum(shape)),hooks)
    assert b==0
    return a


def spectral(n):
    rows=Counter()
    eigen=Counter()
    d=comb(n,2)
    macros=0
    ratios=[]
    for shape in diagrams(n,n):
        dim=dimension(shape)
        c=sum(r*(r-1)//2-i*r for i,r in enumerate(shape))
        eigen[c]+=dim**2
        if not c>0 or shape==(n,):
            continue
        j=n-shape[0]
        k=shape[1]
        rows[j,k]+=dim**2
        A=F((n-j)**2+j*k,n*n)
        assert F(c,d)<=A
        if j*8>=n:
            macros+=1
            X=float(A)*exp(2*(j-k)/n)
            ratios.append(X)
            assert X<1
        else:
            assert log(float(A))<=-2*j/n+j*k/(n-j)**2
    for (j,k),s in rows.items():
        assert s<=comb(n,j)**2*comb(j,k)**2*fac(j-k)
    assert sum(eigen.values())==fac(n)
    for c,w in eigen.items():
        assert eigen[-c]==w
    C,Z=count_table(n,18)
    for r in range(0,19,2):
        assert sum(w*c**r for c,w in eigen.items())==fac(n)*Z[n][r//2]
    emit('eigen',n=n,positive_pairs=len(rows),macro_diagrams=macros,
         max_A_exp=max(ratios,default=0),eigenvalues=len(eigen))


def deadline(n):
    D=Design.additive(n)
    if D is None:
        emit('deadline',n=n,finite_fallback=True)
        return
    u=sum(F(1,i) for i in range(1,n+1))
    v=sum(F(1,i) for i in range(1,int(u)+2))
    seq=D.deadlines
    assert D.t<=n*u+40*n*v
    assert seq[-1][0]<=n*u/2+11*n*v
    assert seq[-1][0]+D.budget<=n*u/2+22*n*v
    for i,(f,h) in enumerate(seq):
        k=seq[max(0,i-1)][1]
        assert f<=(n/2)*log(k)+11*n*float(v)
    emit('deadline',n=n,K=D.K,boundaries=seq,t=D.t,high=D.high,budget=D.budget,
         valid=D.valid())


if __name__=='__main__':
    for n in (3,4,8,12,16,24,32,40):
        spectral(n)
    for n in (8,512,4096,65536,131072):
        deadline(n)
