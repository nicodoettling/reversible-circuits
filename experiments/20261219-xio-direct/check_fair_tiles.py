"""Small exact checks of the rank identities in Q160; no primitive tested."""

import json
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb


def rank(rows):
    pivots = {}
    for value in rows:
        while value:
            pivot = value & -value
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return len(pivots)


def check_inverse(w, h, delta):
    mu = [Fraction()] * (h + 1)
    for rows in product(range(2**w), repeat=w):
        weight = sum(row.bit_count() for row in rows)
        mu[rank(rows)] += delta**weight * (1 - delta)**(w*w - weight)
    assert sum(mu) == 1
    lam = w*w*delta
    for j in range(1, h+1):
        assert sum(mu[j:]) <= lam**j
    pi = [Fraction(comb(h, j), 2**h) for j in range(h+1)]
    v = []
    for j in range(h+1):
        term = pi[j] - sum(mu[i]*v[j-i] for i in range(1, j+1))
        v.append(term / mu[0])
        assert 0 <= v[j] <= pi[j]/mu[0]
    normalizer = sum(v)
    assert 1 <= normalizer <= 1/mu[0]
    law = [Fraction()] * (2*h + 1)
    for i, j in product(range(h+1), repeat=2):
        law[i+j] += mu[i] * v[j] / normalizer
    assert sum(law) == 1
    assert law[:h+1] == [p/normalizer for p in pi]
    assert sum(law[h+1:]) == 1 - 1/normalizer
    assert normalizer-1 <= (sum(pi[3*h//4+1:]) + lam**(h//4)) / mu[0]
    return len(law)


def multiply(a, b):
    return tuple((b[0] if x & 1 else 0) ^ (b[1] if x & 2 else 0) for x in a)


def check_orbits():
    matrices = list(product(range(4), repeat=2))
    gl = [a for a in matrices if rank(a) == 2]
    count = 0
    for m in matrices:
        freq = Counter(multiply(multiply(l, m), r) for l, r in product(gl, repeat=2))
        assert set(freq) == {a for a in matrices if rank(a) == rank(m)}
        assert len(set(freq.values())) == 1
        count += sum(freq.values())
    sums = {}
    for a, b in product(matrices, repeat=2):
        j, k = rank(a), rank(b)
        s = tuple(x ^ y for x, y in zip(a, b))
        if rank(s) == j+k:
            sums.setdefault((j, k), Counter())[s] += 1
    for (j, k), freq in sums.items():
        assert set(freq) == {m for m in matrices if rank(m) == j+k}
        assert len(set(freq.values())) == 1
    return count, len(sums)


def check_gates():
    # 2 by 2 with exactly two gates. Check the conditional full-rank law.
    matrices = list(product(range(4), repeat=2))
    count = 0
    for c in range(4):
        s = c.bit_count()
        freq = Counter()
        for l, r in product(matrices, repeat=2):
            left = tuple(x & c for x in l)
            right = tuple(x if c & (1 << i) else 0 for i, x in enumerate(r))
            result = multiply(left, r)
            assert result == multiply(l, right)
            assert rank(result) <= s
            if rank(left) == rank(right) == s:
                assert rank(result) == s
                freq[result] += 1
            count += 1
        assert set(freq) == {m for m in matrices if rank(m) == s}
        assert len(set(freq.values())) == 1
    return count


if __name__ == "__main__":
    orbit, sums = check_orbits()
    coefficients = sum(check_inverse(w, h, Fraction(1, 2**d))
                       for w in (1, 2, 3) for h in (4, 8, 12) for d in (10, 14))
    print(json.dumps({
        "binomial_inverse_laws": 18,
        "convolution_entries": coefficients,
        "full_rank_sum_types": sums,
        "gate_products": check_gates(),
        "orbit_maps": orbit,
    }, indent=2))
