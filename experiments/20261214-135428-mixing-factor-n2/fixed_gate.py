"""Exact distance-two quotient for reference-conditioned instructions."""
from collections import Counter
from fractions import Fraction as F
import importlib.util
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('probe', ROOT/'experiments/20261203-dense-threshold/square_probe.py')
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)


def key(q):
    cycles = []
    seen = set()
    for i in range(len(q)):
        if i not in seen:
            cyc, j = [], i
            while j not in seen:
                seen.add(j)
                cyc.append(j)
                j = q[j]
            if len(cyc) > 1:
                cycles.append(cyc)
    if not cycles:
        return 'id'
    marked = sum(x in (0, 1) for c in cycles for x in c)
    if len(cycles) == 1:
        assert len(cycles[0]) == 3
        return '3-'+str(marked)
    assert sorted(map(len, cycles)) == [2, 2]
    if marked == 2:
        return '22-same' if any(0 in c and 1 in c for c in cycles) else '22-separate'
    return '22-'+str(marked)


def representative(n, cycles):
    p = list(range(n))
    for c in cycles:
        for i, j in zip(c, c[1:]+c[:1]):
            p[i] = j
    return tuple(p)


def solve(a, b):
    a = [list(map(F, row))+[F(x)] for row, x in zip(a, b)]
    for i in range(len(a)):
        j = next(j for j in range(i, len(a)) if a[j][i])
        a[i], a[j] = a[j], a[i]
        z = a[i][i]
        a[i] = [v/z for v in a[i]]
        for j in range(len(a)):
            if j != i:
                z = a[j][i]
                a[j] = [u-z*v for u, v in zip(a[j], a[i])]
    return [row[-1] for row in a]


def run(n):
    e = tuple(range(n))
    edges = list(itertools.combinations(range(n), 2))
    cycles = [((2,3,4),), ((0,2,3),), ((0,1,2),),
              ((2,3),(4,5)), ((0,2),(3,4)), ((0,1),(2,3)), ((0,2),(1,3))]
    reps = [representative(n, c) for c in cycles]
    keys = [key(q) for q in reps]
    matrix = []
    for q in reps:
        out = Counter()
        for r, count in probe.outcomes(e, q, (0,1), edges).items():
            # Left multiply by a: swap the VALUES 0 and 1.
            relative = tuple(1 if x == 0 else 0 if x == 1 else x for x in r)
            out[key(relative)] += count
        assert sum(out.values()) == n*n
        matrix.append([F(out[k], n*n) for k in keys])
    a = [[F(i==j)-matrix[i][j] for j in range(len(keys))] for i in range(len(keys))]
    h = solve(a, [1]*len(keys))
    assert all(v > 0 for v in h)
    print(json.dumps(dict(N=n, classes=keys, expected_absorption={k:str(v) for k,v in zip(keys,h)},
                          scaled_max_N3=str(max(h)/n**3), scaled_max_N4=str(max(h)/n**4),
                          substochastic_matrix=[[str(v) for v in row] for row in matrix]),sort_keys=True),flush=True)


if __name__ == '__main__':
    for n in (6,7,8,10,20,50,100):
        run(n)
