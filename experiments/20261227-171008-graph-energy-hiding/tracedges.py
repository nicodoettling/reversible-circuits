"""Audit compatible edge reconstruction under a blockwise commuting order.
The generator outputs the start as well, even when the words themselves tie.
"""
from sparse import trace,commute,emit
from six import alphabet
from collections import Counter,defaultdict
from itertools import product,permutations,chain
from functools import lru_cache
from fractions import Fraction as Q
import sys
sys.path.insert(0,"../20261226-192101-spreading-and-hiding")
import island

def record(w,B):
    return tuple(trace(w[i:j]) for i,j in zip(B,B[1:]))

def precedes(a,b):
    return a==b or not commute(a,b)

def locs(u,h,t):
    # A proposed ordered sublist of t events will be replaced by a single star.
    # Within a block we carry integer IDs of the surviving events in canonical order.
    for a in permutations(range(len(u)),t):
        if any(precedes(u[i],u[j]) and i>j for r,i in enumerate(a) for j in a[r+1:]):continue
        X=tuple(u[i] for i in a)
        rest=tuple(i for i in range(len(u)) if i not in a)
        # New ID (block,letter,number) counts surviving copies.
        c=Counter();d={}
        for i in rest:
            d[i]=(h,u[i],c[u[i]])
            c[u[i]]+=1
        e=set()
        for i in range(len(u)):
            for j in range(i+1,len(u)):
                if not precedes(u[i],u[j]) or i in a and j in a:continue
                e.add((d.get(i,None),d.get(j,None)))
        yield X,set(d.values()),e

def sides(v,shape):
    for desc in product(*(locs(u,h,r) for h,(u,r) in enumerate(zip(v,shape)))):
        U=tuple(chain.from_iterable(row[0] for row in desc))
        sets=[row[1] for row in desc]
        edges=set(e for row in desc for e in row[2])
        for h,a in enumerate(sets):
            for g,b in enumerate(sets):
                if h<g:
                    edges.update(product(a,b))
                    if shape[h]:edges.update((None,y) for y in b)
                    if shape[g]:edges.update((x,None) for x in a)
        yield U,set.union(*sets),edges

def generate(a,b,B,n):
    shapes={tuple(max(0,min(i+4,q)-max(i,p)) for p,q in zip(B,B[1:]))
            for i in range(B[-1]-3)}
    for shape in sorted(shapes):
        right=defaultdict(list)
        for V,T,E in sides(b,shape):
            right[(frozenset(T),island.truth(V,n))].append((V,E))
        for U,S,D in sides(a,shape):
            for V,E in right[frozenset(S),island.truth(U,n)]:
                for L in permutations([None]+sorted(S)):
                    if any(L.index(l)>=L.index(r) for l,r in D|E):continue
                    i=L.index(None)
                    u=tuple(v[1] for v in L[:i])
                    t=tuple(v[1] for v in L[i+1:])
                    yield (i,u+U+t,u+V+t)

@lru_cache(None)
def tables(n):
    v=defaultdict(list)
    for w in product(alphabet(set(range(n))),repeat=4):v[island.truth(w,n)].append(w)
    return v

def check(n,B,seeds=None):
    if seeds is None:seeds=product(alphabet(set(range(n))),repeat=B[-1])
    c=Counter()
    for a in sorted(set(record(x,B) for x in seeds)):
        c["starts"]+=1
        f=defaultdict(Counter)
        E=[{w for w in permutations(u) if trace(w)==u} for u in a]
        for L in product(*E):
            x=tuple(chain.from_iterable(L))
            for i in range(B[-1]-3):
                pool=tables(n)[island.truth(x[i:i+4],n)]
                for v in pool:
                    y=x[:i]+v+x[i+4:]
                    b=record(y,B)
                    f[b][i,x,y]+=1
        for b,h in f.items():
            r=Counter(generate(a,b,B,n))
            assert r==h,(a,b,r-h,h-r)
            assert all(v==1 for v in r.values())
            c["ties"]+=int(a==b)
            c["record_pairs"]+=1
            c["edges"]+=len(r)
            c["fine_ties"]+=sum(x==y for i,x,y in r)
            c["crossings"]+=sum(any(i<p<i+4 for p in B) for i,x,y in r)
            if n==3:
                rev=Counter((i,y,x) for i,x,y in generate(b,a,B,n))
                assert rev==r
                def rate(i,x,y):
                    w=B[-1]-3
                    return Q(int(x==y),2*w)+Q(1,2*w*len(tables(n)[island.truth(x[i:i+4],n)]))
                assert sum((rate(*e) for e in r),Q(0))==sum((rate(i,y,x) for i,x,y in r),Q(0))
    emit(n=n,blocks=B,counts=dict(c))

if __name__=="__main__":
    for B in ((0,5),(0,2,5)):check(3,B)
    A,B,C,D=(0,1,2),(0,1,3),(1,0,3),(1,2,3)
    words=[(A,B,A,A,C,D),(A,B,A,C,A,B),(D,B,A,B,C,B),(A,A,A,A,A,A),
           (A,A,C,C,D,D),(B,A,B,A,B,A),(A,C,B,C,D,A)]
    for p in ((0,6),(0,2,6),(0,3,6)):check(4,p,words)
