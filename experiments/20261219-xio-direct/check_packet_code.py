"""Q65-Q66. Exact small binary code and truncated-polynomial identities."""
from collections import Counter
from itertools import product
from math import comb
import json


# GF(4) = F2[t] / (t^2+t+1).
def mul(a, b):
    return (a if b & 1 else 0) ^ ((0, 2, 3, 1)[a] if b & 2 else 0)


def power(a, k):
    out = 1
    for _ in range(k):
        out = mul(out, a)
    return out


def evaluate(f, x):
    y = 0
    for c in reversed(f):
        y = mul(x, y) ^ c
    return y


def shift(f, a):
    out = []
    for i in range(len(f)):
        value = 0
        for j in range(i, len(f)):
            if comb(j, i) % 2:
                value ^= mul(f[j], power(a, j - i))
        out.append(value)
    return out


def poly_mul(a, b):
    out = Counter()
    for (i, j), c in a.items():
        for (u, w), d in b.items():
            out[i + u, j + w] ^= mul(c, d)
    return {t: v for t, v in out.items() if v}


def solve_multiple(q, degree, j):
    # Binary column elimination: Q times a free multiplier plus the
    # lower unknowns must equal the monic term. Retain the lower terms.
    h = j * degree + 1
    l = h + j
    pivots = {}

    def reduce_column(x, label=0):
        while x:
            pivot = x.bit_length()
            if pivot not in pivots:
                break
            col, bits = pivots[pivot]
            x ^= col
            label ^= bits
        return x, label

    def add(x, label=0):
        new, bits = reduce_column(x, label)
        if new:
            pivots[new.bit_length()] = new, bits

    for u, w, scalar in product(range(h), range(l), (1, 2)):
        a = 0
        for (i, r), c in q.items():
            if i + u < h and r + w < l:
                a ^= mul(c, scalar) << (2 * ((w + r) * h + i + u))
        add(a)
    before = len(pivots)
    for k in range(2 * j * h):
        add(1 << k, 1 << k)
    assert len(pivots) == before + 2 * j * h
    remainder, coefficients = reduce_column(1 << (2 * j * h))
    assert remainder == 0
    e = j & -j
    inverse = {power(a, e): a for a in range(4)}
    return [inverse[(coefficients >> (2 * ((j - e) * h + e * k))) & 3]
            for k in range(degree + 1)]


def reconstruction():
    counts = Counter()
    for degree in (1, 2):
        for f in product(range(4), repeat=degree + 1):
            for a in range(4):
                g = shift(f, a)
                c = evaluate(f, a)
                assert g[0] == c
                g[0] = 0
                factor = {(i, 0): t for i, t in enumerate(g) if t}
                factor[0, 1] = 1
                base = {(0, 0): 1}
                for j in (1, 2, 3, 4):
                    base = poly_mul(base, factor)
                    # Multiply by a nonconstant unit, changing the coefficients.
                    q = poly_mul(base, {(0, 0): a % 3 + 1, (1, 1): 2, (0, 1): 3})
                    order = min(v for u, v in q if not u)
                    assert order == j
                    found = solve_multiple(q, degree, order)
                    assert found == g
                    assert c ^ evaluate(found, a) == f[0]
                    counts[j] += 1
    return dict(counts)


def geometry():
    hist = Counter()
    for shifts in product(range(8), repeat=4):
        bias = max(abs(sum(1 - 2 * ((x & a).bit_count() & 1) for x in shifts))
                   for a in range(1, 8))
        for mask in range(1, 256):
            g = mask.bit_count()
            y = [sum(mask >> (v ^ x) & 1 for v in shifts) for x in range(8)]
            assert sum(y) == 4 * g
            # Clear denominators in the spectral variance estimate.
            assert sum((8 * v - 4 * g) ** 2 for v in y) <= 8 * bias ** 2 * g * (8 - g)
            assert y.count(0) * g * 16 <= bias ** 2 * 64
            hist[bias] += 1
    return dict(hist)


def line_average():
    lines = []
    for direction in [(1, i) for i in range(4)] + [(0, 1)]:
        line = [4 * mul(t, direction[0]) + mul(t, direction[1]) for t in range(4)]
        lines.append(line)
    count = 0
    for table in range(65536):
        total = 16 - 2 * table.bit_count()
        average_sum = sum(1 - 2 * (table >> x & 1) for line in lines for x in line)
        assert average_sum == total + 4 * (1 - 2 * (table & 1))
        assert 16 * average_sum >= 20 * (total - 8)
        count += 1
    return count


if __name__ == "__main__":
    print(json.dumps(dict(multiplicities=reconstruction(),
                          shift_variance_cases=geometry(),
                          line_averages=line_average()), indent=2, sort_keys=True))
