"""A separate oracle reads full ranks, then checks decoded profiles."""
from bisect import bisect_left
import json
from random import Random
from codebook import Grouped
from walk import Cursor,make_cursor
from observe import Observer
from check_grouped import counts
from check_sampler import SEEDS


def tiny(V,w,h):
    intervals=[(r,r,r+1) for r in range(V)]
    x=Cursor(V,w,h)
    tests=0
    for p in range(2*x.L):
        for r in range(V):
            c=Cursor(V,w,h,r,p)
            obs=Observer(c,intervals)
            assert obs.profile()==r
            tests+=1
    print(json.dumps(dict(V=V,w=w,h=h,states=tests),sort_keys=True),flush=True)


def check(n,m):
    S=Grouped(n,m)
    profiles,_,ends=zip(*S.intervals())
    last=[x-1 for x in ends]
    for rev in (False,True):
        c=make_cursor(S,reversible=rev)
        obs=Observer(c,S.intervals())
        seen=set()
        jumps=0
        evaluated=0
        for seed in SEEDS:
            rng=Random(seed)
            for i in range(1024):
                old=obs.profile()
                obs.step(rng)
                key=obs.profile()
                seen.add(key)
                jumps+=key!=old
                r=c.read()
                assert key==profiles[bisect_left(last,r)]
                if i%127==0:
                    assert counts(S.decode(r))==key
                    evaluated+=1
        print(json.dumps(dict(n_bits=n.bit_length(),m=m,L=c.L,reversible=rev,
                              steps=3072,changes=jumps,words=evaluated,profiles=len(seen)),
                         sort_keys=True),flush=True)


if __name__=='__main__':
    for size in [(3,1,1),(5,2,1),(7,1,3),(13,1,1),(19,2,2),(31,2,2)]:
        tiny(*size)
    for n,m in [(3,4),(4,6),(6,8),(100,20),(2**256,12),(2**1024,6)]:
        check(n,m)
