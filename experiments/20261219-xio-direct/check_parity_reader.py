"""Finite counting identities for Q83; no cryptographic experiments."""

from fractions import Fraction
from itertools import product
from math import comb
import json


def parity_splits():
    cases = 0
    for d in (1, 2, 3):
        for z, delta, x in product(range(2**d), repeat=3):
            values = {}
            for mode in (0, 1):
                for left in (0, 1):
                    right = mode ^ left
                    a = x ^ (delta * left)
                    b = (x ^ z) ^ (delta * right)
                    assert a ^ b == z ^ (mode * delta)
                    values[mode, left] = (a, b)
                    cases += 1
            assert values[0, 0][0] == values[1, 0][0]
            assert values[0, 0][1] == values[1, 1][1]
    return cases


def count_masses(length, h):
    # The count of an exchangeable shifted subset. Columns are normalized
    # by the count of subsets of the output weight.
    forward = []
    cases = 0
    for w in range(length + 1):
        mass = []
        for j in range(length + 1):
            overlap = range(max(0, w + j - length), min(w, j) + 1)
            def prob(i):
                changes = j + w - 2 * i
                return h**changes * (1 - h)**(length - changes)
            left = sum(comb(w, i) * comb(length - w, j - i) * prob(i)
                       for i in overlap)
            right = sum(comb(j, i) * comb(length - j, w - i) * prob(i)
                        for i in overlap)
            assert left * comb(length, w) == right * comb(length, j)
            mass.append(left)
            cases += 1
        assert sum(mass) == 1
        forward.append(mass)
    return cases, forward


def smoothing():
    cases = 0
    for n, h in product(range(1, 13), (Fraction(1, 5), Fraction(2, 7))):
        count, masses = count_masses(n, h)
        cases += count
        for r in (Fraction(1, 13), Fraction(1, 9)):
            c = r + h - 2 * r * h
            for j in range(n + 1):
                actual = sum(comb(n, w) * r**w * (1 - r)**(n - w) * masses[w][j]
                             for w in range(n + 1))
                assert actual == comb(n, j) * c**j * (1 - c)**(n - j)
                cases += 1
    return cases


def rank_bounds():
    # Counts of incidence of uniform subspaces with a fixed vector.
    cases = 0
    for d in range(1, 1001):
        assert (2**d - 1)**2 * 2**(2*d-1) <= 2**(4*d) - 1
        assert (2**(d-1) - 1)**2 * 2**(2*d) <= 2**(4*d-1) - 1
        cases += 2
    return cases


def recurrence():
    cases = 0
    for m in (1025, 4097, 16385):
        c0 = 16 * m**2
        old = Fraction(1, 16 * c0)
        for j in range(1, 14):
            goal = Fraction(1, 2**(2**j) * 4 * c0)
            qroot = 4 * c0 / goal
            assert qroot.denominator == 1
            assert c0 * old**2 <= goal / 4
            assert c0 / qroot <= goal / 4
            old = goal
            cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({"parity_splits": parity_splits(), "count_laws": smoothing(),
                      "rank_bounds": rank_bounds(), "recurrence": recurrence()},
                     sort_keys=True, indent=2))
