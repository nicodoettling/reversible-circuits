"""Labeled enumeration, conditional moments and component tilts. No sampling."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial as fac, log, exp, sqrt
from pathlib import Path
import sys
from check import emit, identities, profile
sys.path.insert(1, str(Path(__file__).resolve().parents[1] /
                       '20261216-130439-length-refresh'))
from refresh import count_table


C,Z=count_table(100,30)


def weight(v,k):
    return F(C[v][k],fac(v)*fac(2*k))


def D(n,k):
    return fac(n)//fac(n-2*k)*fac(2*k)//(4**k*fac(k))


def U(n,k):
    return sum(comb(n,v)*C[v][k] for v in range(2,k+2))


@lru_cache(None)
def profiles(n,h):
    if not h:
        return {((1,0),)*n:1}
    out=Counter()
    for k in range(1,h+1):
        for v in range(2,min(k+1,n)+1):
            t=comb(n,v)*comb(2*h-1,2*k-1)*C[v][k]
            for p,f in profiles(n-v,h-k).items():
                out[tuple(sorted(p+((v,k),)))]+=t*f
    return dict(out)


def formula(n,h):
    alpha,beta=F(5,7),F(2,9)
    rows=profiles(n,h)
    assert sum(rows.values())==Z[n][h]
    literal=n<=5 and h<=3
    if literal:
        forms=Counter()
        for w in identities(n,2*h):
            groups=profile(n,w)
            a=n-sum(len(s) for s,k in groups)
            forms[tuple(sorted([(1,0)]*a+[(len(s),k) for s,k in groups]))]+=1
        assert rows==forms
    hist=Counter()
    for p,r in rows.items():
        tilt=F(1)
        for (v,k),f in Counter(p).items():
            tilt*=((n*alpha)**v*(beta/n)**k*weight(v,k))**f/fac(f)
        assert tilt*fac(n)*fac(2*h)==(n*alpha)**n*(beta/n)**h*r
        hist[2*sum(k for v,k in p if k>1)]+=r
    if n>=2*h:
        assert hist[0]==D(n,h)
        for k in range(2,h+1):
            one=sum(r for p,r in rows.items() if [j for v,j in p if j>1]==[k])
            u=n-2*h+2*k
            assert one*D(u,k)==D(n,h)*comb(h,k)*U(u,k)
    emit('tilt',n=n,r=2*h,profiles=len(rows),total=Z[n][h],
         literal=literal,Y=sorted(hist.items()))


def marked(n,h,K):
    # Literal numerator in LR.4, maximized at the smallest allowed n.
    u=n-4*h
    assert u>=2*h
    B={k:F(comb(h,k)*U(u,k),D(u,k)) for k in range(2,h+1)}
    for k in B:
        assert all(F(comb(h,k)*U(t,k),D(t,k))<=B[k] for t in range(u,n+1))
    layers=Counter()
    for p,r in profiles(n,h).items():
        layers[tuple(sorted(k for v,k in p if k>1))]+=r
    assert layers[()]==D(n,h)
    cases=0
    capped={p:r for p,r in layers.items() if all(k<=K for k in p)}
    total=sum(capped.values())
    for p,r in layers.items():
        g=Counter(p)
        for k in g:
            q=list(p)
            q.remove(k)
            assert g[k]*r<=B[k]*layers[tuple(q)]
            cases+=1
        # Ordered choices of distinct groups of k disjoint pairs, LE.5.
        limit=F(D(n,h))
        rem=h
        for k in p:
            limit*=F(comb(rem,k)*U(u,k),D(u,k))
            rem-=k
        for mult in g.values():
            limit/=fac(mult)
        assert r<=limit
    for target in capped:
        gm=Counter(target)
        upper=F(total)
        for k,j in gm.items():
            upper*=B[k]**j/fac(j)
        actual=0
        for p,r in capped.items():
            a=r
            q=Counter(p)
            for k,j in gm.items():
                a*=comb(q[k],j)
            actual+=a
        assert actual<=upper
    emit('marked',n=n,r=2*h,cap=2*K,profile_switches=cases,
         mixed_factorial_moments=len(capped),capped=total,all=Z[n][h])


def rate():
    def root(f,a,b):
        for _ in range(80):
            x=(a+b)/2
            if (f(x)<0)==(f(a)<0):
                a=x
            else:
                b=x
        return (a+b)/2
    b0=16*sqrt(2)/(3*sqrt(3))
    c0=(4/(9*b0))**(2/3)
    v=root(lambda x:1-x-exp(-3*x),.5,1)
    star=(4/(9*8*sqrt(2)*v*sqrt(1-v)))**(2/3)
    for c in [.219,.23,.25,.3,star,.32,.5,1,2]:
        b=4/(9*c**1.5)
        score=lambda x:8*sqrt(2)*x*sqrt(1-x)-b
        psi=lambda x:x*log(8*sqrt(2)*exp(-1.5)/b)+x*log(x)-.5*(1-x)*log(1-x)
        u=root(score,0,2/3)
        w=root(score,2/3,1)
        assert psi(u)<min(0,psi(w))
        if c==star:
            assert abs(psi(w))<1e-12
        else:
            assert (psi(w)<0)==(c<star)
        emit('rate',c=c,c0=c0,c_star=star,u=u,v=w,lower=psi(u),peak=psi(w))


def tree_test():
    for v in range(2,17):
        t=F(v)**(v-3)
        assert weight(v,v-1)*fac(v)==t
        for k in range(v-1,16):
            g=k+1-v
            assert weight(v,k)*fac(v)<=t*F(comb(v,2)**(2*g),fac(2*g))
    # Coefficients in z of powers of T_1 by ordinary convolution.
    length=45
    T=[F(0)]+[F(v**(v-1),fac(v)) for v in range(1,length)]
    mul=lambda a,b:[sum(a[i]*b[j-i] for i in range(j+1)) for j in range(length)]
    U=mul(T,T)
    V=mul(T,U)
    for v in range(1,length):
        assert T[v]/v==T[v]-U[v]/2
        assert T[v]/v**2==T[v]-3*U[v]/4+V[v]/6
    emit('tree',coefficients=length-1,genus_test_max_k=15)


if __name__=='__main__':
    for n,r in [(2,0),(2,2),(2,6),(3,4),(3,6),(4,4),(4,6),(5,6),(14,12),(30,14)]:
        formula(n,r//2)
    for n,h,K in [(30,5,4),(60,10,5),(100,12,8)]:
        marked(n,h,K)
    tree_test()
    rate()
