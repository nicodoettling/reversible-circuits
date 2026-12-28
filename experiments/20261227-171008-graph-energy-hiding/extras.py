"""Cyclic groups at and above b=sqrt(n). Exact comparisons including product symmetries."""
from sparse import *
import sys
from math import comb
from itertools import chain
from time import perf_counter

@lru_cache(None)
def total(m,n):
    if not m:return int(not n)
    return sum((-1)**(n-j)*comb(n,j)*(j*(j-1)*(j-2))**m
               for j in range(n+1))//factorial(n)

@lru_cache(None)
def whole(m,n):
    return total(m,n)-sum(comb(m-1,h-1)*whole(h,k)*total(m-h,n-k)
                for h in range(1,m) for k in range(n+1))

def mult(w):
    u=-1
    v=1
    for t,a,b in w:
        if a<=u:v*=2
        u=max(u,t,b)
    return v

def align(w,n):
    p=forms(w,n)
    edges=[(i,)+u for i,u in p]
    if not connected(edges) or len({i for x in edges for i in x})!=n:
        return None,None
    key=None
    for z in namesets(p,n):
        e=tuple(sorted((z[i],tuple(sorted(z[j] for j in S))) for i,S in p))
        if key and e>key:continue
        if key!=e:
            key=e
            v=set()
        v.add(trace(tuple(g(z[t],z[a],z[b]) for t,a,b in w)))
    return key,v

def ends(w):
    for i,x in enumerate(w):
        if all(commute(x,y) for y in w[:i]):yield 0,x
        if all(commute(x,y) for y in w[i+1:]):yield 1,x

def join(v):
    edge=[set(ends(w)) for w in v]
    mask=[0]
    for i in mask:
        for j in range(len(v)):
            if j not in mask and edge[i]&edge[j]:mask.append(j)
    return len(mask)==len(v)

def verify(s,lengths):
    seen=defaultdict(set)
    for m in lengths:
        k=m*3-s
        c=Counter()
        for w in words(m,k):
            c["all"]+=1
            q=mult(w)
            c["all_mass"]+=q
            if not connected(w):continue
            c["connected"]+=1
            c["connected_mass"]+=q
            if reducible(w):continue
            c["reduced"]+=1
            if c["reduced"]%50000==0:
                print(s,m,c["reduced"],len(seen),round(perf_counter()),file=sys.stderr,flush=True)
            key,v=align(w,s)
            if key is None:
                c["split"]+=1
                if c['split']<=3:emit(split=w)
            else:seen[key]|=v
        assert c['all_mass']==total(m,s) and c['connected_mass']==whole(m,s)
        emit(names=s,m=m,counts=dict(c),product_classes=len(seen))
    hist=Counter()
    for key,v in seen.items():
        cc=defaultdict(list)
        for w in v:cc[len(w)].append(w)
        if len(cc)>1:
            hist['length_change']+=1
            if hist['length_change']<=3:emit(key=key,different_lengths=sorted(v))
        for m,U in cc.items():
            assert all(tuple(sorted(forms(u,s)))==key for u in U)
            if len(U)>1:
                hist['multi']+=1
                hist['max']=max(hist['max'],len(U))
                if m>4 and not join(sorted(U)):
                    hist['disconnected']+=1
                    if hist['disconnected']<=6:emit(key=key,disconnected=sorted(U))
    emit(names=s,classes=len(seen),collisions=dict(hist))

if __name__=="__main__":
    for s,lengths in [(4,(2,3)),(7,(3,4)),(9,(4,5))]:verify(s,lengths)
