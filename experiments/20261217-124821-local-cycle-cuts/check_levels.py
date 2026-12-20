"""Recompute the nonthreshold witness by cycle types and marked components."""
import json
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb,perm,factorial
from fractions import Fraction
from cuts import profiles,tables,counts
from cut_scan import cut


@lru_cache(None)
def neighbors(state):
    result=Counter()
    mult=Counter(state)
    for x,k in mult.items():
        rest=list(state)
        rest.remove(x)
        for y,j in mult.items():
            if y>x or (y==x and j==1):
                continue
            after=rest.copy()
            after.remove(y)
            after.append(x+y)
            result[tuple(sorted(after))]+=x*y*(k*j if x!=y else comb(k,2))
        for a in range(1,x//2+1):
            after=rest+[a,x-a]
            result[tuple(sorted(after))]+=k*(x//2 if a*2==x else x)
    assert sum(result.values())==comb(sum(state),2)
    return result


@lru_cache(None)
def returns(n,m):
    unit=(1,)*n
    row={unit:1}
    for i in range(m):
        nxt=Counter()
        for state,v in row.items():
            for after,w in neighbors(state).items():
                if n-len(after)<=m-i-1:
                    nxt[after]+=v*w
        row=nxt
    return row.get(unit,0)


@lru_cache(None)
def clean(n,m):
    # Every label occurs and no doubled pair is isolated.
    tot=sum((-1)**i*comb(n,i)*returns(n-i,m) for i in range(n+1))
    for j in range(1,min(n,m)//2+1):
        tot-=perm(n,2*j)*perm(m,2*j)//(4**j*factorial(j))*clean(n-2*j,m-2*j)
    assert tot>=0
    return tot


def verify(n,m,Z):
    for k in (m,m-2):
        test=Counter()
        for q in range(min(n,k)//2+1):
            for v in range(min(n,k)-2*q+1):
                mass=clean(v,k-2*q)
                if mass:
                    test[q,n-2*q-v]=mass*comb(n-2*q,v)*perm(n,2*q)*perm(k,2*q)//(4**q*factorial(q))
        assert test==Counter({(q,u):w for q,u,w in profiles(Z,n,k)})
        assert sum(test.values())==returns(n,k)
    h,F=counts(n,m,Z)
    levels=sorted(h)
    cuts=[(cut(set(A),h,F,comb(n,2)),A) for k in range(1,len(h))
          for A in combinations(levels[1:],k)]
    winner,B=min(cuts)
    threshold,i=min((cut(set(levels[:i]),h,F,comb(n,2)),levels[i-1]) for i in range(1,len(h)))
    A=sorted(set(levels)-set(B))
    assert winner<threshold
    print(json.dumps(dict(n=n,m=m,words=sum(h.values()),cuts=len(cuts),best=str(winner),
                          q=A,threshold=str(threshold),q_le=i,ratio=float(winner/threshold),
                          minimizers=sum(w==winner for w,_ in cuts)),sort_keys=True))


if __name__=='__main__':
    Z=tables(28)
    for n,m in [(100,20),(196,28)]:
        verify(n,m,Z)
