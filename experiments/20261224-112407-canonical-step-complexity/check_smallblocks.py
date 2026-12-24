"""Exact first-exit identities for a short four-letter shuffle in wire blocks."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
import json
from math import factorial


def verify(M,B,root,H):
    # Two data symbols with one common control. The rigid background is
    # a chain disjoint from them. check_posterior verifies the window classes.
    w = M-3
    scale = 2*w*24

    def rec(x):
        a,b = (p//B for p in x)
        return a,b,bool(a==b and x[0]<x[1])

    @lru_cache(None)
    def fiber(a):
        return [x for x in product(*(range(k*B,min((k+1)*B,M)) for k in a[:2]))
                if x[0]!=x[1] and rec(x)==a]

    @lru_cache(None)
    def row(x):
        js = {i-j for i in x for j in range(4) if 0<=i-j<w}
        ans = Counter({x:scale-len(js)*24})
        for i in js:
            for choice in permutations(range(i,i+4)):
                t = tuple(choice[j-i] if i<=j<i+4 else j for j in x)
                ans[t]+=1
        assert sum(ans.values())==scale
        return ans

    def step(p):
        q = Counter()
        for x,m in p.items():
            for y,v in row(x).items():
                q[y]+=m*v
        return q

    def projection(p):
        return Counter({a:F(sum(p[y] for y in fiber(a)),len(fiber(a)))
                        for a in set(map(rec,p))})

    c = rec(root)
    fine = Counter({x:1 for x in fiber(c)})
    for s in range(1,H+1):
        next_fine = step(fine)
        coarse = projection(next_fine)
        target = projection(fine)
        ratios = []
        diff = 0
        near_checks = 0
        for a,z in coarse.items():
            if a==c or not z:
                continue
            # The differing blocks are among the union. Compute exact ones.
            def events(u,j):
                return (u[0]==j,u[1]==j,u[2] if u[0]==u[1]==j else False)
            disagreement = [j for j in set((*c[:2],*a[:2])) if events(a,j)!=events(c,j)]
            assert disagreement and len(disagreement)<=4*s
            sub = Counter()
            first = old = 0
            back = {}
            for x in fiber(a):
                for b,f in row(x).items():
                    r = rec(b)
                    old += f*target[r]
                    if r==a:
                        continue
                    changes = [j for j in set((*r[:2],*a[:2])) if events(a,j)!=events(r,j)]
                    # The exact start does not matter here. Use starts within
                    # the large comparison interval only when all are inside.
                    lo = max([max(t,u)-3 for t,u in zip(x,b) if t!=u]+[0])
                    hi = min([min(t,u) for t,u in zip(x,b) if t!=u]+[w-1])
                    assert lo<=hi and changes
                    if not all(any(abs(k-j)<=4*s+4
                                   for k in range(i//B,(i+3)//B+1)
                                   for j in disagreement) for i in range(lo,hi+1)):
                        continue
                    first += f*fine[b]
                    sub[r]+=f
                    back.setdefault(r,Counter())[b]+=f
            diff += old!=len(fiber(a))*z
            assert first*2*s >= z*len(fiber(a))
            assert 4*s*factorial(B)**4*sum(m*coarse[r] for r,m in sub.items()) >= z*scale*len(fiber(a))
            ratios.append(F(first,z*len(fiber(a))))
            for r,d in back.items():
                assert max(d.values())*len(fiber(r))<=sum(d.values())*factorial(B)**4
                near_checks += 1
        fine = next_fine
        print(json.dumps(dict(M=M,B=B,t=s,initial=root,checked=len(ratios),
                 markov_disagreement=diff,mean_bound_checks=near_checks,
                 first_ratio_min=float(min(ratios))),sort_keys=True))


for b in (2,3,4):
    verify(252,b,(3,205),4)
    verify(252,b,(1,2),4)
