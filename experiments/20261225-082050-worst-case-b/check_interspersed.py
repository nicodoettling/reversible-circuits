"""Enumeration of placement densities, greedy locations and naming laws."""
from collections import Counter
import itertools as it
import math
from fractions import Fraction as F
from check_endpoint import apply, tables, gate, report


def moments(d,lengths,rule):
    N=sum(lengths)
    m=len(lengths)
    start=[sum(lengths[:i]) for i in range(m)]
    chunks=[tuple(range(i,i+s)) for i,s in zip(start,lengths)]
    hist=Counter()
    joint=Counter()
    for js in it.product(*chunks):
        for other in it.product(range(d),repeat=N-m):
            w=[]
            src=iter(other)
            for i,chunk in enumerate(chunks):
                target=rule(i,w)
                for k in chunk:
                    w.append(target if k==js[i] else next(src))
            hist[tuple(w)]+=1
            joint[tuple(w),js]+=1
    n=sum(hist.values())
    pi=F(1,d**N)
    G=C=D=A=A2=B=B2=0
    for w in it.product(range(d),repeat=N):
        good=[tuple(j for j in c if w[j]==rule(i,w[:start[i]]))
              for i,c in enumerate(chunks)]
        Z=math.prod(map(len,good))
        W=F(Z*d**m,math.prod(lengths))
        assert F(hist[w],n)==pi*W
        for js in it.product(*good):
            assert F(joint[w,js],hist[w])==F(1,Z)
        a=F(sum((i+1)*v for i,v in enumerate(w))%13-6,6)
        D+=pi*W*W
        A+=pi*a
        B+=pi*W*a
        A2+=pi*a*a
        B2+=pi*W*a*a
        if W:
            G+=pi
            C+=pi/W
    assert D==math.prod(1+F(d-1,s) for s in lengths)
    assert B*B<=D*A2 and max(0,abs(A)-(1-G))**2<=C*B2
    report("placement density and posterior", alphabet=d, chunks=lengths,
           rule=rule.__name__, outputs=d**N, starts=n, missing=str(1-G),
           inverse=str(C), second=str(D))


def repeat(i,w):
    return 0


def adaptive(i,w):
    return (sum(w)+i)%3


def greedy():
    d=3
    N=7
    for u in [(1,1,1), (0,1,2), (0,0), ()]:
        m=len(u)
        c=Counter()
        for w in it.product(range(d),repeat=N):
            loc=[]
            for j,g in enumerate(w):
                if len(loc)<m and g==u[len(loc)]:
                    loc.append(j+1)
            if len(loc)==m:
                c[tuple(loc)]+=1
        assert sum(c.values())==sum(math.comb(N,i)*(d-1)**(N-i)
                                     for i in range(m,N+1))
        for loc,count in c.items():
            l=(loc or (0,))[-1]
            assert count==(d-1)**(l-m)*d**(N-l)
        report("greedy waiting", alphabet=d, slots=N, required=u,
               successful=sum(c.values()), distinct_location_tuples=len(c))
    a=gate(0,1,2)
    b=gate(2,3,4)
    t=tables(5)
    assert apply([a,b,a],t)!=apply([b],t)


def names():
    # Physical target names on two wire pairs. Conditional laws of the mark
    # are represented by a rational signal invariant under every renaming.
    A=(F(0),F(1,4),F(1,4),F(1,2))
    B=(F(1,3),F(0),F(1,2),F(1,6))
    def rename(w,z):
        if len(set(w))<4:
            return w
        first=[int(w.index(x)>w.index(x+1)) for x in (0,2)]
        return tuple(j^first[j//2]^((z>>(j//2))&1) for j in w)
    hist=Counter()
    signal=0
    N=6
    pi=F(1,4**N)
    for w in it.product(range(4),repeat=N):
        rho=F(1+sum(a==b for a,b in zip(w,w[1:])),N)
        if len(set(w))==4:
            signal+=pi*rho
        for z in range(4):
            w1=rename(w,z)
            assert rename(w1,0)==rename(w,0)
            for a,D in enumerate((A,B)):
                for label in (0,1):
                    for y in (0,1):
                        val=(1+(-1)**(y+label+a)*rho)/2
                        hist[label,w1,y]+=pi*D[z]*val/2
    tv=sum(abs(hist[0,w,y]-hist[1,w,y])
           for w in it.product(range(4),repeat=N) for y in range(2))/2
    source=sum(abs(x-y) for x,y in zip(A,B))/2
    assert tv==signal*source
    report("exact relative naming identity", slots=N, orientations=4,
           signal=str(signal), source=str(source), variation=str(tv))


if __name__=="__main__":
    moments(3,[3,3,2],repeat)
    moments(3,[3,3,2],adaptive)
    moments(2,[1,1,1],repeat)
    greedy()
    names()
