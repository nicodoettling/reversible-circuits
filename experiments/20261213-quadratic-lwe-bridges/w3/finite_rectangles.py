"""Deterministic exact finite rectangle and state falsification tests."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import json
import os
import sys
import tempfile


def inner(b, x, q):
    return sum(i*j for i,j in zip(b,x)) % q


def clip(q):
    """rho=1, integer row/column weights 0..2, atom caps 0..4, optimal answers."""
    span = range(q)
    weights = list(product(range(3), repeat=q))
    count = nontrivial = equal = 0
    for a in weights:
        # Max success per client input over all randomized or deterministic scalar answers.
        row = sum(a)
        misses = [row-max(sum(a[i] for i in span if (i*j)%q == y) for y in span)
                  for j in span]
        for c in weights:
            mu = row*sum(c)
            r = sum(x*y for x,y in zip(c,misses))
            for u in range(5):
                e = sum(max(0,x*y-u) for x in a for y in c)
                count += 1
                if mu > e + 2*r:
                    nontrivial += 1
                    equal += (mu-e-2*r)**2 == u*q*mu
                    assert (mu-e-2*r)**2 <= u*q*mu
                assert 3*mu <= 4*(e+2*r+u*q)
    return dict(q=q, tests=count, positive_lhs=nontrivial, spectral_equalities=equal)


def rectangles(q, rank):
    """Uniform inputs, all subsets of rows and columns, answers chosen optimally."""
    V = tuple(product(range(q), repeat=rank))
    H = len(V)
    sets = [tuple(i for i in range(H) if (mask>>i)&1) for mask in range(1<<H)]
    dot = [[inner(i,j,q) for j in V] for i in V]
    perfect_max = tests = 0
    for rows in sets:
        win = [max(Counter(dot[i][j] for i in rows).values(), default=0) for j in range(H)]
        for cols in sets:
            size = len(rows)*len(cols)
            error = size-sum(win[j] for j in cols)
            assert size <= 4*error+H
            if not error:
                perfect_max = max(perfect_max,size)
            tests += 1
    assert perfect_max == H
    return dict(q=q, rank=rank, tests=tests, largest_perfect=perfect_max)


def variable_stops():
    """All deterministic static binary tables of size 3, all depth<=2 address policies."""
    D, q = 3, 2
    policies = [(-1,-1,-1)] + [(a,b,c) for a in range(D)
                                for b in range(-1,D) for c in range(-1,D)]
    tables = list(product(range(q), repeat=D))
    raw = defaultdict(set)
    padded = defaultdict(set)
    repeat = stops = 0
    for i,tab in enumerate(tables):
        for j,policy in enumerate(policies):
            t = []
            if policy[0] != -1:
                a = policy[0]
                t.append((a,tab[a]))
                b = policy[1+tab[a]]
                if b != -1:
                    t.append((b,tab[b]))
                    repeat += int(a == b)
            raw[tuple(t)].add((i,j))
            if len(t)<2:
                stops += 1
            while len(t)<2:
                t.append((0,tab[0]))
            padded[tuple(t)].add((i,j))
    assert len(raw) > (D*q)**2 and len(padded) <= (D*q)**2
    assert sum(map(len,padded.values())) == len(policies)*len(tables)
    for pairs in padded.values():
        rows = {i for i,j in pairs}
        cols = {j for i,j in pairs}
        assert pairs == set(product(rows,cols))
    return dict(table_count=len(tables), policies=len(policies), repeated=repeat,
                short_paths=stops, raw_transcripts=len(raw), padded_transcripts=len(padded),
                charged_bound=(D*q)**2)


def monitor():
    """Three cyclic endpoint labels. Four equiprobable A tapes, two equiprobable B tapes.
    At cut, two readable states, only state 0 cheap. Test exact TV including failures.
    """
    visits = 0
    checks = 0
    tight = 0
    N = 8
    for first in product(range(6), repeat=4):
        # Code 0..2 names state 0 with endpoint 0..2, 3..5 names state 1.
        cheap = sum(i < 3 for i in first)
        for continuation in product(range(3), repeat=4):
            good = [0]*3
            for i in first:
                state, label = divmod(i,3)
                for j in range(2):
                    if label == continuation[2*state+j]:
                        good[label] += 1
            # 3*N*TV against the uniform diagonal ideal.
            gap = 3*N-sum(min(3*x,N) for x in good)
            assert 3*cheap*2 <= N+2*gap
            if N+2*gap < 3*N:
                checks += 1
            tight += 3*cheap*2 == N+2*gap
            visits += 1
    return dict(algorithms=visits, nonvacuous=checks, equality=tight)


def save(result):
    path = Path(sys.argv[1])
    if path.name != sys.argv[1] or path.suffix != '.json':
        raise ValueError("use a fresh bare .json name")
    path = Path(__file__).resolve().with_name(path.name)
    if path.exists():
        raise FileExistsError(path)
    with tempfile.NamedTemporaryFile(mode='w', dir=path.parent, delete=False) as f:
        json.dump(result,f,indent=2)
        f.write('\n')
    os.rename(f.name,path)
    print("ok",path.name)


if __name__ == '__main__':
    if len(sys.argv) != 2 or not __debug__:
        raise SystemExit("finite_rectangles.py FRESH.json with assertions")
    save(dict(command=sys.argv, python=sys.version, seed=None,
              clip=[clip(q) for q in (2,3,4)],
              uniform=[rectangles(q,r) for q,r in [(2,3),(4,1),(8,1)]],
              stops=variable_stops(), monitor=monitor()))
