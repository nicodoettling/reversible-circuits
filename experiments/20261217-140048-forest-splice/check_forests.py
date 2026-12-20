"""Enumerate parent maps, two ancestor orders and even assignments of slots."""
from math import factorial,comb
from itertools import permutations,product
from collections import Counter
import json
from menu import Shapes
from check_sampler import literal,profile


def the_profile(n,w):
    groups=profile(n,w)
    return sum(len(g)==2 and k==2 for g,k in groups),sum(len(g) for g,k in groups if k)


def shapes(n):
    for parent in product(range(n),repeat=n):
        edges=[i for i in range(n) if parent[i]!=i]
        tree=list(range(n))
        for _ in range(n):
            tree=[parent[p] for p in tree]
        if any(parent[p]!=p for p in tree):
            continue
        extend=sum(all(pos[parent[x]]<pos[x] for x in edges) for pos in permutations(range(n)))
        sub=[0]*n
        for x in range(n):
            while True:
                sub[x]+=1
                if parent[x]==x:
                    break
                x=parent[x]
        assert extend*prod(sub)==factorial(n)
        yield parent,edges,sub,extend


def prod(a):
    x=1
    for i in a:
        x*=i
    return x


def packets(s,left):
    if not s:
        if not left:
            yield (),1
        return
    for k in range(2,left+1,2):
        for other,count in packets(s[1:],left-k):
            yield (k,)+other,count*comb(left,k)*2*s[0]**k


def check(n,m,F):
    hist=Counter()
    for parent,edges,sub,extend in F:
        v=n-sum(parent[x]==x and sub[x]==1 for x in range(n))
        for ks,w in packets([sub[i] for i in edges],m):
            q=sum(k==2 and parent[parent[i]]==parent[i] and sub[parent[i]]==2
                  for i,k in zip(edges,ks))
            hist[q,v]+=w*extend**2
    T=Shapes(n,m)
    expected=Counter({key:mass*factorial(n)**2 for key,mass in T.front.choices})
    assert hist==expected
    if n<=4 or m<=4:
        ref=Counter(the_profile(n,w) for w in literal(n,m,False))
        assert hist==Counter({k:v*factorial(n)**2 for k,v in ref.items()})
    print(json.dumps(dict(n=n,m=m,parent_maps=len(F),weighted=sum(hist.values()),
                          words=T.total,profiles=len(hist),literal=n<=4 or m<=4),sort_keys=True),flush=True)


if __name__=='__main__':
    for n in range(2,7):
        F=list(shapes(n))
        for m in (0,2,4,6,8,10):
            if n<=4 and m>6:
                continue
            check(n,m,F)
