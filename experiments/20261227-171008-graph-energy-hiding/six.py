"""Short explicit paths from high reduced words. Test every change on its full cube."""
from itertools import permutations, product, combinations
import json
from collections import Counter,deque
from functools import lru_cache
from reduce import action, same, essential, names

def g(t,x,y):
    return (t,min(x,y),max(x,y))

def alphabet(E):
    return [g(t,x,y) for t in sorted(E) for x,y in combinations(sorted(E-{t}),2)]

def commute(a,b):
    return a[0] not in b[1:] and b[0] not in a[1:]

def reducible(w):
    return any(w[i]==w[j] and all(commute(w[i],x) for x in w[i+1:j])
               for i,j in combinations(range(len(w)),2))

def outer(w):
    for i in range(len(w)-3):
        yield (i,w[:i]+w[i+4:])

def relay(a,b,t,r):
    A,B,C=g(r,a,b),g(t,r,b),g(t,a,b)
    return (A,B,A,B,C)

@lru_cache(None)
def tables(u,E,goal):
    E=set(E)
    ext={}
    # Pool = essential plus four auxiliary names. More can only help.
    support=set(range(len(E)+4))
    assert E<=support
    extra=support-E
    if len(E)==3 and len(u)==1:
        t,a,b=u[0]
        cores=[relay(x,y,t,z)[:4] for x,y in [(a,b),(b,a)] for z in extra]
        cores+= [c[::-1] for c in cores]
    else:
        alph=alphabet(E|{min(extra)})
        n=len(E)+1
        table={}
        for i,j in product(alph,repeat=2):
            table.setdefault(action((i,j),n),[]).append((i,j))
        cores=[(i,j)+w for i,j in product(alph,repeat=2)
                for w in table.get(action((j,i)+u,n),())]
    if len(E)>3:
        cores=[tuple(g(*(j if i==len(E) else i for i in a)) for a in c)
               for c in cores for j in sorted(extra)]
    for v in cores:
        assert same(v,u)
        for a in alphabet(support):
            # All insertions of a commuting cancellable pair into v.
            for i in range(5):
                for j in range(i,5):
                    if j>i and not commute(a,v[j-1]):break
                    q=v[:i]+(a,)+v[i:j]+(a,)+v[j:]
                    if len(names(q)-E)<goal:continue
                    for y in outer(q):
                        ext.setdefault(y,q)
    return ext

def path_search(w,e,goal):
    u=next(((a,) for a in alphabet(e) if same((a,),w)),None)
    if u is None:
        # Keep a canonical product using only essential names or one auxiliary name.
        alph=alphabet(e|{len(e)})
        n=len(e)+4
        look={action(v,n):v for v in product(alph,repeat=2)}
        for a,b in product(alph,repeat=2):
            t=action((b,a)+w,n)
            if t in look:
                u=(a,b)+look[t]
                break
    if not u:return None
    ext=tables(u,tuple(sorted(e)),goal)
    seen={w}
    todo=deque([[w]])
    while todo:
        path=todo.popleft()
        x=path[-1]
        for y in outer(x):
            if y in ext:return path+[ext[y]]
        for i in range(5):
            if commute(x[i],x[i+1]):
                z=x[:i]+(x[i+1],x[i])+x[i+2:]
                if z not in seen:
                    todo.append(path+[z]);seen.add(z)
        # Refill any four consecutive positions in a five-letter identity
        # while keeping one end fixed. Only the displayed relay family is needed.
        for j in (0,1):
            v=x[j:j+5]
            if not same(v,()):continue
            for z0 in connected_relays(len(e)+4,v[0],v[4]):
                z=x[:j]+z0+x[j+5:]
                if z in seen or len(names(z)-e)<goal:continue
                todo.append(path+[z]);seen.add(z)
    return None

@lru_cache(None)
def relays(n):
    from collections import defaultdict
    front,back=defaultdict(set),defaultdict(set)
    for a,b,t,r in permutations(range(n),4):
        v=relay(a,b,t,r)
        for k in range(5):
            x=v[k:]+v[:k]
            for w in (x,x[::-1]):
                front[w[0]].add(w)
                back[w[4]].add(w)
    return front,back

def connected_relays(n,a,b):
    front,back=relays(n)
    return sorted(front[a]|back[b])

def test(row):
    x=tuple(map(tuple,row['g']))
    E=essential(x)
    if not E:return 'identity'
    y=sorted(E)+sorted(names(x)-E)
    w=tuple(g(y.index(t),y.index(a),y.index(b)) for t,a,b in x)
    e=set(range(len(E)))
    goal=row['free']-2
    assert essential(w)==e and len(names(w)-e)==goal+2
    assert not reducible(w)
    path=path_search(w,e,goal)
    if path is None:
        print(json.dumps(dict(failed=w,essential=len(e),floor=goal)))
        return 'unresolved'
    assert path[0]==w and reducible(path[-1])
    for v in path:
        assert len(names(v)-e)>=goal
        assert all(t not in (i,j) and i<j for t,i,j in v)
        assert same(v,w)
    for a,b in zip(path,path[1:]):
        assert set(outer(a))&set(outer(b))
    print(json.dumps(dict(floor=goal,essential=len(e),path=path),separators=(',',':')))
    return str(len(path)-1)+' moves'

def main():
    c=Counter()
    for line in open("fast-6-3-1.jsonl"):
        row=json.loads(line)
        if 'g' not in row:
            assert row['survivors']==sum(c.values())
            break
        c[test(row)]+=1
    print(json.dumps(dict(six=c),sort_keys=True))

if __name__=="__main__":main()
