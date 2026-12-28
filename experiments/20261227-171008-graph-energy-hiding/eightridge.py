"""Crossings at positive support floors with one spare pair, all six-gate outliers."""
from criterion import groups
from ridge import q,orbit,reconstruct,emit
from functools import lru_cache
import sys,time,resource,hashlib,itertools
q.fills=lru_cache(1024)(q.fills.__wrapped__)
r=11
pair=((r,r+1,r+2),)*2

def explore(u,targets,level,cap):
    src=orbit(u+pair,r)
    parent={src:None}
    ext=set()
    frontier=[src]
    count=0
    for j,w in enumerate(frontier):
        if j>=cap:
            return dict(exhausted=False,expanded=j,discovered=len(frontier))
        assert len(q.wires(w))-r>=level
        nw=max(q.wires(w))+1
        assert nw<=r+6 and q.truth(w,nw)==q.truth(u,nw)
        for i in range(len(w)-3):
            e=(i,orbit(w[:i]+w[i+4:],r))
            if e in ext:continue
            ext.add(e)
            for block in q.fills(w[i:i+4],nw):
                count+=1
                y=w[:i]+block+w[i+4:]
                if len(q.wires(y))-r<level:continue
                x=orbit(y,r)
                if x in parent:continue
                parent[x]=w,i,y
                frontier.append(x)
    dig=hashlib.sha256()
    for word in sorted(parent):dig.update(bytes(itertools.chain(*word)))
    reached={}
    for k,target in targets.items():
        dest=orbit(target+pair,r)
        if dest not in parent:continue
        route=reconstruct(parent,dest,r)
        assert route[0]==src and route[-1]==dest
        assert min(len(q.wires(a))-r for a in route)>=level
        reached[k]=route
    return dict(exhausted=True,orbits=len(parent),exteriors=len(ext),trials=count,
                sha256=dig.hexdigest(),reached=reached)

def solve(i,G,p5,cap):
    V=[g[0] for g in G]
    assert all(len(g)==1 for g in G)
    assert q.essential(q.truth(V[0],r))==tuple(range(r))
    assert all(q.truth(v,r)==q.truth(V[0],r) for v in V)
    for level in (3,2,1):
        need=set(range(len(V)))
        while len(need)>1:
            j=min(need)
            need.remove(j)
            rec=explore(V[j],{k:V[k] for k in need},level,cap)
            emit(row=i,parts5=p5,level=level,root=j,remaining=sorted(need),**rec)
            print(i,level,j,rec.get('orbits'),rec.get('trials'),
                  q.forms.cache_info().currsize,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  round(time.perf_counter()-start,2),file=sys.stderr,flush=True)
            assert rec['exhausted']
            need.difference_update(rec['reached'])

if __name__=="__main__":
    assert __debug__
    start=time.perf_counter()
    cap,limit=map(int,sys.argv[1:])
    ordered=[(i,G,k) for i,(G,k) in enumerate(groups(),1) if i>2]
    ordered.sort(key=lambda t:(-t[-1],t[0]))
    for i,G,p5 in ordered[:limit or len(ordered)]:solve(i,G,p5,cap)
