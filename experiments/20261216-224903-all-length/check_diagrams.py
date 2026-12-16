"""Generate abstract diagrams directly by sweeping chronological ports.

The generator never contracts or interchanges sites. The only arithmetic
it uses is weight conservation at the current vertex. Test both fibers.
"""
from itertools import product, permutations
from collections import Counter
import json
from current import SOURCE,SINK,Wire,net,transport,reduce_one,partition


def generate(charges,upper):
    def sweep(i,active,edges,unary):
        if i==len(charges):
            if upper:
                if len(active)!=1 or active[0][1]!=1:
                    return
                edges=edges+(Wire(active[0][0],SINK,1,0),)
            elif active:
                return
            assert not unary%2
            for b in range(1<<(unary//2)):
                yield net(upper,charges,edges,b)
            return
        name,q=charges[i]
        for ports in ([(0,1)] if upper else [(0,),(1,),(0,1)]):
            for ins in product((False,True),repeat=len(ports)):
                take=[(name,p) for p,use in zip(ports,ins) if use]
                give=[(name,p) for p,use in zip(ports,ins) if not use]
                for rows in permutations(active,len(take)):
                    s=q+sum(w for p,w in rows)
                    if len(give)==2:
                        ways=[(w,s-w) for w in range(1,s)]
                    elif give:
                        ways=[(s,)] if s>0 else []
                    else:
                        ways=[()] if s==0 else []
                    for weights in ways:
                        nxt=tuple(r for r in active if r not in rows)+tuple(zip(give,weights))
                        for digits in product(*(range(w) for p,w in rows)):
                            added=tuple(Wire(p,u,w,d) for (p,w),u,d in zip(rows,take,digits))
                            yield from sweep(i+1,nxt,edges+added,unary+(len(ports)==1))
    yield from sweep(0,((SOURCE,1),) if upper else (),(),0)


def test(k,total):
    events=Counter()
    for signed in product([i for i in range(-total,total+1) if i],repeat=k):
        if sum(signed)!=0 or sum(max(0,i) for i in signed)!=total:
            continue
        charges=tuple(enumerate(signed))
        events['lists']+=1
        lower=set(generate(charges,False))
        if lower:
            events['feasible']+=1
        for g in generate(charges,True):
            h=transport(g,True)
            lower.remove(h)
            assert transport(h,True)==g and partition(h)==partition(g)
            events['pairs']+=1
            for f in (g,h):
                while f.charges:
                    j=next(i for i in range(len(f.charges)-1)
                           if f.charges[i][1]>0>f.charges[i+1][1])
                    f,token=reduce_one(f,j)
                    kind=token[0]
                    if kind=='zero':
                        kind+='_'+('root' if token[1]<0 else 'cycle')
                    events[kind]+=1
        assert not lower
    print(json.dumps(dict(k=k,total=total,**events),sort_keys=True),flush=True)


if __name__=='__main__':
    test(0,0)
    for total in range(1,5):
        for k in range(2,min(2*total,4)+1):
            test(k,total)
