"""Exact finite checks of shared-sign pricing and absolute-value contraction."""

import json
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def mean_sign(target, fixed, j):
    free = len(target) - len(fixed)
    if not free:
        return fixed[j] * target[j] * (
            1 if sum(x*y for x, y in zip(target, fixed)) >= 0 else -1)
    base = sum(x*y for x, y in zip(target, fixed))
    own = [0] if j < len(fixed) else [-1, 1]
    others = free - int(j >= len(fixed))
    value = 0
    for revealed in own:
        v = target[j] * fixed[j] if j < len(fixed) else revealed
        for plus in range(others + 1):
            majority = 1 if base + revealed + 2*plus - others >= 0 else -1
            value += comb(others, plus) * v * majority
    return F(value, 1 << free)


def share(out):
    for m in (1, 2, 4):
        labels = list(product((-1, 1), repeat=m))
        expectation = F(sum(abs(sum(t)) for t in labels), m * len(labels))
        assert 3*m*expectation**2 >= 1
        for t in labels:
            for d in range(m+1):
                for fixed in product((-1, 1), repeat=d):
                    for j in range(m):
                        value = mean_sign(t, fixed, j)
                        direct = 0
                        for suffix in product((-1, 1), repeat=m-d):
                            e = fixed + suffix
                            s = 1 if sum(x*y for x, y in zip(t, e)) >= 0 else -1
                            direct += t[j] * s * e[j]
                        assert value == F(direct, 1 << (m-d))
                        if d == 0:
                            assert value == expectation
                        out["conditional_signs"] += 1
        weights = list(range(1, 2*m+1))
        for rows in product(labels, repeat=2):
            def cost(fixed):
                return sum(weights[b*m+j]*mean_sign(t, fixed, j)
                           for b, t in enumerate(rows) for j in range(m))
            e = ()
            for _ in range(m):
                e = max((e + (-1,), e + (1,)), key=cost)
            assert cost(e) >= sum(weights)*expectation
            out["joint_greedy"] += 1


def contraction(out):
    # Other signed terms are a function A on three possible vectors.
    vectors = list(product(range(-2, 3), repeat=3))
    for a, v in product(vectors, repeat=2):
        def sup(x):
            return max(b+y for b, y in zip(a, x)) + max(b-y for b, y in zip(a, x))
        assert sup(list(map(abs, v))) <= sup(v)
        out["contraction_steps"] += 1


if __name__ == "__main__":
    counts = Counter()
    share(counts)
    contraction(counts)
    print(json.dumps(counts, sort_keys=True, indent=2))
