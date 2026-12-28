"""Deterministic finite checks of recognition.tex on exact finite alphabets."""
import json
from itertools import permutations, product
from collections import Counter
from fractions import Fraction as F


def row(test, **fields):
    print(json.dumps(dict(test=test, **fields), sort_keys=True))


def check_counts():
    # Eligible toy trajectories are exact 24-order deck trajectories for
    # one product of 4 disjoint Toffolis. All w-bit final rank remainders.
    orders=list(permutations(range(4)))
    for width in (3,5,7):
        ranks=range(1<<width)
        for init in orders:
            changed=(init[1],init[0],init[2],init[3])
            assert (changed[0]<changed[1]) != (init[0]<init[1])
        for d in ranks:
            assert ((d^1)%24)==((d%24)^1)
        num=0
        for g in product(range(2),repeat=4):
            cnt=Counter()
            for X,d,p,a in product(orders,ranks,range(4),range(2)):
                i=int(X[0]<X[1])
                j=(d%24)&1
                e1=int(a != g[p]^i^j)
                cnt[X,d%24]+=(-1)**a*(1+(-1)**e1)
            N=Counter(d%24 for d in ranks)
            Dg=sum((-1)**b for b in g)
            assert all(t==2*N[y]*Dg*(-1)**(int(x[0]<x[1])+(y&1))
                       for (x,y),t in cnt.items())
            assert all(sum(cnt[x,r] for x in orders)==0 for r in N)
            assert all(sum(cnt[x,r] for r in N)==0 for x in orders)
            assert F(sum(abs(v) for v in cnt.values()), len(orders)*len(ranks)*4*4) == F(abs(Dg),8)
            num+=1
        row("exact_counts", width=width, initial_orders=len(orders), circuits=num)


def check_samplers():
    for outputs, inputs in [(2,4),(3,3),(4,2)]:
        ng=0
        tables=list(product(range(outputs),repeat=inputs))
        for A,B in product(tables,repeat=2):
            signed=Counter()
            for d,x,i,j in product(range(2),range(inputs),range(2),range(2)):
                y=(A,B)[d][x]
                signed[i,j,y]+=(-1)**(d+i+j)
            norm=F(sum(abs(x) for x in signed.values()),8*inputs)
            target=F(sum(abs(A.count(y)-B.count(y)) for y in range(outputs)),2*inputs)
            assert norm==target
            for y in range(outputs):
                for b in range(2):
                    assert sum(signed[b,i,y] for i in range(2))==0
                    assert sum(signed[i,b,y] for i in range(2))==0
            ng+=1
        row("normalized", alphabet=outputs, domain=inputs, sampler_pairs=ng)


def check_membership():
    for n in (2,4,6):
        cases=0
        for table in product(range(n),repeat=n):
            m=Counter(table)
            direct=all(w==2 for w in m.values()) and all((i^1) in m for i in m)
            s=sum((a*(a-2))**2 for a in m.values())+sum((m[i]-m[i+1])**2 for i in range(0,n,2))
            assert (s==0)==direct
            cases+=1
        row("squared_counts", alphabet=n,cases=cases)


if __name__=="__main__":
    check_counts()
    check_samplers()
    check_membership()
