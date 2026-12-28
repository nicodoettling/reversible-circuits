"""Find the best height for one pair and two orderings with nine fixed essential names."""
import itertools,sys,hashlib,json
from collections import Counter
sys.path.insert(0,"../20261226-192101-spreading-and-hiding")
import island as q

def emit(**v):print(json.dumps(v,sort_keys=True,separators=(',',':')),flush=True)

def orbit(w,r):
    return q.orbit(w,r)[0]

def reconstruct(parent,x,r):
    route=[]
    while parent[x] is not None:
        u,i,y=parent[x]
        route.append((u,i,y,x))
        x=u
    p=list(range(r+6))
    v=[x]
    for u,i,y,x in reversed(route):
        assert q.relabel(u,p)==v[-1]
        z=q.relabel(y,p)
        assert v[-1][:i]+v[-1][i+4:]==z[:i]+z[i+4:]
        w=max(q.wires(z)|q.wires(v[-1]))+1
        assert q.truth(v[-1][i:i+4],w)==q.truth(z[i:i+4],w)
        v.append(z)
        extras=max(q.wires(x))+1-r
        choices=sorted(a for a in q.wires(z) if a>=r)
        assert extras==len(choices)
        for t in itertools.permutations(choices):
            p=list(range(r))+list(t)+[i for i in range(r,r+6) if i not in t]
            if q.relabel(x,p)==z:break
        else:raise ValueError("not a relabeling")
    if v[-1]!=x:
        assert v[-1][:-2]==x[:-2] and v[-1][-1]==v[-1][-2] and x[-1]==x[-2]
        v.append(x)
    return v

def close(u,v,level,cap,r):
    assert q.essential(q.truth(u,r))==tuple(range(r))
    assert q.truth(u,r)==q.truth(v,r)
    pair=((r,r+1,r+2),)*2
    src=orbit(u+pair,r)
    dst=orbit(v+pair,r)
    parent={src:None}
    ext=set()
    frontier=[src]
    totals=Counter()
    for j,w in enumerate(frontier):
        if j%5000==0:
            print("level",level,"visited",j,"queue",len(frontier),"exteriors",len(ext),
                  "forms",q.forms.cache_info().currsize, file=sys.stderr,flush=True)
        assert j<cap and len(q.wires(w))-r>=level
        nw=max(q.wires(w))+1
        assert q.truth(w,nw)==q.truth(u,nw)
        for i in range(len(w)-3):
            e=(i,orbit(w[:i]+w[i+4:],r))
            if e in ext:continue
            ext.add(e)
            for block in q.fills(w[i:i+4],nw):
                totals["fills"]+=1
                y=w[:i]+block+w[i+4:]
                if len(q.wires(y))-r<level:continue
                x=orbit(y,r)
                if x in parent:continue
                parent[x]=w,i,y
                frontier.append(x)
                if x==dst:
                    route=reconstruct(parent,dst,r)
                    assert route[0]==src and route[-1]==dst
                    assert min(len(q.wires(a))-r for a in route)>=level
                    return dict(reached=True,expanded=j+1,route=route)
    dig=hashlib.sha256()
    for word in sorted(parent):dig.update(bytes(itertools.chain(*word)))
    return dict(reached=False,orbits=len(parent),exteriors=len(ext),trials=totals['fills'],
                sha256=dig.hexdigest())

def run(u,v,r,cap):
    for level in (3,2,1,0):
        record=close(u,v,level,cap,r)
        emit(start=u,end=v,level=level,**record)
        if record['reached']:break

if __name__=="__main__":
    for row in map(json.loads,open('extras.jsonl')):
        if 'disconnected' in row:
            u,v=(tuple(map(tuple,x)) for x in row['disconnected'])
            run(u,v,9,int(sys.argv[1]))
