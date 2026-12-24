"""Exact small controls for local likelihood increase and the proof-system rules."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
import json
from functools import lru_cache


def emit(case, **vals):
    print(json.dumps(dict(case=case, **vals), default=str, sort_keys=True))


def shuffle(M, y, T):
    """Two named data gates among a rigid background, as in check_posterior."""
    w = M-3
    scale = 2*w*24

    @lru_cache(None)
    def row(x):
        possible = {j for p in x for j in range(p-3,p+1) if 0<=j<w}
        vals = Counter({x:scale-24*len(possible)})
        for j in possible:
            for z in permutations(range(j,j+4)):
                vals[tuple(a if a<j or a>=j+4 else z[a-j] for a in x)]+=1
        assert sum(vals.values())==scale and vals[x]>=scale//2
        return vals

    law = Counter({y:1})
    mixed = Counter(law)
    for s in range(1,T+1):
        arrival = Counter()
        for b,p in law.items():
            for x,num in row(b).items():
                assert row(x)[b]==num
                assert w*abs(row(x)[x]-row(b)[b]) <= 7*scale//2
                arrival[x]+=p*num
        assert sum(arrival.values())==scale**s
        mixed = Counter({x:num+scale*mixed[x] for x,num in arrival.items()})
        changes = []
        far = []
        boosts = []
        mix_boosts = []
        for x,mass in arrival.items():
            if x==y:
                continue
            diff = {p for pair in zip(x,y) if pair[0]!=pair[1] for p in pair}
            near = set()
            for b in row(x):
                if x==b:
                    continue
                touched = {p for pair in zip(x,b) if pair[0]!=pair[1] for p in pair}
                lo,hi = max(touched)-3,min(touched)
                if any(abs(j-k)<=3*s+4 for j in range(max(0,lo),min(w,hi+1)) for k in diff):
                    near.add(b)
            all_active = mass-law[x]*row(x)[x]
            near_mass = sum(row(x)[b]*law[b] for b in near)
            assert all_active*2*s>=mass
            bound = sum(F(40*s,w)**(r-1) for r in range(2,s+1))
            away = F(all_active-near_mass,mass)
            assert 0<=away<=bound
            assert near_mass*3*s>=mass
            assert sum(row(x)[b]*arrival[b] for b in near)*6*s >= mass*scale
            assert sum(row(x)[b]*mixed[b] for b in near)*6*s >= mixed[x]*scale
            changes.append(F(all_active,mass))
            far.append(away)
            boosts.append(max(F(arrival[b],mass) for b in near))
            mix_boosts.append(max(F(mixed[b],mixed[x]) for b in near))
        assert min(boosts)>2 and min(mix_boosts)>2
        emit("rigid shuffle", M=M, start=y, t=s, supported=len(changes),
             min_active=float(min(changes)), max_distant=float(max(far)),
             min_ratio=float(min(boosts)), min_mixture_ratio=float(min(mix_boosts)))
        law = arrival


def renamed():
    n = 7
    z = ((0,1,2),(4,5,3),(2,6,3),(4,5,6))

    def apply(w,p):
        return tuple((*sorted([p[i],p[j]]),p[k]) for i,j,k in w)

    def form(w):
        return tuple(sorted(tuple(2 if i==k else int(i in (a,b))
                              for a,b,k in w) for i in range(n)))

    def orbit(w):
        out = {apply(w,p) for p in permutations(range(n))}
        assert all(form(x)==form(w) for x in out)
        return out

    orb = orbit(z)
    assert len(orb)==1260
    assert form(z)!=form(z[::-1])
    emit("orbit", n=n, orbit=len(orb), stabilizer=4)


def calculus():
    checks = swaps = 0
    for m in range(6):
        for bits in product([0,1],repeat=m):
            for a,c in product([0,1],repeat=2):
                for k in range(1,m+3):
                    t = int(sum(bits)>=k)
                    r = int(sum(bits)>=k-1)
                    out = int(a+sum(bits)>=k)
                    assert out==(t or (a and r))
                    assert not ((c or not t) and (c or not a or not r)) or (c or not out)
                    assert not ((c or a or t) and (c or r)) or (c or out)
                    checks+=2
                    for y in range(2):
                        v = t or ((a or y) and r) or (a and y and sum(bits)>=k-2)
                        assert v==(a+y+sum(bits)>=k)
                        swaps+=1
                for i in range(2):
                    t,r = (int(sum(bits)%2==j) for j in (i,1-i))
                    out = int((a+sum(bits))%2==i)
                    assert not ((c or not a or not r) and (c or a or not t)) or (c or not out)
                    assert not ((c or not a or r) and (c or a or t)) or (c or out)
                    checks+=2
    emit("calculus", logical_checks=checks, adjacent_interchanges=swaps)


if __name__=="__main__":
    shuffle(510,(3,440),5)
    shuffle(510,(1,2),5)
    renamed()
    calculus()
