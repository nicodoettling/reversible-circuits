"""Exact small checks for the protected prefix and the interval label."""
from functools import lru_cache
from fractions import Fraction as F
from collections import Counter
import itertools as it
import json
import math


def emit(case, **vals):
    print(json.dumps(dict(case=case, **vals), sort_keys=True))


def orders(m):
    # Positive labels numbered 0..m-1 are data, then collectors.
    def visit(w,remaining):
        if not remaining:
            yield w
        for g in sorted(remaining):
            if g>=m and (g-m in remaining or g-1 in remaining and g>m):
                continue
            yield from visit(w+(g,), remaining-{g})
    return list(visit((),set(range(2*m))))


def shield(m):
    words=orders(m)
    states=set(words)
    assert len(words)==math.prod(range(1,2*m+1,2))
    t=2*m
    N=0
    @lru_cache(None)
    def variants(group):
        ans=[]
        for z in it.permutations(group):
            for i,g in enumerate(z):
                if g>=m and (g-m in z[i+1:] and g<t or
                             g>m and g-1 in z[i+1:]):
                    break
            else:
                ans.append(z)
        return ans
    mn=F(1)
    for w in words:
        x=w+(t,t+1,t+2)
        q=Counter()
        for i in range(t):
            rows=variants(tuple(sorted(x[i:i+4])))
            for v in rows:
                y=x[:i]+v+x[i+4:]
                assert y[t:]==x[t:] and y[:t] in states
                q[y[:t]] += F(1,2*t*len(rows))
                N+=1
        assert sum(q.values())==F(1,2)
        for i in range(t-1):
            y=w[:i]+(w[i+1],w[i])+w[i+2:]
            if y in states:
                mn=min(mn,q[y])
    assert mn>=F(1,48*t)
    emit("collector updates",m=m,words=len(words),outcomes=N,adjacent_min=str(mn))


def boundary():
    # A proposal on an interval contracts the unmarked initial segment by
    # at most three. Count schedules exactly for a small example.
    t,b,M,S=4,10,19,6
    w=M-3
    dist=Counter({t+b:1})
    for _ in range(S):
        nxt=Counter()
        for j,c in dist.items():
            for i in range(w):
                h=i if i<j<i+4 else j
                nxt[h]+=c
        dist=nxt
    total=sum(dist.values())
    assert total==w**S
    bad=sum(c for j,c in dist.items() if j<t+3)
    threshold=math.ceil((b-2)/3)
    assert F(bad,total)<=math.comb(S,threshold)*F(3,w)**threshold
    emit("boundary",schedules=total, bad=bad,min_extensions=threshold)


def compare():
    # Enumerate binary observation channels and both labels. Marginal prior
    # depends on the number of copies of each outcome, possibly zero.
    tests=0
    for a,b in it.product(range(1,8),repeat=2):
        for r,s in it.product(range(5),repeat=2):
            for d0,d1 in it.product((0,1),repeat=2):
                score=refscore=cov=0
                prior=F(a,a+b)
                for x in range(2):
                    for y in range(2):
                        v=(r,s)[x]
                        p=F((b,a)[x],a+b)*F(v if y else 4-v,4)
                        D=(d0,d1)[y]
                        score+=p*(x==D)
                        refscore+=p*(prior if D else 1-prior)
                        cov+=p*D*(x-prior)
                assert score-refscore==2*cov
                tests+=1
    emit("forecast",tests=tests)


if __name__=="__main__":
    for m in range(2,6):
        shield(m)
    boundary()
    compare()
