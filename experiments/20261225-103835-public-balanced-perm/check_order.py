"""Direct checks of the paired factors and the covariance obstruction."""
from collections import deque
from itertools import permutations, combinations, product
import json
from fractions import Fraction


def mul(P,Q):
    return tuple(P[x] for x in Q)


def inv(P):
    return tuple(P.index(i) for i in range(len(P)))


def sign(P):
    return sum(P[x]>P[y] for x,y in combinations(range(len(P)),2))%2


def check_inv(P):
    R=list(range(len(P)))
    steps=0
    for b,a in enumerate(P):
        if b>a:
            for j in (*range(a,b),*range(b-2,a-1,-1)):
                R[j],R[j+1]=R[j+1],R[j]
                assert sorted(R)==list(range(len(P)))
                steps+=1
        assert R==[P[x] if max(x,P[x])<=b else x for x in range(len(P))]
    assert tuple(R)==P
    return steps


def paired(n):
    D=tuple(range(2*n))
    flip=tuple((x+n)%(2*n) for x in D)
    s=check_inv(flip)
    maximum=0
    for P in permutations(range(n)):
        A=tuple(n+x for x in P)+inv(P)
        assert mul(A,A)==D
        steps=s+check_inv(A)
        paired=mul(flip,A)
        assert paired==P+tuple(n+x for x in inv(P))
        ref = tuple(range(n))+(-1,)*n
        assert mul(ref,paired)==P+(-1,)*n
        maximum=max(maximum,steps)
    print(json.dumps(dict(test="paired",n=n,maximum=maximum),sort_keys=True))


def subgroup(n):
    I=tuple(range(n))
    table=list(permutations(I))
    gens=[(a,inv(a)) for a in table if sum(x!=y for x,y in enumerate(a)) in (2,3)]
    known={(I,I)}
    work=deque(known)
    while work:
        a,b=work.pop()
        for g,h in gens:
            p=(mul(g,a),mul(h,b))
            if p not in known:
                known.add(p)
                work.append(p)
    assert known=={(a,b) for a in table for b in table if sign(a)==sign(b)}
    print(json.dumps(dict(test="covariance_group",n=n,order=len(known)),sort_keys=True))


def selectors(n):
    # Every deterministic selector with one query per evaluation.
    D=range(2*n)
    choices=list(combinations(D,n))
    greatest=0
    for actions in product(product(D,repeat=3),repeat=n):
        wins=0
        for A in choices:
            vals={yes if q in A else no for q,no,yes in actions}
            wins+=vals==set(A)
        greatest=max(greatest,wins)
    assert Fraction(greatest,len(choices))<=Fraction(2,n+1)
    print(json.dumps(dict(test="one_query_selector",n=n,success=greatest,total=len(choices)),sort_keys=True))


for n in range(1,7):
    paired(n)
for n in range(2,6):
    subgroup(n)
for n in (1,2):
    selectors(n)

