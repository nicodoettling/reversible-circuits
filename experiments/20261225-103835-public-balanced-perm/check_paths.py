"""Exact finite checks for paths.tex and constrained.tex."""
from collections import Counter
import json
from itertools import product, permutations
from math import gcd


def row(test,**fields):
    print(json.dumps(dict(test=test,**fields),sort_keys=True))


def rot(x,k):
    return ((x<<1)%(1<<k))+(x>>(k-1))


def check_paths():
    for k in (2,3):
        q=1<<k
        A=range(q)
        n=0
        for pi in permutations(A):
            F=[None]*q
            L=[None]*q
            for x in A:
                F[pi[x]]=pi[x^(q//2)]
                L[pi[x]]=pi[rot(x,k)]
            for x in A:
                y=pi[x]
                half=set()
                for v in A:
                    w=y
                    for i in range(k):
                        if (v>>(k-1-i))&1:
                            w=F[w]
                        w=L[w]
                    assert w==pi[x^v]
                    if v<q//2:half.add(w)
                assert half==set(pi[q//2:]) if x>=q//2 else half==set(pi[:q//2])
            n+=1
        row("two_moves",width=k,permutations=n)


def check_translations():
    for k in (2,3,4):
        q=1<<k
        vals=range(q)
        tested=0
        for m in range(1<<q):
            signs=[((m>>x)&1)^(x>>(k-1)) for x in vals]
            assert all(sum(signs[x^v] for v in vals)==sum(signs) for x in vals)
            tested+=1
        row("uniform_translation",width=k,predictors=tested)


def check_collisions():
    for k in range(2,13):
        values=list(range(1<<k))
        fixed=list(values)
        for t in range(1,k):
            fixed=[rot(x,k) for x in fixed]
            counts=Counter(x^z for x,z in zip(values,fixed))
            assert set(counts.values())=={1<<gcd(k,t)}
            h=Counter(x^z for x,z in zip(values[:len(values)//2],fixed))
            assert max(h.values())<=1<<(k//2)
        row("rotation_dimension",width=k,shifts=k-1)


def check_walsh():
    for d in range(3,14):
        h=(d-1)//2
        k=1<<(d-h)
        totals=[]
        for x in range(1<<h):
            p=k//2-1+((1<<h) if x==0 else 0)
            assert 0<=p<=k
            totals.append(2*p-k)
        assert sum(totals)==0
        for v in range(1,1<<h):
            assert sum(t*(-1)**((v&x).bit_count()%2) for x,t in enumerate(totals))==1<<(h+1)
        row("high_dimension",width=d,minimum_span=h)


if __name__=="__main__":
    check_paths()
    check_translations()
    check_collisions()
    check_walsh()
