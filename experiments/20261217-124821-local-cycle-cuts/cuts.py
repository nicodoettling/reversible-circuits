"""Exact stationary threshold flows. No sampling or enumeration of words."""
from collections import Counter
from fractions import Fraction
from math import comb,factorial,perm
from functools import lru_cache
import argparse
import json


@lru_cache(None)
def tables(m):
    """Integer assemblies on active sets. Counts in half-length units."""
    h=m//2
    binom=[[comb(n,j) for j in range(n+1)] for n in range(m+2)]
    C=[[0]*(h+1) for _ in range(m+1)]
    Z=[[0]*(h+1) for _ in range(m+1)]
    A=[[0]*(h+1) for _ in range(m+1)]
    Z[0][0]=A[0][0]=1
    tagged=[[0]*(h+1) for _ in range(m+1)]
    for v in range(1,m+1):
        if v==1:
            C[1][0]=1
        for t in range(v-1,h+1):
            if v>1:
                C[v][t],rem=divmod(A[v-1][t],v)
                assert not rem
        # A is the colored tagged assembly in the label-removal formula.
        # Z excludes both unused labels and isolated doubled edges.
        for t in range(v,h+1):
            T=2*sum(binom[2*t][2*j]*v**(2*j)*C[v][t-j] for j in range(1,t-v+2))
            tagged[v][t]=T
        for X,part,low in [(A,tagged,1),(Z,C,2)]:
            for a in range(low,min(h+1,v)+1):
                groups=binom[v-1][a-1]
                rest=v-a
                for u,mass in enumerate(part[a]):
                    if not mass or (X is Z and a==2 and u==1):
                        continue
                    w=groups*mass
                    for t in range(u+(rest if X is A else (rest+1)//2),h+1):
                        if X[rest][t-u]:
                            X[v][t]+=w*binom[2*t][2*u]*X[rest][t-u]
    return Z


def profiles(Z,n,m):
    """Number of words with exactly q isolated doubled edges and unused labels."""
    for q in range(min(n,m)//2+1):
        a,b=n-2*q,m-2*q
        w=perm(n,2*q)*perm(m,2*q)//(4**q*factorial(q))
        for v in range(min(a,b)+1):
            if Z[v][b//2]:
                yield q,a-v,w*comb(a,v)*Z[v][b//2]


def extensions(n,q,idle):
    d=comb(n,2)
    row=Counter()
    row[q+1]=comb(idle,2)
    row[q-2]=4*comb(q,2)
    row[q-1]=q+2*q*(n-2*q)
    row[q]=d-sum(row.values())
    assert min(row.values())>=0
    return +row


def counts(n,m,Z):
    assert n>=2 and m>=0 and m%2==0
    hist=Counter()
    flux=Counter()
    for q,i,total in profiles(Z,n,m):
        hist[q]+=total
    if m:
        for q,i,total in profiles(Z,n,m-2):
            rows=extensions(n,q,i)
            for x,a in rows.items():
                for y,b in rows.items():
                    if x!=y:
                        flux[x,y]+=total*a*b
    return hist,flux


def thresholds(n,m,Z):
    hist,flow=counts(n,m,Z)
    total=sum(hist.values())
    for i in sorted(hist)[:-1]:
        low=sum(w for j,w in hist.items() if j<=i)
        small=min(low,total-low)
        exit_count=sum(w for (x,y),w in flow.items() if x<=i<y)
        phi=Fraction(exit_count,2*comb(n,2)*small)
        # Universal stationary bound when at most one literal pair is
        # redrawn. A pair refresh can change q by at most three.
        walls=[sum(w for j,w in hist.items() if i-2<=j<=i),
               sum(w for j,w in hist.items() if i<j<=i+3)]
        upper=0
        for q,j,w in profiles(Z,n,m-2):
            a=sum(val for x,val in extensions(n,q,j).items() if x<=i)
            upper+=w*min(a,comb(n,2)-a)
        ceiling=Fraction(min(*walls,small,(m-1)*upper),small)
        assert 0<phi<=ceiling<=4*(m-1)*phi
        yield dict(n=n,m=m,q_le=i,low_fraction=float(Fraction(low,total)),phi=float(phi),
                   local_ceiling=float(ceiling),exact_phi=str(phi))


def search(hist,flow,d,precision=1):
    """Cover every nonempty proper subset of the nonempty levels.
    Trim by leading bits of the smaller processed mass on either side.
    Return exact rationals bracketing the restricted optimum.
    """
    levels=sorted(hist)
    assert len(levels)>1 and precision>=1 and all(abs(x-y)<=3 for x,y in flow)
    bits=(len(levels)*precision-1).bit_length()
    # Row stores crossing weight, left mass, complete left membership.
    dp={(0,False,0):(0,0,0)}
    total=0
    for i,x in enumerate(levels):
        total+=hist[x]
        incident=[flow[levels[j],x] for j in range(i-1,max(-1,i-4),-1)]
        cost=[sum(w for j,w in enumerate(incident) if (mask>>j)&1) for mask in range(8)]
        nxt={}
        for (tail,_,_), (weight,left,path) in dp.items():
            for side in range(1 if i==0 else 2):
                new=left+side*hist[x]
                small=min(new,total-new)
                shift=max(0,small.bit_length()-bits-1)
                bucket=(small>>shift,shift)
                key=((tail*2+side)&7,2*new>total,bucket)
                val=(weight+cost[tail^(7*side)],new,path*2+side)
                if key not in nxt or val<nxt[key]:
                    nxt[key]=val
        dp=nxt
    best,mask=min((Fraction(w,2*d*min(a,total-a)),path)
                  for w,a,path in dp.values() if 0<a<total)
    selected=[x for j,x in enumerate(reversed(levels)) if (mask>>j)&1]
    if sum(hist[j] for j in selected)*2>total:
        selected=[x for x in levels if x not in selected]
    # The first column has no trimming loss. Remaining losses multiply.
    return best*Fraction(2**bits,2**bits+1)**(len(levels)-1),best,sorted(selected)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n',type=int)
    parser.add_argument('m',type=int)
    parser.add_argument('--all',action='store_true')
    parser.add_argument('--unions',type=int,metavar='P',help='also bracket the best union, with factor at most exp(1/P)')
    a=parser.parse_args()
    if a.unions is not None and a.unions<1:
        parser.error('positive precision required')
    if a.n<2 or a.m<0 or a.m%2:
        parser.error('N >= 2 and nonnegative even m required')
    rows=sorted(thresholds(a.n,a.m,tables(a.m)),key=lambda t:Fraction(t['exact_phi']))
    for r in rows if a.all else rows[:1]:
        print(json.dumps(r,sort_keys=True))
    if not rows:
        print(json.dumps({'n':a.n,'m':a.m,'cut':None}))
    elif a.unions:
        h,F=counts(a.n,a.m,tables(a.m))
        lo,hi,A=search(h,F,comb(a.n,2),a.unions)
        print(json.dumps(dict(q_in=A,lower=float(lo),upper=float(hi),lower_exact=str(lo),
                              upper_exact=str(hi),mass=str(Fraction(sum(h[x] for x in A),sum(h.values())))),
                         sort_keys=True))
