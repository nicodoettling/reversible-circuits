"""Independent counts for four-letter fibers by 2+2 factorization.

The 16-wire products are only used through the essential bits of one word.
Nothing about the proposed separating set or the search rules is needed.
"""
import collections
import itertools
import json
import math
import sys
import hashlib
from island import truth,essential,relabel,wires,pairs,start

def decode(v):
    assert 0<v<2**48
    a=tuple((v>>j)&15 for j in range(44,-1,-4))
    q=tuple(tuple(a[h:h+3]) for h in range(0,12,3))
    assert all(x<y and t not in (x,y) for t,x,y in q)
    return q
def shape(q):
    n=max(wires(q))+1
    s=essential(truth(q,n))
    r=len(s)
    m=r+(12-r)//2
    assert n<=m and wires(q)==set(range(n))
    ids=s+tuple(j for j in range(n) if j not in s)
    target=truth(relabel(q,{v:i for i,v in enumerate(ids)}),m)
    assert essential(target)==tuple(range(r))
    return m,r,target

def count(m,r,y):
    gs,table=pairs(m)
    histogram=collections.Counter()
    z=list(y)
    for a in gs:
        t,i,j=a
        z[t]^=z[i]&z[j]
        for b in gs:
            u,l,k=b
            z[u]^=z[l]&z[k]
            hits=table.get(hash(tuple(z)))
            if hits:
                for q in hits:
                    w=(a,b)+q
                    if truth(w,m)==y:
                        assert set(range(r))<=wires(w)
                        histogram[len(wires(w))-r]+=1
            z[u]^=z[l]&z[k]
        z[t]^=z[i]&z[j]
    assert tuple(z)==y and histogram
    total=0
    for extra,c in histogram.items():
        small=math.comb(m-r,extra)
        # Each fixed subset of extra names has the same number of expressions.
        assert c%small==0
        total+=(c//small)*math.comb(16-r,extra)
    return total

def main(src,dest):
    by_size=collections.defaultdict(dict)
    with open(src) as f:
        for line in f:
            k=int(line)
            m,r,out=shape(decode(k))
            by_size[m].setdefault((r,out),[]).append(k)
    with open(dest,"w") as f:
        for m,tasks in sorted(by_size.items()):
            print("width",m,"products",len(tasks),file=sys.stderr,flush=True)
            pairs.cache_clear()
            histogram=collections.Counter()
            mass=0
            queries=0
            for i,((r,out),codes) in enumerate(tasks.items()):
                if i%100==0:
                    print("counts",m,i,"of",len(tasks),file=sys.stderr,flush=True)
                n=count(m,r,out)
                histogram[r]+=1
                mass+=n*len(codes)
                queries+=len(codes)
                for k in codes:
                    print(k,n,file=f)
            f.flush()
            print(json.dumps(dict(width=m,distinct_products=len(tasks),patterns=queries,
                                  essential=histogram,total_class_sizes=mass)),flush=True)
    with open(dest,"rb") as f:
        print(json.dumps(dict(file="counts",sha256=hashlib.sha256(f.read()).hexdigest())))
if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    main(*sys.argv[1:])
