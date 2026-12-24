"""Exact projection identities on a non-Markov quotient."""
from collections import Counter
from fractions import Fraction as F
import json
from itertools import product


def emit(case, **vals):
    print(json.dumps(dict(case=case, **vals), sort_keys=True))


partitions = [
    [(0,1),(2,3),(4,5)],
    [(0,2,4),(1,),(3,5)],
    [(0,3),(1,4,5),(2,)],
]
rec = (0,0,1,1,2,3)
n = len(rec)
idx = range(n)
m = len(partitions)
H = Counter(rec)
K = [Counter() for x in idx]
policy = {}
for x in idx:
    triples = Counter()
    triples[x,x] = F(1,2)
    for P in partitions:
        active = next(c for c in P if x in c)
        for y,z in product(active,repeat=2):
            triples[y,z]+=F(1,2*m*len(active)**2)
    policy[x]=triples
    for (y,z),v in triples.items():
        K[x][y]+=v
    assert sum(K[x].values())==1

p = Counter()
for x in idx:
    for (y,z),v in policy[x].items():
        p[rec[x],rec[y],rec[z]] += v/H[rec[x]]

Power=[[[F(x==y) for y in idx] for x in idx]]
lam = []
for t in range(10):
    k = Power[-1]
    L = Counter()
    for x,y in product(idx,repeat=2):
        L[rec[x],rec[y]] += k[x][y]/n
    lam.append(L)
    Power.append([[sum(K[x][z]*k[z][y] for z in idx) for y in idx] for x in idx])

different=0
for a,c in product(H,repeat=2):
    Q2 = sum(lam[1][a,b]*n/H[b]*lam[1][b,c] for b in H)
    different += Q2!=lam[2][a,c]
assert different
emit("non-Markov projection",pairs_different=different,total=len(H)**2)


def real(l,spare):
    R=Counter()
    for x in idx:
        for (y,z),v in policy[x].items():
            for e in idx:
                R[rec[x],rec[y], rec[z] if spare else None,rec[e]]+=v*Power[l-1][y][e]/n
    if spare:
        rows=list(R.items())
        assert all(R[d,b,a,c]==v for (a,b,d,c),v in rows)
    return R


def simulate(T,spare):
    P=Counter()
    for (a,b,d),v in p.items():
        P[a,b,d if spare else None]+=v
    cur = lam[T]
    updates=bad=0
    clamps=0
    for l in range(T,0,-1):
        R=real(l,spare)
        assert cur==lam[l]
        new=Counter()
        for (a,b,d,c),v in R.items():
            if not v:
                continue
            assert cur[a,c]>0 and P[a,b,d]>0
            x=v/cur[a,c]
            raw=P[a,b,d]
            theta=v/(v+raw*cur[a,c])
            assert theta/(1-theta)*raw == x
            new[b,c]+=cur[a,c]*x
            updates+=1
        for a in H:
            for cutoff in [F(1,2),1,2,4,8,16]:
                mass=sum(v for (i,b,d,c),v in R.items()
                            if i==a and v>cutoff*P[i,b,d]*cur[i,c])
                bound=sum(H[a]*v/n for (i,b,d),v in P.items()
                          if i==a and v*cutoff<1)
                assert mass<=bound
                clamps+=1
        assert new==lam[l-1]
        bad+=sum(v for (a,c),v in new.items() if a!=c) if l==1 else 0
        cur=new
    assert not bad
    emit("projected histories",T=T,spare=spare,updates=updates,tail_inequalities=clamps,
         joining_probability=str(sum(cur[a,a] for a in H)))


for spare in (False,True):
    for T in (1,2,5,9):
        simulate(T,spare)
