"""Both directions of the full code and the version that skips isolates."""
from itertools import combinations
from random import Random
from collections import Counter
from math import comb
from all_length import Tables
from ranking import encode
from compact import Compact,select,subset_index
from check_sampler import literal,emit,SEEDS,evaluate,profile


def small(n,m):
    ref=literal(n,m,False)
    for cls in (Tables,Compact):
        S=cls(n,m)
        assert S.total==len(ref)
        if cls is Compact:
            for j,z,r in S.rows:
                assert sum(len({x for t in w for x in t})==j for w in ref)==z*comb(n,j)
        check_all=S.space<=65536
        seen=set()
        rng=Random(71)
        for w in ref:
            marks=range(S.reserve) if check_all else {0,S.reserve-1,rng.randrange(S.reserve)}
            for a in marks:
                r=S.encode(w,a) if cls is Compact else encode(S,w,a)
                assert 0<=r<S.space and r not in seen
                seen.add(r)
                assert S.decode(r,False,True)==(w,a)
        if check_all:
            assert len(seen)==S.space
        assert S.decode(S.space) is None
        emit('word_to_rank',n=n,m=m,method=cls.__name__,words=S.total,distinct=len(seen),
             all_aux=check_all,bits=S.bits,reserve=S.reserve)


def large(bits,m,seed):
    n=2**bits
    S=Compact(n,m)
    rng=Random(seed)
    ranks=[0,S.space-1]+[rng.randrange(S.space) for _ in range(10)]
    profiles=set()
    for r in ranks:
        w,a=S.decode(r,True,True)
        assert S.encode(w,a)==r
        labels=sorted({x for t in w for x in t})
        j=len(labels)
        assert 2<=j<=m and 0<=labels[0]<=labels[-1]<n
        compact=tuple((labels.index(x),labels.index(y)) for x,y in w)
        assert evaluate(j,compact)==tuple(range(j))
        profiles.add(tuple(sorted((len(g),v) for g,v in profile(j,compact))))
    emit('rank_to_word',log2N=bits,m=m,seed=seed,trials=len(ranks),
         support_shapes=len(profiles),bits=S.bits,total_bits=S.total.bit_length())


if __name__=='__main__':
    count=0
    for n in range(16):
        for k in range(n+1):
            for r,g in enumerate(combinations(range(n),k)):
                assert select(n,k,r)==g and subset_index(n,g)==r
                count+=1
    emit('subsets',checked=count)
    for n in (2,3,4):
        for m in (0,2,4,6):
            small(n,m)
    for bits,m in [(3,20),(5,30),(64,20),(256,12),(1024,6)]:
        for seed in SEEDS:
            large(bits,m,seed)
