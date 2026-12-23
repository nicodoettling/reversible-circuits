"""Exact small arithmetic controls for the gate-guessing game."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from itertools import product
from check_forecast import prod
from check_longforecast import trace
import json


def test(weights, offset):
    s = sorted(weights)
    d = 3
    r = len(s)
    total = sum(weights.values())
    p = {i:Q(weights[i],total) for i in s}
    assert sum(p.values())==1
    # Conditional observation laws with three possible replies
    law = {i:[Q(1+((v-i-offset)%3),6) for v in range(3)] for i in s}
    mixture = [sum(p[i]*law[i][v] for i in s) for v in range(3)]
    def f(v):
        return Q((v+offset)%3,2)
    for i in s:
        gap = sum(p[i]*(law[i][v]-mixture[v])*f(v) for v in range(3))
        signed = sum(p[j]*law[j][v]*p[b]*f(v)*(int(i==j)-int(i==b))
                     for j in s for b in s for v in range(3))
        assert gap == signed
        prob = Q(1,r)*(1-p[i]*Q(r,d))
        for j in s:
            for v in range(3):
                prob += p[i]*Q(r,d)*Q(1,r)*law[j][v]*(
                    int(i==j)*f(v)+p[j]*(1-f(v)))
        assert prob-Q(1,r)==gap/d
    q=lambda i,v: int(i==s[(v+offset)%r])
    win=sum(Q(1,r)*law[i][v]*q(i,v) for i in s for v in range(3))
    forecast = sum(p[i]*(law[i][v]-mixture[v])*q(i,v)/(r*p[i])
                   for i in s for v in range(3))
    assert win-Q(1,r)==forecast
    for i in s:
        cap=9
        expected=sum((1-p[i])**k for k in range(cap))
        assert (1-expected*p[i])==(1-p[i])**cap


for size in range(2,8):
    for kind,rec in [("product",prod),("trace",trace)]:
        if kind=="product" and size>4:
            continue
        groups = defaultdict(Counter)
        for w in product(range(3),repeat=size):
            for end in (0,-1):
                groups[rec(w),end][w[end]]+=1
        stats=Counter()
        for idx,c in enumerate(groups.values()):
            smallest=Q(min(c.values()),sum(c.values()))
            if kind=="trace":
                assert smallest>=Q(1,size)
            test(c,idx)
            stats[len(c)]+=1
        print(json.dumps(dict(size=size,mode=kind,classes=dict(stats)),sort_keys=True))
