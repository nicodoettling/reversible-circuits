"""Exhaustive cut accounting for small, deterministic three-wire words."""
from itertools import product
import json


def contact_check(w,r):
    n=len(w)
    J=n//r
    prev=[next((j for j in range(i-1,-1,-1) if w[i]&w[j]),-1) for i in range(n)]
    nxt=[next((j for j in range(i+1,n) if w[i]&w[j]),-1) for i in range(n)]
    edges={(j,i) for i,j in enumerate(prev) if j>=0}
    edges.update((i,j) for i,j in enumerate(nxt) if j>=0)
    assert max(sum(i in e for e in edges) for i in range(n))<=8
    for i in range(n):
        live=[j for j in range(i) if nxt[j]<0 or nxt[j]>=i]
        assert all(not w[a]&w[b] for a in live for b in live if a<b)
    last=set(range(n-r,n))
    D=1
    while last:
        done={last.pop()}
        while (new:={i for i in last if any(w[i]&w[j] for j in done)}):
            last-=new
            done|=new
        D=max(D,len(done))
    covered=all(prev[i]>=0 for i in range(r,n))
    checked=0
    boundary=0
    cuts=[]
    for mask in range(1,1<<(n-1)):
        color=[mask>>i&1 for i in range(n)]
        b=sum(color[a]!=color[c] for a,c in edges)
        k=min(sum(color),n-sum(color))
        cuts.append((b,k))
        conflicts=sum(len({color[j] for j in range(i) if nxt[j]==i})==2
                      for i in range(n))
        assert conflicts<=b
        checked+=1
        if not covered:
            continue
        flips={i for i in range(r,n) if color[prev[i]]!=color[i]}
        assert len(flips)<=b
        copy=color[:r]
        for i in range(r,n):
            copy.append(copy[prev[i]]^(i in flips))
        assert color==copy
        counts=[sum(color[i:i+r]) for i in range(r,n,r)]
        W=sum(min(c,r-c) for c in counts)
        W+=r*sum((a>r/2)!=(b1>r/2) for a,b1 in zip(counts,counts[1:]))
        V=sum(min(a+b1,2*r-a-b1) for a,b1 in zip(counts[:-2],counts[1:-1]))
        assert W<=12*D*(V+b)
        boundary+=1
    b,k=min(cuts,key=lambda z:z[0]/z[1])
    for v in [range(n),[i*i%5 for i in range(n)]]:
        assert b*b*(n*sum(x*x for x in v)-sum(v)**2)<=(
            16*k*k*n*sum((v[a]-v[c])**2 for a,c in edges))
    return checked,boundary,b>0


alphabet=[frozenset(c) for c in [(0,1,2),(3,4,5),(1,4,6)]]
for n,r in [(8,2),(10,2),(12,3)]:
    # Periodic tail, including words with no cross-contact between groups.
    values=[contact_check(tuple(z[i%len(z)] for i in range(n)),r)
            for z in product(alphabet,repeat=4)]
    print(json.dumps(dict(length=n,chunk=r,words=len(values),
                     cuts=sum(t[0] for t in values),last=sum(t[1] for t in values),
                     connected=sum(t[2] for t in values)),sort_keys=True))
