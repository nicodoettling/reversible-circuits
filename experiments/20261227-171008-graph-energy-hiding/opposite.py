"""Cross-check sparse rank 3, reversing the ordering priority and changing product evaluation."""
import sys
import evenrank as e
import extras,replay
from collections import defaultdict
from sparse import commute,trace,emit
from itertools import chain

def priority(w,n):
    # Score a wire more highly for control uses this time.
    degree=[0]*n
    for t,x,y in w:
        degree[t]+=1
        degree[x]+=16
        degree[y]+=16
    keys=[]
    for i in range(len(w)-1,-1,-1):
        t,x,y=w[i]
        a,b=degree[x],degree[y]
        if a<b:a,b=b,a
        z=(a,b,degree[t])
        for j in range(i+1,len(w)):
            v,c,d=w[j]
            if v==x or v==y or t==c or t==d:break
            if z<keys[-(j-i)]:return False
        keys.append(z)
    return True

def layouts(w):
    seen={w}
    todo=[w]
    for v in todo:
        for i in range(len(w)-1):
            if commute(v[i],v[i+1]):
                z=v[:i]+(v[i+1],v[i])+v[i+2:]
                if z not in seen:
                    todo.append(z);seen.add(z)
    return seen

def parts(V,h):
    global prev,as4
    if len(V[0])<=h:
        if h==5 and len(as4)>1:
            emit(full4=as4,parts5=1)
        return [list(V)]
    if h==4:
        prev=[layouts(w) for w in V]
        assert all({trace(x) for x in group}=={w} for w,group in zip(V,prev))
    else:assert h==5
    cls=list(range(len(V)))
    mark={}
    for i,F in enumerate(prev):
        for v in F:
            for j in range(len(v)-h+1):
                key=j,v[:j]+v[j+h:]
                t=mark.setdefault(key,i)
                a,b=cls[i],cls[t]
                if a!=b:cls=[min(a,b) if z==max(a,b) else z for z in cls]
    result=[[V[j] for j,z in enumerate(cls) if z==i] for i in sorted(set(cls))]
    if h==4:as4=result
    if h==5 and len(as4)>1:
        emit(full4=as4,parts5=len(result))
    return result

if __name__=="__main__":
    e.begin=e.perf_counter()
    e.simple=priority
    e.components=parts
    extras.forms=replay.truth_polynomial
    assert e.align is extras.align
    e.search_rank(*map(int,sys.argv[1:]))
