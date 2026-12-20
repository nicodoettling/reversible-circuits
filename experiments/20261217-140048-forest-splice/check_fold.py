"""Literal projected transitions and reverse multiplicities of the cycle fold."""
from collections import Counter
from fractions import Fraction
from itertools import permutations,combinations,product
from random import Random
import json
from fold import setup,insert,release,step


def words(n,m):
    if not m:
        yield ()
        return
    for w in product(combinations(range(n),2),repeat=m-1):
        p=list(range(n))
        for a,b in w:
            p[a],p[b]=p[b],p[a]
        t=tuple(i for i,a in enumerate(p) if i!=a)
        if len(t)==2:
            yield w+(t,)


def test(n,m):
    ref=set(words(n,m))
    flow=Counter()
    for w in ref:
        total=0
        for join,pairs,names,H,L,R in setup(n,w):
            k=len(pairs)
            unit=Fraction(k,m*max(L,R))
            if join:
                ys=(insert(w,pairs,b,h) for b in range(2**(k-1)) for h in range(H))
            else:
                free=set(range(n))-{x for t in w for x in t}
                ys=(release(w,pairs,names,x) for x in permutations(free,k-1))
            for y in ys:
                assert y in ref and y!=w
                flow[w,y]+=unit
                total+=unit
        assert total<=Fraction(1,2)
    assert all(v==flow[y,x] for (x,y),v in flow.items())
    print(json.dumps(dict(n=n,m=m,states=len(ref),offdiag=len(flow),
                          mobile=len({x for x,y in flow}),balance=True),sort_keys=True),flush=True)


if __name__=='__main__':
    for n,m in [(2,0),(2,2),(3,4),(4,4),(4,6),(5,4),(6,6)]:
        test(n,m)
    w=((0,1),(2,3),(4,5))*2
    j,pairs,names,H,L,R=setup(6,w)[0]
    assert (j,H,L,R)==(True,6,24,2)
    x=insert(w,pairs,0,3)
    assert x==((0,1),(1,2),(1,3),(0,1),(2,3),(0,3))
    assert setup(6,x)[0][3:]==(6,24,2)
    assert setup(100,w)[0][-1]==96*95
    for seed in (71,991,1543):
        rng=Random(seed)
        # Repeated gate outside the packet set and two possible reverse choices.
        z=x+tuple((a+4,b+4) for a,b in x)+((10,11),)*4
        assert len(setup(14,z))==2
        changes=0
        for _ in range(120):
            y=step(14,z,rng)
            assert y[-4:]==z[-4:]
            p=list(range(14))
            for a,b in y:
                p[a],p[b]=p[b],p[a]
            assert p==list(range(14))
            changes+=z!=y
            z=y
        assert changes
        print(json.dumps(dict(seed=seed,n=14,m=16,steps=120,changes=changes),sort_keys=True))
