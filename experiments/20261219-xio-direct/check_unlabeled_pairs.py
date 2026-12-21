"""Exact finite checks for Q205. No circuit search is assumed or tested."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from json import dumps
from math import prod


def split_checks():
    count = 0
    tight = 0
    for a in product((F(-1), F(-1, 2), F(0), F(1, 2), F(1)), repeat=6):
        order = sorted(range(6), key=lambda j: (-a[j], j))
        avg = sum(a) / 6
        var = sum(v * v for v in a) / 6 - avg ** 2

        def score(positive):
            return sum(value if i in positive else -value for i, value in enumerate(a)) / 6

        found = score(order[:3])
        assert found == max(score(s) for s in combinations(range(6), 3))
        assert found >= var / 2
        if found == var / 2:
            tight += 1
        count += 1
    return dict(cases=count, equality=tight)


def pair_checks():
    # Four buckets of two points each; signs on points depend on the hypothesis.
    first = (F(1, 4), F(1, 3), F(1, 2), F(2, 3))
    draws = []
    for choices in product(range(2), repeat=8):
        p = prod((1 - first[k // 2] if c else first[k // 2])
                 for k, c in enumerate(choices))
        pairs = tuple((2 * i + choices[2 * i], 2 * i + choices[2 * i + 1])
                      for i in range(4))
        draws.append((pairs, p))
    assert sum(p for _, p in draws) == 1
    distinct = sum(p for pairs, p in draws if all(x != y for x, y in pairs))
    assert distinct == prod(2 * p * (1 - p) for p in first)
    for h in product((-1, 1), repeat=8):
        a = [p * h[2*i] + (1-p) * h[2*i+1] for i, p in enumerate(first)]
        mean = sum(a) / 4
        second = sum(v * v for v in a) / 4
        avg_product = avg_mean = avg_squared_mean = F(0)
        for pairs, p in draws:
            total = sum(h[x] + h[y] for x, y in pairs)
            value = sum(h[x] * h[y] for x, y in pairs)
            avg_product += p * value / 4
            avg_mean += p * total / 8
            avg_squared_mean += p * total ** 2 / 64
            skew = F(value, 4) - F(total, 8) ** 2
            assert -1 <= skew <= 1
        assert avg_product == second
        assert avg_mean == mean
        # The squared mean is biased: it cannot be replaced by mean^2 inside E.
        assert avg_squared_mean == mean ** 2 + (1 - second) / 8
    return dict(draws=len(draws), distinct_probability=str(distinct), signs=256)


def bucket_checks():
    # Enumerate four buckets of two labels, ignoring ordering inside each.
    j = 4
    vertices = range(8)
    rows = [(0, 1), (2, 3), (2, 5), (3, 5), (4, 6), (0, 7)]
    rho = (1, 3, 1, 2, 3, 1, 4, 1)
    charts = 0
    best = None
    for perm in permutations(vertices):
        if any(perm[i] > perm[i + 1] for i in range(0, 8, 2)):
            continue
        bucket = [0] * 8
        for i, z in enumerate(perm):
            bucket[z] = i // 2
        r = [0] * j
        c = [[0] * j for _ in range(j)]
        for z, mass in enumerate(rho):
            r[bucket[z]] += mass
        for a, b in rows:
            c[bucket[a]][bucket[b]] += 1
            c[bucket[b]][bucket[a]] += 1
        # r has denominator 16, c has denominator 24 and mass 1/2.
        dr = [F(x, 16) - F(1, j) for x in r]
        dc = [F(x, 24) - F(1, 2 * j * j) for line in c for x in line]
        price = j * sum(x*x for x in dr) + j*j * sum(x*x for x in dc)
        assert price >= sum(map(abs, dr)) ** 2 + sum(map(abs, dc)) ** 2
        for positive in combinations(range(j), 2):
            f = [1 if i in positive else -1 for i in range(j)]
            total = sum((f[bucket[a]] + f[bucket[b]]) ** 2 for a, b in rows)
            z = F(total, 4 * len(rows))
            cross = sum(dc[i * j + k] * f[i] * f[k] for i in range(j) for k in range(j))
            assert z == F(1, 2) + cross <= F(1, 2) + sum(map(abs, dc))
        best = min(price, best) if best is not None else price
        charts += 1
    return dict(charts=charts, minimum_potential=str(best), balanced_splits=6 * charts)


if __name__ == "__main__":
    print(dumps(dict(split=split_checks(), pairs=pair_checks(), bucket=bucket_checks()),
                sort_keys=True, indent=2))
