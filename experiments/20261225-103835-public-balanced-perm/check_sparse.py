"""Deterministic small checks for sparse.tex and parity.tex."""
from fractions import Fraction as F
from collections import Counter
import json
from itertools import product, permutations, combinations
from functools import lru_cache


def row(test, **fields):
    print(json.dumps(dict(test=test,**fields), sort_keys=True))


def check_occupancy():
    for w in (3,5,7):
        for k in range(1, min(w,3)+1):
            @lru_cache(None)
            def ways(l,i):
                if l==0:
                    return int(i==0)
                return (2*w-i)*ways(l-1,i)+(i*ways(l-1,i-1) if i else 0)
            for l in (1,2,3,4):
                locations=set(range(k))
                pref=Counter()
                valid=0
                for sched in product(range(2*w),repeat=l):
                    if locations.issubset(sched):
                        pref[sched[:2]]+=1
                        valid+=1
                assert valid==ways(l,k)
                for seq in product(range(2*w), repeat=min(l,2)):
                    assert pref[seq]==ways(l-len(seq),len(locations-set(seq)))
            row("rank_schedules", windows=w, need=k, length=4, valid=valid, total=(2*w)**4)


def check_pair_shift():
    def rotate(seq,offset):
        return seq[offset:]+seq[:offset]
    for w,k in [(5,1),(9,2),(11,2),(14,3),(18,3)]:
        for first in (0,1,w-4*k+3):
            locs=list(range(first,first+4*k,4))
            active=list(range(max(0,first-3),min(w,locs[-1]+4)))
            r=len(active)
            visits=[Counter() for _ in range(2*w)]
            outside=[i for i in range(w) if i not in active]
            for a,b,c in product(range(w),range(r),range(k)):
                subset=rotate(list(range(w)),a)[:r]
                queue=iter(rotate(locs,c)*2)
                order=iter(rotate(active,b))
                for i in range(w):
                    if i in subset:
                        j=next(order)
                        for t in (2*i,2*i+1):
                            site=next(queue) if j in locs else j
                            visits[t][site]+=1
                    else:
                        for t in (2*i,2*i+1):
                            for j in outside:
                                visits[t][j]+=F(1,len(outside))
            assert all(len(table)==w and set(table.values())=={r*k} for table in visits)
            row("sparse_pair_shift", windows=w, k=k, first=first, protected=r,
                pair_schedules=w*r*k)


def check_parity():
    for k in (2,3):
        q=2**k
        cases=0
        for half in combinations(range(q),q//2):
            def chi(y):
                return int(y not in half)
            cls=[tuple(half),tuple(y for y in range(q) if chi(y))]
            for j in range(k):
                gaps=[0,0]
                bybit=[Counter(),Counter()]
                for x in range(q):
                    for label,redraw,mode,rank in product((0,1),(0,1),(0,1),range(q)):
                        pre=(x&~(1<<j))|(redraw<<j) if label else x
                        b=pre.bit_count()%2
                        if mode:
                            z=rank
                            keep=chi(z)!=b
                        else:
                            z=cls[b][rank//2]
                            keep=rank%2
                        gaps[label]+=chi(z)==x.bit_count()%2
                        if keep: bybit[label][x,z]+=1
                assert F(gaps[0]-gaps[1],q*4*q)==F(1,4)
                assert bybit[0]==bybit[1] and set(bybit[0].values())=={2}
                cases+=1
        row("parity_score",width=k,cases=cases,stat_gap="1/4")
    for d in (1,2):
        N=2**d
        num=0
        for p in permutations(range(N)):
            out=set()
            for b,x,t in product((0,1),range(N),range(N)):
                bit=b^((x&t).bit_count()%2)
                out.add((p[x],t,bit))
            assert len(out)==2*N*N
            num+=1
        row("forward_permutation",d=d,permutations=num)


if __name__=="__main__":
    check_occupancy()
    check_pair_shift()
    check_parity()
