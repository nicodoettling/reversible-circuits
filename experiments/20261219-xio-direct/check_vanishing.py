"""Algebra for Q14: interpolation, exposure marginals, and a signed sum."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
import json


def mul(x, y):
    z = 0
    while y:
        if y & 1:
            z ^= x
        y >>= 1
        x = (x << 1) ^ (11 if x & 4 else 0)
    return z


def poly(coeff, x):
    acc = 0
    for a in reversed(coeff):
        acc = mul(acc, x) ^ a
    return acc


def share():
    points = tuple(range(1, 8))
    # Degree 2 inputs give degree at most 6 after a cubic.
    inverses = {x: next(y for y in points if mul(x, y) == 1) for x in points}
    tests = observations = 0
    for size in (5, 6, 7):
        pts = points[:size]
        weights = []
        for x in pts:
            c = 1
            for y in pts:
                if x != y:
                    c = mul(c, mul(y, inverses[x ^ y]))
            weights.append(c)
        for t in (1, 2):
            for subset in combinations(pts, t):
                for b in (0, 1):
                    counts = Counter(tuple(poly((b, u, v), x) for x in subset)
                                     for u, v in product(range(8), repeat=2))
                    assert len(counts) == 8**t
                    assert set(counts.values()) == {8**(2-t)}
                    observations += 1
        # The checked input degrees here depend on size.
        for degree in (1, 2):
            if 3 * degree >= size:
                continue
            keys = [(b, *a) for b in (0, 1) for a in product(range(8), repeat=degree)]
            table = {k: [poly(k, x) for x in pts] for k in keys}
            for first, second in product(keys, repeat=2):
                out = 0
                for c, x, y in zip(weights, table[first], table[second]):
                    # A bilinear part, a cubic part and a constant.
                    out ^= mul(c, mul(x, y) ^ mul(x, mul(x, x)) ^ 1) & 1
                assert out == ((first[0] & second[0]) ^ first[0] ^ 1)
                tests += 1
    return dict(interpolations=tests, marginals=observations)


def tree():
    trials = 0
    for width in range(1, 9):
        flips = [3 << j for j in range(width - 1)]
        for base in range(1 << width):
            labels = {base}
            for edge in flips:
                labels.update({x ^ edge for x in labels})
            assert len(labels) == 1 << (width - 1)
            assert all((x ^ base).bit_count() % 2 == 0 for x in labels)
            trials += 1
    return trials


def signed():
    cases = 0
    for count in range(1, 9):
        for delta in [Fraction(0), Fraction(1, 13), Fraction(1, 2)]:
            # Positive scalar laws B,C. At a bit pattern with w ones, evaluate
            # every homogeneous part of the expansion of the tensor product.
            b = Fraction(1, 3) + delta
            c = b - delta
            norms = [0 for _ in range(count + 1)]
            for w in range(count + 1):
                coeff = [1]
                for i in range(count):
                    v, diff = (c, delta) if i < w else (1-c, -delta)
                    coeff = [v*x + diff*y for x, y in zip(coeff+[0], [0]+coeff)]
                assert sum(coeff) == b**w * (1-b)**(count-w)
                for t in range(count):
                    norms[t] += comb(count, w)*abs(sum(coeff[t+1:]))
            for t in range(count):
                assert norms[t] <= sum(comb(count, s)*(2*delta)**s
                                       for s in range(t+1, count+1))
                cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({**share(), "xor_sets": tree(), "tail_bounds": signed()}, indent=2))
