"""Q143: rational reweighting and synchronized finite marginal checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
import json


def solve(a, b):
    # Consistent systems may have dependent indicator columns.
    rows = [list(map(F, u)) + [F(v)] for u, v in zip(a, b)]
    pivots = []
    for j in range(len(rows[0])-1):
        p = len(pivots)
        idx = next((i for i in range(p, len(rows)) if rows[i][j]), None)
        if idx is None:
            continue
        rows[p], rows[idx] = rows[idx], rows[p]
        z = rows[p][j]
        rows[p] = [v/z for v in rows[p]]
        for i in range(len(rows)):
            if i != p and rows[i][j]:
                z = rows[i][j]
                rows[i] = [x-z*y for x, y in zip(rows[i], rows[p])]
        pivots.append(j)
    assert all(not row[-1] for row in rows[len(pivots):])
    x = [F(0)] * len(a[0])
    for i, j in enumerate(pivots):
        x[j] = rows[i][-1]
    return x, len(pivots)


def design(k):
    group = list(permutations(range(4)))
    queries = list(permutations(range(4), k))
    rows = [[queries.index(tuple(p[i] for i in x)) + j*len(queries)
             for j, x in enumerate(queries)] for p in group]
    weights = [1000 + ((11*i + 3) % 17) for i in range(len(group))]
    width = len(queries)**2
    gram = [[0]*width for _ in range(width)]
    mean = [0]*width
    for row, w in zip(rows, weights):
        for i in row:
            mean[i] += w
            for j in row:
                gram[i][j] += w
    goal = F(sum(weights), len(queries))
    coeff, rank = solve(gram, [m-goal for m in mean])
    adjusted = [w * (1-sum(coeff[i] for i in row)) for w, row in zip(weights, rows)]
    assert sum(adjusted) == sum(weights)
    assert min(adjusted) > 0
    assert any(v != goal for v in mean)
    counts = [F(0)]*width
    for row, w in zip(rows, adjusted):
        for i in row:
            counts[i] += w
    assert all(v == goal for v in counts)
    return dict(order=k, dimension=width, rank=rank, before=sum(v != goal for v in mean),
                exact_after=len(counts))


def multiply(a, x):
    # Polynomial basis modulo X^3+X+1.
    z = 0
    for _ in range(3):
        if x & 1:
            z ^= a
        x >>= 1
        a <<= 1
        if a & 8:
            a ^= 11
    return z


def compose(p, q):
    return tuple(p[i] for i in q)


def marginal_test():
    group = [tuple(multiply(a, x) ^ b for x in range(8)) for a in range(1, 8)
             for b in range(8)]
    n = len(group)
    idx = {p: i for i, p in enumerate(group)}
    pairs = list(permutations(range(8), 2))
    assert n == len(idx) == len(pairs) == 56
    table = [[idx[compose(p, q)] for q in group] for p in group]
    target = (1, 2, 0, 3, 4, 5, 6, 7)
    assert target not in idx
    assert all(len(set(row)) == n for row in table)
    checked = 0
    # For each ordered starting pair condition three uniform letters on
    # the prescribed last pair. Compare every single-letter marginal and
    # every conditional intermediate action on one or both records.
    singles = {}
    counts = Counter()
    for x0, x1 in pairs:
        names = {(p[x0], p[x1]): i for i, p in enumerate(group)}
        assert len(names) == n
        h = names[target[x0], target[x1]]
        counts[h] += 1
        last = [next(g for g in range(n) if table[g][p] == h) for p in range(n)]
        seen = [Counter() for _ in range(3)]
        mid = {}
        for a in range(n):
            for b in range(n):
                u = table[b][a]
                c = last[u]
                assert table[c][u] == h
                for pos, g in enumerate((a, b, c)):
                    seen[pos][g] += 1
                    for t, w in ((1, a), (2, u)):
                        mid.setdefault((pos, g, t), Counter())[w] += 1
        assert all(list(sorted(d.values())) == [n]*n for d in seen)
        for (pos, g, t), dist in mid.items():
            if pos == 0 and t == 1:
                assert dist == {g: n}
            elif pos == 2 and t == 2:
                assert len(dist) == 1 and table[g][next(iter(dist))] == h
            else:
                assert sorted(dist.values()) == [1]*n
            for x in (x0, x1):
                projected = Counter()
                for w, mass in dist.items():
                    projected[group[w][x]] += mass
                key = (x, pos, g, t)
                assert singles.setdefault(key, projected) == projected
            checked += 1
    assert len(counts) > 1
    return dict(pairs=n, one_gate_conditionals=checked, projected_states=len(singles),
                exact_pair_paths=n**3, possible_endpoints=len(counts), common_paths=0)


if __name__ == "__main__":
    print(json.dumps(dict(designs=[design(1), design(2)], flows=marginal_test()), indent=2))
