"""Enumerate proposal descriptions and compare with the exact native class."""
from sample_identity import (IdentitySampler, is_identity, feasible, Digits, count_repeated)
from collections import Counter
from itertools import product,combinations
from random import Random
from math import comb,factorial
from check_prefix import emit


def alphabet(n):
    return [(x,y,t) for x,y in combinations(range(n),2)
                     for t in range(n) if t!=x and t!=y]


def native(word):
    for initial in range(1<<n_global):
        state=initial
        for a,b,t in reversed(word):
            if (state>>a)&(state>>b)&1:
                state^=1<<t
        if initial!=state:
            return False
    return True


def check(n,m):
    global n_global
    n_global=n
    actual=set()
    gates=alphabet(n)
    for w in product(gates,repeat=m):
        y=native(w)
        if y:
            actual.add(w)
        if len(gates)**m<=50000:
            assert y==is_identity(w)
    assert bool(actual)==feasible(n,m)
    total=0
    proposed=Counter()
    if actual:
        s=IdentitySampler(n,m)
        total=s.total
        for i in range(total):
            w=s.decode(i)
            if w is not None:
                proposed[w]+=1
    assert proposed==Counter(actual)
    emit("complete positive Toffoli identity fiber",n=n,m=m,
         words=len(gates)**m,proposals=total,accepted=len(actual),
         maximum_multiplicity=max(proposed.values(),default=0))


def repeated():
    checks=words=0
    for b in range(5):
        for a in range(7):
            expected=Counter(w for w in product(range(b),repeat=a)
                             if 1 not in Counter(w).values())
            result=Counter()
            for rank in range(count_repeated(b,a)):
                z=Digits(rank)
                result[tuple(z.repeated(b,a))]+=1
                assert z.index==0
            assert result==expected
            checks+=1
            words+=sum(result.values())
    emit("strings without singleton labels",settings=checks,strings=words)


def larger():
    global n_global
    trials=0
    seeds=[274,1827,2326]
    for seed in seeds:
        rng=Random(seed)
        for n in (4,5,7,9):
            n_global=n
            gs=alphabet(n)
            for _ in range(60):
                a=tuple(rng.choices(gs,k=rng.randrange(1,11)))
                identity=a+a[::-1]
                for w in (a,identity,identity+(rng.choice(gs),)):
                    assert is_identity(w)==native(w)
                    trials+=1
    emit("symbolic verification vs full truth table",cases=trials,seeds=seeds)
    for n,m in [(4096,2),(65536,8),(262144,16)]:
        s=IdentitySampler(n,m)
        p=m//2
        L=factorial(m)//(2**p*factorial(p))*(comb(n,2)*n)**p
        total=sum(4**j*w for h,j,t,w in s.entries)
        assert total<=4*L
        words=[s.sample(Random(seed)) for seed in seeds]
        assert all(len(w)==m and is_identity(w) for w in words)
        emit("inside the stated sparse range",n=n,m=m,seeds=seeds,
             samples=len(words),proposal_bits=s.total.bit_length(),
             weighted_to_reference_times_1000=1000*total//L)


if __name__=="__main__":
    repeated()
    for n,m in [(2,0),(2,2),(3,1),(3,2),(3,3),(3,4),(3,5),(4,2),(4,3),
                (4,4),(4,5),(5,4)]:
        check(n,m)
    larger()
