"""Finite arithmetic for Q8. No assumption instances or security tests."""

import json
from fractions import Fraction
from itertools import product
from math import comb


def weight(x, p):
    return p if x else 1 - p


def check_posterior():
    counts = {"coordinates": 0, "strings": 0}
    for r in (1, 2, 3, 4, 9):
        p = Fraction(1, 2**r)
        alpha = p**4
        t = 2 * p * (1 - p)
        joint = {}
        for e, f in product(range(2), repeat=2):
            v = Fraction(1, 2) if f else p**2 / (1 - t)
            b = (v - alpha) / (1 - 2 * alpha)
            assert 0 <= b <= 1
            lhs = weight(e, p) * weight(e ^ f, p)
            rhs = weight(f, t) * sum(
                weight(z, alpha) * weight(z ^ e, b) for z in range(2)
            )
            assert lhs == rhs
            joint[e, f] = rhs
            counts["coordinates"] += 1
        for size in range(5):
            total = Fraction()
            for bits in product(joint, repeat=size):
                mass = Fraction(1)
                for e, f in bits:
                    mass *= joint[e, f]
                total += mass
                counts["strings"] += 1
            assert total == 1
    return counts


def check_identity():
    count = 0
    for width in range(5):
        for g, pad, e, d in product(range(1 << width), repeat=4):
            public = g ^ pad ^ e
            assert g ^ (e ^ d) == public ^ pad ^ d
            count += 1
    return count


def compose(x, y):
    return tuple(x[j] for j in y)


def inverse(x):
    return tuple(x.index(j) for j in range(len(x)))


def check_gates():
    identity = tuple(range(5))
    a = (1, 2, 3, 4, 0)
    b = (2, 0, 4, 1, 3)
    target = (3, 0, 4, 2, 1)
    for x, y in product((identity, a), (identity, b)):
        result = compose(compose(x, y), compose(inverse(x), inverse(y)))
        assert result == (target if x == a and y == b else identity)
    return 4


def check_bounds():
    votes = 0
    blocks = 0
    for r in (1, 2, 4, 5):
        p = Fraction(1, 1 << r)
        for t in (p, 2 * p * (1 - p)):
            for n in range(1, 10):
                length = 2 * n + 1
                mass = sum(
                    comb(length, j) * t**j * (1 - t)**(length - j)
                    for j in range(n + 1, length + 1)
                )
                assert mass <= 2**length * t**(n + 1)
                votes += 1
            size = 1 << r
            for s in range(1, size + 2):
                mass = sum(
                    comb(size, j) * t**j * (1 - t)**(size - j)
                    for j in range(s, size + 1)
                )
                assert mass <= comb(size, s) * t**s
                blocks += 1
    return {"vote_bounds": votes, "block_bounds": blocks}


if __name__ == "__main__":
    print(json.dumps({
        "posterior": check_posterior(),
        "equal_rows": check_identity(),
        "gate_cases": check_gates(),
        "tails": check_bounds(),
    }, indent=2))
