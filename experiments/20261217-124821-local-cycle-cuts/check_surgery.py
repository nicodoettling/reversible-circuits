"""Audit virtual and literal cycle moves on exact words with nonempty gaps."""
from itertools import permutations
from random import Random
from math import factorial
from collections import Counter
import json
from local import edge,cycles,evaluate,spelling,surgery,support,pairs


def audit(order,chain,rng):
    k=len(order)
    n=k+3
    ring=tuple(edge(i,(i+1)%k) for i in range(k))
    p=evaluate(n,[ring[q] for q in order])
    times=tuple(order.index(j) for j in range(k))
    rises=sum(x<y for x,y in zip(times,times[1:]+times[:1]))
    assert len(cycles(p,range(k)))==2
    lost=any(p[i]==i for i in range(k))
    assert lost==(rises in (1,k-1))
    w=[]
    I=[]
    for j in order:
        I.append(len(w))
        w.extend([ring[j],edge(j,k)])
    w+=w[::-1]
    result,tape=surgery(n,w,I,chain,(k+1,k+2))
    assert evaluate(n,w)==tuple(range(n)) and pairs(result)>pairs(w)
    return lost,len(tape)


def test(k,seed=None):
    rng=Random(seed or 71)
    seen=Counter()
    lost=longest=number=0
    if seed is None:
        orders=permutations(range(k))
    else:
        orders=(tuple(rng.sample(range(k),k)) for _ in range(15))
    for order in orders:
        if seed is None and k<=5:
            chains=permutations(range(k-2))
        else:
            chains=[rng.sample(range(k-2),k-2)]
        for chain in chains:
            a,b=audit(order,chain,rng)
            lost+=a
            longest=max(longest,b)
            number+=1
        if seed is None:
            V=set(range(k))
            pi=evaluate(k,[edge(i,(i+1)%k) for i in order])
            if pi not in seen:
                freq=Counter(spelling(k,pi,V,perm) for perm in permutations(range(k-2)))
                assert max(freq.values())<=8
                seen[pi]=max(freq.values())
    print(json.dumps(dict(k=k,seed=seed,checked=number,singleton=lost,largest=longest,
                          peak_preimages=max(seen.values(),default=None)),sort_keys=True),flush=True)


if __name__=='__main__':
    for k in range(3,8):
        test(k)
    for k in [8,12,20,36]:
        for seed in [71,991,1543]:
            test(k,seed)
