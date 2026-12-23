"""Exhaustive finite identities for the reachability and signed comparisons."""
from collections import defaultdict
from fractions import Fraction as Q
import importlib.util
from itertools import product
from json import dumps
from pathlib import Path


file = Path(__file__).resolve().parents[1] / '20261221-141808-unmarked-clock' / 'check.py'
spec = importlib.util.spec_from_file_location('clockproof',file)
clockproof = importlib.util.module_from_spec(spec)
spec.loader.exec_module(clockproof)


def emit(case,**data):
    print(dumps(dict(test=case,**data),sort_keys=True))


def prefixes():
    c = clockproof.Chain(5)
    index = {x:i for i,x in enumerate(c.words)}
    words = list(product(range(3),repeat=4))
    groups = defaultdict(list)
    for x in words:
        groups[clockproof.signature(x)].append(x)
    for t in (0,1,2):
        pairs = 0
        nonzero = 0
        for g in groups.values():
            # One ball center in each prefix class. Evaluate each suffix separately.
            y = g[0]
            vals,noised = {},{}
            for q in range(3):
                center = index[y+(q,)]
                ball = {center}
                for _ in range(t):
                    ball = {w for i in ball for p in c.R for w in p[i]}
                hit = c.powers([Q(int(i in ball)) for i in range(c.n)],t)[-1]
                assert hit[center]==1
                redrawn = c.proj(hit,0)
                for x in g:
                    i = index[x+(q,)]
                    vals[x,q] = hit[i]
                    noised[x,q] = redrawn[i]
            gap = {x:sum(vals[x,q]-noised[x,q] for q in range(3))/c.n for x in g}
            p = {x:sum(vals[x,q] for q in range(3))/3 for x in g}
            for x,z in product(g,repeat=2):
                assert gap[x]-gap[z] == (p[x]-p[z])/3**4
                pairs += 1
                nonzero += gap[x]!=gap[z]
        emit("fixed-prefix cancellation", attempts=t, classes=len(groups),
             ordered_edges=pairs, nonzero=nonzero)


def balls():
    for t in range(1,8):
        n = 2*t+2
        # A lazy nearest-neighbor path with endpoints just too far apart.
        v = [Q(i<=t) for i in range(n)]
        for _ in range(t):
            v = [(v[max(0,i-1)]+2*v[i]+v[min(i+1,n-1)])/4 for i in range(n)]
        assert v[0]==1 and v[-1]==0
        differences = [a-b for a,b in zip(v,v[1:])]
        assert sum(differences)==1 and max(differences)>=Q(1,n-1)
        emit("ball probability telescope",attempts=t,vertices=n,
             total=str(sum(differences)),max_edge=str(max(differences)))


def predicates():
    # A Walsh extraction using only acceptance conditioned on a positive
    # or negative *public* sign. Do not query negations of the predicate.
    for w in (2,3,5,6):
        h = 1<<(w-1).bit_length()
        rows = [[(-1)**((i&s).bit_count()) for i in range(w)] for s in range(h)]
        for accepted in product(range(2),repeat=w):
            for mark in range(w):
                masses = {1:0,-1:0}
                for row in rows:
                    masses[row[mark]] += sum(a*b for a,b in zip(accepted,row))
                assert masses[1]-masses[-1] == h*accepted[mark]
        emit("positive predicates only",marks=w,assignments=2**w)


def exponents():
    for xi in (Q(1,2),Q(1,3),Q(2,5)):
        for length in (2,3,7):
            p = int(3/xi)+1
            q = length*p+1
            assert p*xi>3 and p>2 and p*length < q
            for s in (2,7,23,101):
                assert s**p <= (s**p)**length <= s**q
            emit("interval slopes",xi=str(xi),length=length,p=p,q=q)


if __name__=="__main__":
    prefixes()
    balls()
    predicates()
    exponents()
