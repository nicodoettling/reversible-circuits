"""Cyclic rigid identity core and the six joins. All truth-table checks are exact."""
import collections
import itertools
import math
import json
import functools
from proof_paths import gates
def apply(g,x):
    a,b,t=g
    return x^(((x>>a)&(x>>b)&1)<<t)

def image(w,x):
    for g in reversed(w):
        x=apply(g,x)
    return x

def base(n):
    return [((1<<(1<<n))-1)//((1<<(1<<j))+1)<<(1<<j) for j in range(n)]
@functools.lru_cache(maxsize=131072)
def truth(w,n):
    x=base(n)
    for a,b,t in reversed(w):
        x[t]^=x[a]&x[b]
    return tuple(x)

@functools.cache
def count(w):
    # Return None if multiplicity does not force both full lists of names.
    n=1+max(max(g) for g in w)
    p=truth(w,n)
    targets=[i for i,(u,v) in enumerate(zip(base(n),p)) if u!=v]
    pairs=[(a,b) for a,b in itertools.combinations(range(n),2) if image(w,(1<<a)|(1<<b))!=((1<<a)|(1<<b))]
    if len(targets)<3 or len(pairs)<3:
        return None
    opts=[a+(b,) for a in pairs for b in targets if b not in a]
    # Enumerate assignments of four targets and four pairs independently.
    def cover(lat):
        pool=set(lat)
        return [v for v in itertools.product(lat,repeat=4) if set(v)==pool]
    ok=set(opts)
    tp=cover(targets)
    h=[]
    for c in cover(pairs):
        for t in tp:
            v=tuple(a+(b,) for a,b in zip(c,t))
            if all(g in ok for g in v) and truth(v,n)==p:
                h.append(v)
                if len(h)>1:
                    return 2
    assert h==[w]
    return 1


def order(w,n):
    unseen=set(range(1<<n))
    lengths=[]
    while unseen:
        x=min(unseen)
        l=0
        while x in unseen:
            unseen.remove(x)
            x=image(w,x)
            l+=1
        lengths.append(l)
    return lengths,math.lcm(*lengths)

def join(n,u):
    v=n,n+1,n+2,n+3,n+4,n+5
    return ((v[4],v[5],v[2]),(v[2],v[3],v[0]),(v[0],v[1],u))

def windows(w):
    return [w[j:j+4] for j in range(len(w)-3)]
def one_case(r,n):
    letters=[x for x in gates[1:] if max(x)<n]
    first=(1,2,0)
    def choices(g):
        a,b,t=g
        return [q for q in letters if t in q[:2] or q[2] in (a,b)]
    adj={g:choices(g) for g in letters}
    def dfs(s):
        if len(s)<r:
            for g in adj[s[-1]]:
                yield from dfs(s+(g,))
            return
        if first not in adj[s[-1]]:
            return
        pts=set(s[0][:2])&set(s[-1][:2])
        if not pts:
            return
        lens,d=order(s,n)
        if d%2==0 or d>35:
            return
        if not all(count(w)==1 for w in windows(s+(s+s)[:3])):
            return
        for t in sorted(pts):
            q=join(n,t)
            bound=windows(q+s[:3])+windows(q+tuple(reversed(s))[:3])
            if all(count(w)==1 for w in bound):
                yield dict(physical_width=n,core=s,order=d,cycles=sorted(lens),join=q,checked=bound)
    return next(dfs((first,)),None)

if __name__=="__main__":
    for length,n in ((3,4),(3,5),(3,6),(5,4),(5,5),(7,4)):
        print("attempt",length,n,file=__import__("sys").stderr,flush=True)
        result=one_case(length,n)
        if result:
            print(json.dumps(result))
            break
    else:
        raise LookupError()
