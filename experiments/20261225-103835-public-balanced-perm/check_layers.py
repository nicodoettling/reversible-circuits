"""Finite enumeration for hidden-coordinate layers and last-root counting."""
import json
from itertools import permutations, product
from collections import Counter


def row(test,**fields):
    print(json.dumps(dict(test=test,**fields),sort_keys=True))


def mul(x,y,m,p):
    z=0
    while y:
        if y%2:z^=x
        x<<=1
        if x>>m:x^=p
        y>>=1
    return z


def field(m,poly):
    A=range(2**m)
    matrix=[[mul(x,y,m,poly) for y in A] for x in A]
    assert all(matrix[x][y]==matrix[y][x] for x,y in product(A,repeat=2))
    assert all(len(set(matrix[x]))==len(A) for x in A if x!=0)
    def rows(x):
        r=0
        for _ in range(m):
            r=r*2+x%2
            x=matrix[x][2]
        return r
    assert len({rows(z) for z in A})==len(A)
    count=0
    for a,c,bit in product(A,A,range(2)):
        if not a:continue
        assert sum(matrix[a][x]==c for x in A if x%2==bit)<=1
        count+=1
    row('field_linear_forms',m=m,poly=poly,values=len(A),collisions=count)


def layer_counts(m):
    # All small namings, starting points, and pairs of uniform layers.
    # Each branch is a bijection on its first-coordinate half.
    A=range(2**m)
    H=range(len(A)//2)
    num=0
    for P in permutations(A):
        inv=[P.index(i) for i in A]
        def add(i,j):
            return P[inv[i]^inv[j]]
        for x in A:
            if m==2:
                counts=Counter()
                for z,first in product(A,A):
                    y=add(x,P[z])
                    last=add(y,first)
                    assert inv[add(first,last)]//len(H)^ (z//len(H)) == inv[x]//len(H)
                    counts[first,last]+=1
                assert len(counts)==len(A)**2 and set(counts.values())=={1}
            outputs=[P[v] for v in H]+[add(P[v],x) for v in H]
            assert len(set(outputs))==(len(H) if inv[x]<len(H) else len(A))
            assert set(Counter(outputs).values())==({2} if inv[x]<len(H) else {1})
        num+=1
    row('names_and_branches',m=m,namings=num,values=len(A))


def last_root():
    # A comparison of two formal expressions can include arbitrary later
    # roots with equal coefficients. Their actual bits must cancel.
    A=range(4)
    table=[[mul(x,y,2,7) for y in A] for x in A]
    cases=0
    for a,b,c,d,z,bit in product(A,A,A,A,A,range(2)):
        if not b:continue
        hits=[]
        for x in A:
            if x%2!=bit:continue
            outcomes=set()
            for u,v in product(A,A):
                left=table[a][z]^table[b][x]^table[c][u]^table[d][v]
                right=table[d][z]^table[c][u]^table[d][v]^1
                outcomes.add(left==right)
            assert len(outcomes)==1
            hits.append(outcomes.pop())
        assert sum(hits)<=1
        cases+=1
    row('last_nonzero_coefficient',cases=cases)


for m,p in [(2,7),(3,11),(4,19),(5,37),(6,67),(7,131)]:
    field(m,p)
for m in (2,3):
    layer_counts(m)
last_root()

