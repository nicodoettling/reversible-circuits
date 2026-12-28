"""Exact finite tests for the independent-block and permutation arguments."""
import itertools as it
import math
from collections import Counter
from fractions import Fraction as F
from check_endpoint import report


def fresh():
    # A finite proxy for independent hidden labels and block contents.
    # Each entry is (label, independent bit) coded by 0,...,3.
    m=7
    prefixes=Counter()
    next_state=Counter()
    events=Counter()
    for db in it.product(range(4),repeat=m):
        known={}
        answers=[]
        for j in range(3):
            i=next(i for i in range(m) if i not in known)
            hist=tuple(sorted(known.items()))
            prefixes[hist]+=1
            next_state[hist,db[i]]+=1
            # The next auxiliary probe depends on the selected block's answer.
            probe=(i+1+(db[i]&1)+sum(known.values()))%m
            ans=(db[i]+db[probe])&1
            answers.append(ans==db[i]//2)
            events[tuple(answers)]+=1
            known[i]=db[i]
            known[probe]=db[probe]
    for h,size in prefixes.items():
        assert all(next_state[h,k]*4==size for k in range(4))
    for j in range(1,4):
        assert events[(True,)*j]==4**m//2**j
    report("adaptive full-block exposures", blocks=m, states=4**m,
           conditional_laws=len(prefixes), rounds=3, all_correct=events[(True,)*3])


def two_to_one(m):
    for image in it.combinations(range(m),m//2):
        for row in sorted(set(it.permutations(2*image))):
            yield row


def oracle():
    m=6
    def answers(a,count):
        h=()
        for i in range(count):
            ind=(sum((1+k)*u for k,u in enumerate(h))+2*i)%m
            h+=(a[ind],)
        return h
    for q in (1,2,3,4):
        hi=Counter(answers(a,q) for a in it.permutations(range(m)))
        lo=Counter(answers(a,q) for a in two_to_one(m))
        tv=sum(abs(F(hi[x],sum(hi.values()))-F(lo[x],sum(lo.values())))
               for x in set(hi)|set(lo))/2
        assert tv<=F(math.comb(q,2),m-q)
        report("adaptive permutation versus exact doubles", N=m, queries=q,
               permutations=sum(hi.values()), low_maps=sum(lo.values()),
               variation=str(tv))


if __name__=="__main__":
    fresh()
    oracle()
