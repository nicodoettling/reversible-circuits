"""Exact path words, both orientations and the rank-two test."""
from itertools import product, permutations
from collections import Counter
import json


def row(test,**fields):
    print(json.dumps(dict(test=test,**fields),sort_keys=True))


def run(A,x,v):
    for b in v:x=A[b][x]
    return x


def supports(A,s):
    return [tuple(run(A,x,v) for v in product(range(2),repeat=s)) for x in range(2**s)]


def check(A,s,all_starts=True):
    n=2**s
    X=range(n)
    full=supports(A,s)
    if any(len(set(r))<n for r in full):return False
    K=[frozenset(run(A,x,v) for v in product(range(2),repeat=s-1)) for x in X]
    if len(set(K))!=2:return False
    assert set.union(*(set(r) for r in K))==set(X)
    assert all(len(r)==n//2 for r in K)
    inv=[tuple(p.index(x) for x in X) for p in A]
    for o in (X if all_starts else [0]):
        chi=[full[o].index(y)%2 for y in X]
        for y in X:
            x=run(inv,y,(0,)*s)
            assert all((chi[y]^chi[z])==i%2 for i,z in enumerate(full[x]))
            outs=full[o][::2]+full[x][::2]
            assert set(Counter(outs).values())==({1} if chi[y] else {2})
            z=y
            rev=[]
            for j in range(s,0,-1):
                b=chi[z]^chi[run(A,o,(0,)*j)]
                rev.append(b)
                z=inv[b][z]
            assert z==o and run(A,o,reversed(rev))==y
    return True


for s in (1,2):
    space=list(permutations(range(2**s)))
    good=sum(check(A,s) for A in product(space,repeat=2))
    row('all_pairs',s=s,total=len(space)**2,passing=good)
for s in (3,4,5):
    n=2**s
    def rotate(x):return (2*x)%n+x//(n//2)
    for shift in range(n):
        pi=[(3*x+shift)%n for x in range(n)]
        A=[tuple(pi[rotate(pi.index(y))^b^shift] for y in range(n)) for b in range(2)]
        assert check(A,s)
    row('nonfixed_origins',s=s,shifts=n,starts=n)


def parts(n,k):
    if n==0:yield ()
    for i in range(1,min(n,k)+1):
        for rest in parts(n-i,i):yield (i,)+rest


# Search one representative for each cycle type of A0, and all A1 in order.
def counterexample():
    X=range(8)
    for p in parts(8,8):
        a=[]
        for i in p:
            j=len(a)
            a.extend(list(range(j+1,i+j))+[j])
        if sum(a[i]==i for i in X)>2:continue
        for b in permutations(X):
            if any(x==y for x,y in zip(a,b)):continue
            one=[(1<<x)|(1<<y) for x,y in zip(a,b)]
            two=[one[x]|one[y] for x,y in zip(a,b)]
            if len(set(two))<=2:continue
            if all(two[x]|two[y]==255 for x,y in zip(a,b)):
                assert all(len(set(r))==8 for r in supports((a,b),3))
                assert two==[45,113,142,113,142,210,113,142]
                row('mixing_without_rank_two',first=a,second=b,rows=two)
                return
    raise AssertionError


counterexample()


def classify_eight():
    # Simultaneous conjugation normalizes the first move. For each
    # representative count all second moves, restoring the first conjugacy
    # class multiplicity. There are exactly 8! squared ordered pairs.
    from math import factorial
    X=range(8)
    counts=Counter()
    total=0
    for p in parts(8,8):
        a=[]
        for i in p:
            j=len(a)
            a.extend(list(range(j+1,i+j))+[j])
        stabilizer=1
        for i,u in Counter(p).items():
            stabilizer*=i**u*factorial(u)
        weight=factorial(8)//stabilizer
        total+=weight*factorial(8)
        for b in permutations(X):
            if any(x==y for x,y in zip(a,b)):continue
            one=[(1<<x)|(1<<y) for x,y in zip(a,b)]
            two=[one[x]|one[y] for x,y in zip(a,b)]
            if all(two[x]|two[y]==255 for x,y in zip(a,b)):
                counts[len(set(two))]+=weight
    assert total==factorial(8)**2
    assert counts[2] and counts[4]
    row('all_eight_vertex_pairs',total=total,mixing=sum(counts.values()),
        supports_at_time_two=dict(counts))


classify_eight()

