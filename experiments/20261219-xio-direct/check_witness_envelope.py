"""Finite rational checks of Q148; no sampling or security experiment."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt
import json


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def components(columns):
    # Pivot by the actual decrease in squared residual norm.
    columns = list(columns)
    while any(any(c) for c in columns):
        rows = [c for c in columns if any(c)]
        scores = [sum(dot(c, r) ** 2 for r in rows) / dot(c, c) for c in rows]
        c = rows[scores.index(max(scores))]
        v = tuple(dot(c, r) / dot(c, c) for r in columns)
        yield c, v
        columns = [tuple(x - k * y for x, y in zip(r, c))
                   for r, k in zip(columns, v)]


def cut(x, stats):
    cs = list(components(zip(*x)))
    rank = len(cs)
    stats[f"rank_{rank}"] += 1
    for i, j in product(range(3), repeat=2):
        assert x[i][j] == sum(a[i] * b[j] for a, b in cs)
    if rank <= 2:
        return
    (left, right), *tail = cs
    u, v = F(33, 32), F(8)
    g = dot(left, left) * dot(right, right)
    e = sum(dot(a, a) * dot(b, b) for a, b in tail)
    l, r = [], []
    for a, b in tail:
        scale = F(1)
        while scale ** 2 > dot(a, a):
            scale /= 2
        while 4 * scale ** 2 <= dot(a, a):
            scale *= 2
        l.append([q / scale for q in a])
        r.append([q * scale for q in b])
    cost = F(0)
    for i, j in product(range(3), repeat=2):
        # The retained and the reset states live on a width-two bond.
        rows = [(u * left[i], 0)] + [(0, v * a[i]) for a in l]
        cols = [(right[j], 0)] + [(0, b[j]) for b in r]
        weight = sum(dot(a, b) ** 2 for a in rows for b in cols)
        assert weight == ((u * left[i] * right[j]) ** 2
                          + v ** 2 * sum(a[i] ** 2 for a in l)
                          * sum(b[j] ** 2 for b in r))
        assert weight >= x[i][j] ** 2
        cost += weight
        stats["pointwise_cells"] += 1
        stats["retaining_only_would_lose"] += int(
            (left[i] * right[j]) ** 2 < x[i][j] ** 2)
    assert cost <= u ** 2 * g + 4 * v ** 2 * len(tail) * e
    assert g + e == sum(dot(row, row) for row in x)


def rounded_gram(cols, bits):
    gram = [[dot(a, b) for a in zip(*cols)] for b in zip(*cols)]
    n = len(gram)
    result = []
    for i in range(n):
        diag = gram[i][i]
        if not diag:
            assert not any(gram[i])
            continue
        assert diag > 0
        row = gram[i]
        approx = []
        for x in row:
            y = F(isqrt((x * x * 4 ** bits) // diag), 2 ** bits)
            assert y * y * diag <= x * x < (y + F(1, 2 ** bits)) ** 2 * diag
            approx.append(-y if x < 0 else y)
        result.append(approx)
        gram = [[gram[j][k] - row[j] * row[k] / diag for k in range(n)]
                for j in range(n)]
    assert not any(any(r) for r in gram)
    return result


def hidden(stats):
    bits = 18
    grids = [list(zip(t[:3], t[3:])) for t in product((F(-1), F(0), F(1)), repeat=6)]
    for cols in grids:
        factors = rounded_gram(cols, bits)
        assert len(factors) <= 2
        for probe in [(1, 0), (0, 1), (1, 1), (1, -2)]:
            true = sum(dot(u, probe) ** 2 for u in cols)
            value = sum(dot(u, probe) ** 2 for u in factors)
            assert abs(true - value) < F(100, 2 ** bits)
            stats["rounded_hidden_tests"] += 1


def main():
    stats = Counter()
    seen = set()
    for alphabet in [(-1, 1), (0, 1)]:
        for entries in product(alphabet, repeat=9):
            if entries not in seen:
                seen.add(entries)
                cut([tuple(map(F, entries[j:j + 3])) for j in (0, 3, 6)], stats)
    hidden(stats)
    for t in range(1, 1001):
        u = 1 + F(1, 16 * t)
        v = 4 * (1 + isqrt(t - 1))
        assert (u * u - 1) * (v * v - 1) >= 1
        assert u * u + F(4 * v * v, 2048 * t * t) <= 1 + F(1, 2 * t)
        stats["budget_cases"] += 1
    print(json.dumps(stats, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
