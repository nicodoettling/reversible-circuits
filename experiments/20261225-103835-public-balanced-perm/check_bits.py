"""Direct enumeration of bit-index margins and exact boundary laws."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from collections import Counter
import json


def dot(a,b):
    return (a&b).bit_count()%2


def lin(rows,x):
    return sum(dot(r,x)<<j for j,r in enumerate(rows))


def deleted(x,i):
    return ((x>>(i+1))<<i) | (x%(1<<i))


def update(x,i,key):
    return x^(((key>>deleted(x,i))&1)<<i)


def apply(x,keys,rev):
    order = range(len(keys))
    for j in (reversed(order) if rev else order):
        x=update(x,j,keys[j])
    return x


def collisions(m):
    n=2**m
    X=range(n)
    tables=[p for rows in product(X,repeat=m)
            if len(set(p:=tuple(lin(rows,x) for x in X)))==n]
    if m==1:
        assert len(tables)==1
    for i in range(m):
        vals=set()
        for x,y in combinations(X,2):
            # The affine offset of the initial matrix cancels in the suffix.
            count=sum((p[x]>>(i+1))==(p[y]>>(i+1)) for p in tables)
            same=sum(dot(row,x)==dot(row,y) for row in X)
            val=F(count,len(tables))*F(same,n)**i
            assert val==F(2**(i+1)-1,(n-1)*2**i)
            vals.add(val)
        assert len(vals)==1
        print(json.dumps(dict(test="exact_pair_rate",m=m,i=i+1,
                              matrices=len(tables),p=str(vals.pop())),sort_keys=True))
    cases=0
    for keys in product(range(2**(n//2)),repeat=m):
        values=[apply(x,keys,False) for x in X]
        assert len(set(values))==n
        assert [apply(x,keys,True) for x in values]==list(X)
        cases+=1
    print(json.dumps(dict(test="permutation",m=m,tables=cases),sort_keys=True))


def boundaries(n):
    X=range(n)
    perms=list(permutations(X))
    F0=tuple(2*x+1 for x in X)
    # J is absorbed by enumerating all ordered lists of fiber labels.
    count=0
    for A in product(X,repeat=n):
        for order in perms:
            G=tuple(F0[i] for i in order)
            for z in set(A):
                def with_value(f):
                    return Counter(tuple((f[u] if a==z else (F0 if a<z else G)[a])
                                         for a in A) for u in X)
                assert with_value(F0)==with_value(G)
                count+=1
    print(json.dumps(dict(test="boundary",n=n,cases=count),sort_keys=True))


for m in (1,2,3):
    collisions(m)
for n in (2,3,4):
    boundaries(n)

