"""Group open five-letter equalities by free commuting swaps and wire symmetry."""
from proof_paths import rows,gates,number,commute,truth,inputs,unpack
import collections
import itertools
import functools
import sys
import json

@functools.cache
def patterns(q):
    """Match the next gate, fixing all labels already named."""
    g,names=q
    a,b,t=gates[g]
    o=[(t,a,b)]
    if a not in names and b not in names:
        o.append((t,b,a))
    result=[]
    for order in o:
        d=names+tuple(v for v in order if v not in names)
        u,i,j=map(d.index,order)
        result.append(((u,min(i,j),max(i,j)),d))
    return result

def options(u,v):
    # Lex minimum named trace over both sides. A certificate retains a labeling.
    w=u+v
    def rec(remaining,names):
        if not remaining:
            return (),names
        best=None
        available=[]
        for i,k in enumerate(remaining):
            if k>=5 and remaining[0]<5:
                break
            if any(not commute(w[t],w[k]) for t in remaining[:i]):
                continue
            if any(w[k]==w[t] for t in remaining[:i]):
                continue
            for key,d in patterns((w[k],names)):
                if best is None or key<best:
                    best=key
                    available=[]
                if key==best:
                    available.append((remaining[:i]+remaining[i+1:],d))
        tail,d=min(rec(*pair) for pair in available)
        return (best,)+tail,d
    return rec(tuple(range(10)),())

def trace(u,v):
    choices=[]
    for rev in (False,True):
        for swap in (False,True):
            a,b=(v,u) if swap else (u,v)
            if rev:
                a,b=a[::-1],b[::-1]
            rep,names=options(a,b)
            choices.append((rep,names,rev,swap))
    return min(choices)

@functools.lru_cache(maxsize=16384)
def split(w):
    # Ordered bits of w consist of U and V in their own reading order.
    conflict=[0]*10
    for i,x in enumerate(w):
        conflict[i]=sum(1<<j for j,y in enumerate(w) if not commute(x,y))
    parts=[]
    unseen=set(range(10))
    while unseen:
        r=unseen.pop()
        p=[r]
        for j in p:
            more=[k for k in unseen if conflict[j]>>k&1]
            unseen.difference_update(more)
            p+=more
        if len(p)>5:
            return
        parts.append(p)
    for k in range(1,1<<len(parts)):
        indices=sorted(j for i,block in enumerate(parts) if k>>i&1 for j in block)
        if len(indices)!=5 or indices[2]>=5:
            continue
        a=tuple(w[i] for i in indices if i<5)
        b=tuple(w[i] for i in indices if i>=5)
        if truth(a)==truth(b):
            return tuple(indices)

def data(words,paths):
    with open(paths) as f:
        for i,(w,r) in enumerate(rows(words),1):
            lines=[f.readline() for _ in range(5)]
            if not all(s.endswith("\n") for s in lines):
                return
            q=[]
            for j,line in enumerate(lines):
                k,l,n,*p=map(int,line.split())
                assert (k,l,n)==(i,j,w)
                q.append([unpack(t) for t in p])
            if not all(q):
                yield i,w,r,q
        assert not f.readline()

def words(r,c):
    a=r[c:]+r[:c]
    return a[:5],a[5:][::-1]
def shifts(q,c):
    for k in (1,-1,2,-2):
        j=(c+k)%5
        if q[j] and max(map(len,q[j]))+2*abs(k)<=9:
            yield k

def classify(relators,paths,target):
    reps={}
    hist=collections.Counter()
    with open(target,"w") as out:
        for i,w,r,q in data(relators,paths):
            for c,p in enumerate(q):
                if p:continue
                u,v=words(r,c)
                if split(u+v):
                    tag="split"
                elif next(shifts(q,c),None):
                    tag="rotate"
                else:
                    key,d,rev,swap=trace(u,v)
                    tag="same"
                    if key not in reps:
                        tag="new"
                        reps[key]=(i,c,w)
                        print(i,c,w,file=out,flush=True)
                hist[w,tag]+=1
    print(json.dumps(dict(kind="extra length",counts=[[n,a,b] for (n,a),b in sorted(hist.items())],
                          representatives=len(reps))))
if __name__=="__main__":
    classify(*sys.argv[1:])
