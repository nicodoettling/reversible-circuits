"""Small exact deck and gate checks for matching.tex."""
import json
from itertools import permutations, product, combinations
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache


def row(test, **fields):
    print(json.dumps(dict(test=test, **fields), sort_keys=True))


def apply(seq, i, p):
    return seq[:i]+tuple(seq[i+z] for z in p)+seq[i+4:]


orders = list(permutations(range(4)))


@lru_cache(None)
def law(M, moves):
    if not moves:
        return Counter({tuple(range(M)): 1})
    prior = law(M, moves[:-1])
    out = Counter()
    for seq, mult in prior.items():
        for p in orders:
            out[apply(seq, moves[-1], p)] += mult
    return out


def component(i,sched):
    slots=set(range(i,i+4))
    old=-1
    while len(slots)!=old:
        old=len(slots)
        for j in sched:
            span=set(range(j,j+4))
            if span&slots: slots|=span
    return slots,tuple(j for j in sched if j in slots)


def overlap(a,b):
    # The label-zero initial rank is still supplied on the input.
    assert 24*sum(a.values())==sum(b.values())
    return F(sum(min(24*cnt,b[key]) for key,cnt in a.items()),sum(b.values()))


def check_decks():
    for M,k in [(4,3),(5,3),(6,2),(8,2),(9,2)]:
        w=M-3
        avg=F(0)
        pairs=0
        for seq in product(range(-1,w),repeat=k):
            moves=tuple(z for z in seq if z>=0)
            weight=F(w**(k-len(moves)),(2*w)**k*w)
            for i in range(w):
                slots,inside=component(i,moves)
                off=min(slots)
                small=tuple(j-off for j in inside)
                a=law(M,moves)
                b=law(M,(i,)+moves)
                p=overlap(a,b)
                p1=overlap(law(len(slots),small),law(len(slots),(i-off,)+small))
                assert p==p1
                avg+=p*weight
                pairs+=1
                if k<=2:
                    for final in set(a)|set(b):
                        assert sum(abs(j-z) for j,z in enumerate(final))<=8*(k+1)
        assert avg<=1
        row("common_deck_orders", M=M,k=k, cases=pairs,matched=str(avg))
        law.cache_clear()


def check_schedules():
    for M,k,limit,cap in [(5,4,4,2),(8,4,6,3),(12,3,7,2)]:
        w=M-3
        for i in range(w):
            ordinary=list(product(range(-1,w),repeat=k))
            count=Counter()
            for s in ordinary:
                moves=tuple(z for z in s if z>=0)
                V,L=component(i,moves)
                if len(V)>limit or len(L)>cap:
                    continue
                count[min(V),max(V),L]+=w**s.count(-1)
            from math import comb
            for (lo,hi,L),f in count.items():
                alphabet=w+sum(j+3<lo or j>hi for j in range(w))
                assert comb(k,len(L))*alphabet**(k-len(L))==f
            assert sum(count.values())<=(2*w)**k
        row("count_specifications",M=M,k=k, interval_limit=limit, nonhold_limit=cap,
            schedules_with_mark=w*(w+1)**k)


def check_four():
    fs = [(3*i,3*i+1,3*i+2) for i in range(4)]
    def operate(x,word):
        for a,b,c in reversed(word):
            if (x>>a)&(x>>b)&1:
                x ^= 1<<c
        return x
    truth=tuple(operate(x,fs) for x in range(1<<12))
    for p in permutations(fs):
        assert tuple(operate(x,p) for x in range(1<<12))==truth
    moved={c for c in range(12) if any((v^x)&(1<<c) for x,v in enumerate(truth))}
    assert moved=={2,5,8,11}
    seen=set(moved)
    for c in moved:
        deps={i for i in range(12) if i!=c and
              any((v^truth[x^(1<<i)])&(1<<c) for x,v in enumerate(truth))}
        assert deps=={c-1,c-2}
        seen|=deps
    assert len(seen)==12
    for initial in permutations(fs):
        all_outputs=[apply(initial,0,p) for p in orders]
        ranks=[sorted(all_outputs).index(x) for x in all_outputs]
        assert sorted(ranks)==list(range(24))
        for p,j in enumerate(ranks):
            assert apply(initial,0,orders[p])==sorted(all_outputs)[j]
    row("disjoint_positive_Toffolis",wires=12,states=len(truth),orders=len(orders),rank_changes=576)
    for n in (12,14,16,24):
        samples=list(combinations(range(n),4))
        v=F(0)
        for subset in samples:
            p=F(sum(a<n//2 for a in subset),4)
            v+=p*(1-p)
        assert v/len(samples)==F(3*n,16*(n-1))
        row("conditional_variance",n=n,subsets=len(samples),variance=str(v/len(samples)))


if __name__=="__main__":
    check_four()
    check_schedules()
    check_decks()
