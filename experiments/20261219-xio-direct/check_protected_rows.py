"""Count identities and moment arithmetic for Q84-Q85, no schemes."""

from fractions import Fraction as F
from itertools import product
from math import comb
import json


def conv(*args):
    out = [1]
    for v in args:
        t = [0] * (len(out) + len(v) - 1)
        for i, x in enumerate(out):
            for j, y in enumerate(v):
                t[i+j] += x * y
        out = t
    return out


def binom(n, p):
    return [comb(n, j) * p**j * (1 - p)**(n - j) for j in range(n + 1)]


def scaled(c, v):
    return [c * x for x in v]


def interpolation():
    cases = 0
    for a, b, step in product(range(1, 5), range(4, 12), range(5)):
        r, c, u = F(1, 32), F(1, 5), F(step, 4)
        s = ((a + b) * c - a * r) / b
        v, w = c + u * (r - c), c + u * (s - c)
        common = conv(binom(a-1, v), binom(b-1, w))
        l = scaled(a * (r - c), conv(common, [-1, 1], binom(1, w)))
        h = scaled(b * (s - c), conv(common, [-1, 1], binom(1, v)))
        right = scaled(a * (r - c) * (w - v), conv(common, [1, -2, 1]))
        assert [x + y for x, y in zip(l, h)] == right
        assert sum(right) == 0
        assert sum(j*x for j, x in enumerate(right)) == 0
        cases += 1
    return cases


def count_mixtures():
    cases = 0
    for a, b in product(range(1, 5), range(5, 11)):
        r, h = F(1, 12), F(1, 6)
        weights = [0] * (a + b + 1)
        for i, pi in enumerate(binom(a, r)):
            for j, pj in enumerate(binom(b, r)):
                row = conv(binom(j, 1-h), binom(b-j, h))
                for k, p in enumerate(row):
                    weights[i+k] += pi * pj * p
                    cases += 1
        assert weights == conv(binom(a, r), binom(b, r + h - 2*r*h))
    return cases


def moments():
    # Two possible shared public labels; three-valued signed outputs
    # are independent given the label, not unconditionally.
    cases = 0
    votes = (-1, 0, 1)
    laws = [(F(a, 6), F(6-a-b, 6), F(b, 6))
            for a in range(7) for b in range(7-a)]
    for p, q in product(laws, repeat=2):
        for power in (1, 2):
            means = [sum(x**power * y for x, y in zip(votes, law)) for law in (p, q)]
            result = sum((x*y)**power * (p[i]*p[j] + q[i]*q[j]) / 2
                         for i, x in enumerate(votes) for j, y in enumerate(votes))
            mean = sum(means) / 2
            assert result == mean**2 + (means[0] - means[1])**2 / 4
            cases += 1
    return cases


def bounds():
    cases = 0
    c1 = 16 * 4097**2
    for eta in (F(1, 2), F(1, 3), F(1, 10), F(1, 100)):
        k = 2
        while 1025 * 32 * c1 * (1-eta)**k >= 1:
            k *= 2
        for gamma in (F(1, 10), F(1, 4), F(1, 1000)):
            limit = min(gamma, F(1, 5))
            a = limit / (100*k)
            assert (2 + 25*k) * a < limit
            assert k*a < 1 and a < F(1, 10)
            cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({"interpolation": interpolation(), "mixtures": count_mixtures(),
                      "moments": moments(), "prices": bounds()},
                     sort_keys=True, indent=2))
