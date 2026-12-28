"""Literal seven-slot closure under exact four-slot refills at every width.

A letter is (target, smaller control, larger control). No relation table from
the length-ten enumeration is required. Python integers hold truth columns.
"""
import collections
import functools
import itertools
import json
import sys
import hashlib

a,b,c,h=(0,2,3),(0,1,4),(1,0,4),(1,2,3)
U,V=(a,b,c,a,b),(h,b,c,b,h)
fixed=5
spares=(a,a)
def wires(w):
    return set(itertools.chain(*w))
def relabel(w,d):
    return tuple((d[t],min(d[i],d[j]),max(d[i],d[j])) for t,i,j in w)
def first(w,r):
    # Fixed names are held pointwise. Resolve ties later if necessary.
    d={i:i for i in range(r)}
    for t,i,j in w:
        for x in (t,i,j):
            if x not in d:
                d[x]=len(d)
    return relabel(w,d),tuple(d)
def orbit(w,r):
    """Lexicographically least under all relabelings of the unfixed wires."""
    q,d=first(w,r)
    extra=len(d)-r
    tied=[]
    reached=r
    for t,i,j in q:
        if t>=reached:
            reached=t+1
        if i>=reached and j>=reached:
            tied.append((i,j))
        reached=max(reached,j+1)
    if not tied:
        return q,extra,1
    images=[q]
    for i,j in tied:
        f=list(range(len(d)))
        f[i],f[j]=j,i
        images+=[relabel(l,f) for l in images]
    return min(images),extra,images.count(q)

@functools.cache
def start(n):
    return tuple(sum(1<<j for j in range(1<<n) if (j>>i)&1) for i in range(n))
def truth(w,n):
    cols=list(start(n))
    for t,i,j in reversed(w):
        cols[t]^=cols[i]&cols[j]
    return tuple(cols)
def essential(out):
    x=start(len(out))
    return tuple(i for i,v in enumerate(out) if v!=x[i] or any(
        ((q^(q>>(1<<i)))&~x[i]) for j,q in enumerate(out) if j!=i))

@functools.cache
def pairs(n):
    # Distinct tuples can hash to the same value. Test full equality later.
    gs=[(t,i,j) for t in range(n) for i,j in itertools.combinations(range(n),2) if t!=i and t!=j]
    table={}
    for l in gs:
        for r in gs:
            table.setdefault(hash(truth((l,r),n)),[]).append((l,r))
    return gs,table
@functools.cache
def covers(out,r):
    n=len(out)
    gs,table=pairs(n)
    found=set()
    y=list(out)
    for l in gs:
        t,i,j=l
        y[t]^=y[i]&y[j]
        for s in gs:
            p,u,v=s
            y[p]^=y[u]&y[v]
            for z in table.get(hash(tuple(y)),()):
                w=(l,s)+z
                if truth(w,n)==out:
                    q,k,_=orbit(w,r)
                    found.add((q,k))
            y[p]^=y[u]&y[v]
        y[t]^=y[i]&y[j]
    return sorted(found)

@functools.cache
def forms(q):
    nw=max(wires(q))+1
    active=essential(truth(q,nw))
    r=len(active)
    nmax=r+(12-r)//2
    # A name used once is essential. Even the old representation fits.
    assert 0<r<=nw<=nmax
    inv=active+tuple(i for i in range(nw) if i not in active)
    z=relabel(q,{v:j for j,v in enumerate(inv)})
    out=truth(z,nmax)
    assert essential(out)==tuple(range(r))
    return active,covers(out,r)
@functools.cache
def layouts(count,k):
    # Old names are distinct. New ones are interchangeable before insertion.
    res=[]
    def visit(f,n):
        if len(f)==k:
            res.append(tuple(f))
            return
        for i in range(n):
            if i not in f:
                visit(f+[i],n)
        visit(f+[n],n+1)
    visit([],count)
    return res

@functools.lru_cache(maxsize=16384)
def fills(w,total):
    q,lab=first(w,0)
    support,classes=forms(q)
    names=tuple(lab[i] for i in support)
    loose=tuple(j for j in range(total) if j not in names)
    more=loose+tuple(range(total,total+6))
    result=[]
    for z,k in classes:
        for where in layouts(len(loose),k):
            m=names+tuple(more[i] for i in where)
            result.append(relabel(z,m))
    assert w in result
    return tuple(set(result))

def close(u,v,limit):
    word=orbit(u+spares,fixed)[0]
    target=orbit(v+spares,fixed)[0]
    assert truth(word,fixed)==truth(target,fixed)
    seen={word}
    frontier=[word]
    weights=collections.Counter()
    steps=0
    for j,w in enumerate(frontier):
        if j%1000==0:
            print("expanded",j,"queue",len(frontier),"forms",forms.cache_info(),
                  "products",covers.cache_info(),file=sys.stderr,flush=True)
        assert j<limit
        q,k,sym=orbit(w,fixed)
        assert q==w
        assert truth(w,fixed+k)==truth(target,fixed+k)
        weights[k,sym]+=1
        for i in range(4):
            for z in fills(w[i:i+4],fixed+k):
                steps+=1
                y=orbit(w[:i]+z+w[i+4:],fixed)[0]
                if y not in seen:
                    assert y!=target,"Target reached"
                    frontier.append(y)
                    seen.add(y)
    digest=hashlib.sha256()
    for q in sorted(frontier):
        digest.update(bytes(itertools.chain(*q)))
    return dict(kind="seven-slot component",word=u,other=v,orbits=len(seen),cases=steps,
                reached=False,counts=[[k,b,c] for (k,b),c in sorted(weights.items())],
                sha256=digest.hexdigest(),patterns=forms.cache_info().currsize,products=covers.cache_info().currsize)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    print(json.dumps(close(U,V,int(sys.argv[1]))),flush=True)
    print(json.dumps(close(V,U,int(sys.argv[1]))),flush=True)
