"""Join four-slot components by computing conjugations within the stated word."""
from opposite import layouts
from sparse import trace,emit,forms
from itertools import chain
from collections import Counter
import json,sys
sys.path.insert(0,"../20261226-192101-spreading-and-hiding")
import island as q

def steps(x,i,j,n):
    # A L W R -> L W R A. A two-copy pair implements the triple transfer.
    A,L,R=x[i],x[i+1],x[j]
    W=x[i+2:j]
    D=(L,A,L)
    if q.truth(D,n)!=q.truth((R,A,R),n):return
    if not all(q.truth(D+(g,),n)==q.truth((g,)+D,n) for g in W):return
    y=x[:i]+x[i+1:j+1]+(A,)+x[j+1:]
    assert q.truth(x,n)==q.truth(y,n)
    # Check every step between packed words with a pair at opposite ends.
    word=x[:i]+(L,L)+x[i:]
    for k,g in enumerate(W):
        pos=i+1+k
        assert word[pos:pos+4]==D+(g,)
        change=word[:pos]+(g,)+D+word[pos+4:]
        assert q.truth(word,n)==q.truth(change,n)
        word=change
    pos=i+1+len(W)
    change=word[:pos]+(R,A,R)+word[pos+3:]
    assert q.truth(word,n)==q.truth(change,n)
    assert change==y[:j+1]+(R,R)+y[j+1:]
    return trace(y),int(L!=R)

def connect(G,n):
    where={tuple(map(tuple,x)):j for j,g in enumerate(G) for x in g}
    labels=list(range(len(G)))
    moves=[]
    for diff in (0,1):
        for v,p in where.items():
            for x in sorted(layouts(v)):
                for i in range(len(x)-4):
                    for j in range(i+4,len(x)):
                        if (x[i+1]!=x[j])!=diff:continue
                        r=steps(x,i,j,n)
                        if r is None:continue
                        y,_=r
                        t=where[y]
                        if labels[p]==labels[t]:continue
                        a,b=labels[p],labels[t]
                        labels=[a if z==b else z for z in labels]
                        moves.append((p,t,x,i,j,diff))
                        if len(set(labels))==1:return moves
    return None

def records(n,which):
    for row in map(json.loads,open(which+str(n)+".jsonl")):
        if which=="opposite" and "full4" in row:
            yield row["full4"],row["parts5"]
        elif which=="even" and "groups4" in row:
            yield row["groups4"],len(row["groups5"])

def verify(n):
    def stats(filename):
        return list(map(json.loads,open(filename+str(n)+".jsonl")))
    a,b=stats("even"),[z for z in stats("opposite") if 'full4' not in z]
    for v in (a,b):
        for z in v:
            if "m" in z:
                z.pop("retained")
                z.pop("temp_bytes")
    assert a==b
    emit(match=True,names=n,summary=a[-1]['summary'])
    return a[-1]['summary']['disconnected4']

if __name__=="__main__":
    n=int(sys.argv[1])
    which=sys.argv[2]
    need=verify(n) if which=="opposite" else None
    c=Counter()
    for i,(G,k) in enumerate(records(n,which)):
        p=connect(G,n)
        if p is None:emit(index=i,failed=G,parts5=k)
        elif k>1 or n<=8:emit(index=i,steps=p,parts5=k)
        c[k,'unjoined' if p is None else 'different' if any(r[-1] for r in p) else 'equal']+=1
    if need is not None:assert sum(c.values())==need
    emit(names=n,source=which,counts=[[h,t,z] for (h,t),z in sorted(c.items())])
