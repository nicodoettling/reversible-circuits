"""Finite two-mark recurrence. Fixed endpoint with a rooted cycle.
No extrapolation from count identities to a sampler.
"""
from pathlib import Path
import sys
import json
from itertools import product, permutations, combinations
from collections import Counter
from math import comb, factorial
from functools import lru_cache

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'20261216-133428-gate-edits'))
from fixed import ConnectedRanks,direct,parts
counter=ConnectedRanks()


def emit(test,**kw):
    print(json.dumps(dict(test=test,**kw),sort_keys=True),flush=True)


def shapes(n,hi=None):
    if not n:
        yield ()
    for i in range(1,min(n,hi or n)+1):
        for row in shapes(n-i,i):
            yield row+(i,)


def classsize(shape):
    c=Counter(shape)
    z=1
    for i,n in c.items():
        z*=i**n*factorial(n)
    return factorial(sum(shape))//z


def components(n,w):
    lab=list(range(n))
    for a,b in w:
        x,y=lab[a],lab[b]
        lab=[x if c==y else c for c in lab]
    return [frozenset(i for i,j in enumerate(lab) if j==v) for v in set(lab)]


def connected_exact(n,t):
    E=list(combinations(range(n),2))
    ans=Counter()
    for w in product(E,repeat=t):
        if len(components(n,w))==1:
            ans[direct.product(n,w)]+=1
    return ans


@lru_cache(None)
def colored(cycles,hidden,t):
    # External cycles are named. The first cycle or first hidden
    # point selects a unique component, then all interleavings.
    if not cycles and not hidden:
        return int(t==0)
    ans=0
    for z in range(int(not cycles),hidden+1):
        for mask in range(int(bool(cycles)),1<<len(cycles),2 if cycles else 1):
            A=tuple(k for i,k in enumerate(cycles) if mask>>i&1)
            B=tuple(k for i,k in enumerate(cycles) if not mask>>i&1)
            v=sum(A)+z
            names=comb(hidden,z) if cycles else comb(hidden-1,z-1)
            for nu in shapes(z):
                shape=tuple(sorted(A+nu))
                mul=names*classsize(nu)*2
                for a in range((len(nu)&1) if z else 2,t+1,2):
                    for j in range(t-a+1):
                        count=counter.count(shape,j)
                        if count:
                            ans+=(mul*comb(t,a)*v**a*comb(t-a,j)*count
                                  *colored(B,hidden-z,t-a-j))
    return ans


def compare(n,limit):
    live=cases=0
    for t in range(limit+1):
        if n<=4 and t<=6:
            check=connected_exact(n,t)
            for g in permutations(range(n)):
                assert check[g]==counter.count(direct.cycle_type(g),t)
        for k in range(1,n+1):
            for others in shapes(n-k):
                shape=tuple(sorted((k,)+others))
                lhs=n*counter.count(shape,t)
                rhs=colored(others,k-1,t)
                # k derivative picks a rooted cycle with k-1 unordered
                # auxiliary labels. The derivative gives n/(k-1)!?
                if rhs!=lhs*factorial(k-1):
                    raise AssertionError((n,t,k,others,lhs,rhs))
                cases+=1
                live+=int(lhs>0)
    emit('two_marks',n=n,limit=limit,rows=cases,positive=live)


if __name__=='__main__':
    for n in range(1,10):
        compare(n,2*n+6)
