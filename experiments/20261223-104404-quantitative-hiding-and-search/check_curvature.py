"""Exact local nullspaces and moving-gate identities, with arbitrary dependency graphs."""
from fractions import Fraction as Q
from itertools import combinations
import json


def neighbors(m,mask):
    return {frozenset(pair) for b,pair in enumerate(combinations(range(m),2)) if mask>>b&1}


def meet(a,b):
    return frozenset((a,b)) in pairs


def flip(w,i):
    return w if meet(w[i],w[i+1]) else w[:i]+(w[i+1],w[i])+w[i+2:]


def sweep(w,i):
    # i zero based. Move from slot zero to just before slot i.
    for p in range(i-1):
        w=flip(w,p)
    return w


def pos_check(M,vectors):
    # Symmetric positive semidefinite by exact elimination, all linear forms
    # zero on the kernel iff all zero-pivot coordinates reduce to zero.
    d=len(M)
    C=[list(map(Q,row)) for row in M]
    V=[list(map(Q,v)) for v in vectors]
    null=0
    for i in range(d):
        p=C[i][i]
        assert p>=0
        if p==0:
            assert not any(C[i])
            assert all(v[i]==0 for v in V)
            null+=1
        else:
            for v in V:
                scale=v[i]/p
                for a in range(d):
                    v[a]-=scale*C[i][a]
            for j in range(i+1,d):
                scale=C[j][i]/p
                for a in range(d):
                    C[j][a]-=scale*C[i][a]
    return null


def triple_check():
    word=(0,1,2)
    orbit=[word]
    for w in orbit:
        for i in (0,1):
            t=flip(w,i)
            if t not in orbit:
                orbit.append(t)
    forms=[]
    L=[]
    for w in orbit:
        def g(z,i):
            return int(w==z)-int(w==flip(z,i))
        a=g(word,0)
        b=g(word,1)
        c=g(flip(word,0),1)
        t=flip(word,1)
        forms.append([b-c+a, a-g(flip(t,0),1), c-g(t,0)])
        L.append([g(v,0)+g(v,1) for v in orbit])
    d=len(L)
    curvature=[[sum(L[i][k]*L[k][j] for k in range(d))-L[i][j]
                for j in range(d)] for i in range(d)]
    null=pos_check(curvature,list(zip(*forms))[:1 if meet(1,2) else 3])
    return d,null


for mask in range(8):
    pairs=neighbors(3,mask)
    size,null=triple_check()
    print(json.dumps(dict(mask=mask,orbit=size,nullity=null),sort_keys=True))


for m in (3,4,5,6):
    count=[0]*5
    w=tuple(range(m))
    for mask in range(1<<(m*(m-1)//2)):
        pairs=neighbors(m,mask)
        for j,k in combinations(range(m),2):
            if not meet(j,k):
                continue
            if all(not meet(j,a) for a in range(j+1,k)):
                v=sweep(w,k)
                if j==0 or meet(sweep(w,j)[j-1],j):
                    assert meet(v[k-1],v[k])
                    count[0]+=1
                else:
                    # Slide j right, then compare the two prefix sweeps at k.
                    z=w
                    for a in range(j,k-1):
                        z=flip(z,a)
                    for a in range(j-1,k-2):
                        v=flip(v,a)
                    assert z[k-1]==j and sweep(z,k)==v
                    count[1]+=1
            if all(not meet(k,a) for a in range(j+1,k)):
                z=w
                v=sweep(w,j)
                for a in reversed(range(j+1,k)):
                    z=flip(z,a)
                    v=flip(v,a)
                assert z[j+1]==k and sweep(z,j)==v
                count[2]+=1
            if any(meet(j,a) for a in range(j+1,k)) and (
                    any(meet(k,a) for a in range(j+1,k))):
                count[3]+=1
        for p in range(1,m-1):
            if not meet(p,p+1):
                assert flip(sweep(w,p),p)==sweep(flip(w,p),p)
                count[4]+=1
    print(json.dumps(dict(length=m,graphs=mask+1,forward_zero=count[0],
                     forward_rotate=count[1],backward=count[2],
                     skipped_interior=count[3],moves=count[4]),sort_keys=True))
