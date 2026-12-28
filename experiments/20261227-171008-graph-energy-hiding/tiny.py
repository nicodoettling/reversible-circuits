"""Literal three-gate local uniqueness. No reduction by wire renaming."""
from itertools import permutations,combinations,chain
from sparse import trace,connected,emit
from collections import defaultdict, Counter
import sys
sys.path.insert(0,"../20261226-192101-spreading-and-hiding")
import island
def test(n):
    gs=[(t,u,v) for t in range(n) for u,v in combinations([a for a in range(n) if a!=t],2)]
    seen={}
    c=Counter()
    for m in range(1,(n+1)//2+1):
        for w in permutations(gs,m):
            if len(set(chain.from_iterable(w)))<n or not connected(w):continue
            val=island.truth(w,n)
            assert len(island.essential(val))==n
            c[m]+=1
            q=trace(w)
            assert seen.setdefault(val,q)==q
            for t,a,b in w:
                h=(1<<a)|(1<<b)
                assert (val[t]>>h)&1
    emit(wires=n,words=dict(c),unique_products=len(seen))
if __name__=="__main__":
    for n in range(3,6):test(n)

