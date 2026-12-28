"""Products of connected words with at most four repeats. Exact binary polynomials."""
from itertools import permutations, product, combinations
from functools import lru_cache
from collections import defaultdict, Counter
import json
from six import g, reducible, commute
from reduce import action, essential
from math import prod, factorial

def emit(**v):
    print(json.dumps(v,sort_keys=True,separators=(',',':')),flush=True)

def words(m,loss):
    # First appearance names. Canonical controls among the old names.
    def rec(w,h,need):
        left=m-len(w)
        if left==0:
            if need==0:yield w
            return
        if need>3*left:return
        for t in range(h+1):
            a=need-(t<h)
            if a<0:continue
            u=max(t+1,h)
            for x in range(u+1):
                if x==t:continue
                b=a-(x<u)
                if b<0:continue
                v=max(u,x+1)
                # If x is new the second control is new as well.
                for y in range(x+1,v+1):
                    if y==t:continue
                    c=b-(y<v)
                    if c>=0:yield from rec(w+((t,x,y),),max(v,y+1),c)
    yield from rec((),0,loss)

def connected(groups):
    rest=[set(g) for g in groups]
    if not rest:return False
    s=rest.pop()
    while rest:
        for i,x in enumerate(rest):
            if s&x:
                s.update(rest.pop(i));break
        else:return False
    return True

def forms(w,n):
    x=[{1<<j} for j in range(n)]
    for t,a,b in reversed(w):
        for u,v in product(x[a],x[b]):
            s=u|v
            if s in x[t]:x[t].remove(s)
            else:x[t].add(s)
    for i in range(n):
        x[i]^={1<<i}
    return tuple((i,tuple(j for j in range(n) if (s>>j)&1))
            for i,S in enumerate(x) for s in sorted(S))

def compress(labels):
    u={x:i for i,x in enumerate(sorted(set(labels)))}
    return tuple(u[x] for x in labels)

def namesets(p,n):
    # Any canonical labelling must refine these invariant tuples.
    c=(0,)*n
    while True:
        t=[[] for _ in c]
        for i,f in p:
            a=(c[i],tuple(sorted(c[x] for x in f)))
            t[i].append((0,a))
            for k in f:t[k].append((1,a))
        h=compress([(x,tuple(sorted(v))) for x,v in zip(c,t)])
        if c==h:break
        c=h
    blocks=[[i for i,y in enumerate(c) if y==j] for j in range(max(c)+1)]
    for L in product(*(permutations(b) for b in blocks)):
        z=[0]*n
        for i,v in enumerate(y for b in L for y in b):z[v]=i
        yield z

def trace(w):
    # Canonical minimal topological order for the precedence constraints.
    v=list(w)
    r=[]
    while v:
        _,i=min((x,j) for j,x in enumerate(v) if all(commute(x,y) for y in v[:j]))
        r.append(v.pop(i))
    return tuple(r)

def canon(w,p,n):
    best=wordsig=None
    ambiguous=None
    count=0
    for z in namesets(p,n):
        count+=1
        e=tuple(sorted((z[i],tuple(sorted(z[j] for j in S))) for i,S in p))
        if best and e>best:continue
        v=trace(tuple(g(z[t],z[a],z[b]) for t,a,b in w))
        if e!=best:
            best,wordsig=e,v
            ambiguous=None
        elif v!=wordsig:ambiguous=v
    return best,wordsig,ambiguous,count

def main():
    seen={}
    exceptions=0
    for m in range(1,6):
        for loss in range(m-1,min(4,3*m-3)+1):
            n=m*3-loss
            bins=Counter()
            for w in words(m,loss):
                bins['generated']+=1
                if not connected(w):continue
                bins['connected']+=1
                if reducible(w):continue
                bins['reduced']+=1
                p=forms(w,n)
                edges=[(i,)+u for i,u in p]
                if not connected(edges) or len({i for x in edges for i in x})!=n:
                    bins['split']+=1
                    if exceptions<6:emit(error='split',w=w,terms=p)
                    exceptions+=1
                    continue
                key,v,u,q=canon(w,p,n)
                bins['permutations']+=q
                z=seen.setdefault(key,v)
                if z!=v or u is not None:
                    bins['ambiguous']+=1
                    if exceptions<6:emit(error='ambiguous',w=w,v=v,other=u or z,terms=key)
                    exceptions+=1
                    continue
                assert same_terms(v,key,n)
            emit(m=m,loss=loss,counts=dict(bins),classes_so_far=len(seen))
    emit(classes=len(seen),exceptions=exceptions)

@lru_cache(maxsize=40000)
def same_terms(w,p,n):
    return tuple(sorted(forms(w,n)))==p

if __name__=="__main__":main()
