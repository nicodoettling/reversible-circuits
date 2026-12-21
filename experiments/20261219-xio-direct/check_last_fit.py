"""Exhaustive small binary checks of the Q152 nested-price argument."""
from functools import cache
from fractions import Fraction
from itertools import combinations_with_replacement
import json


DIM = 3
V = range(2**DIM)
BOUND = 5
PRICES = sorted({Fraction(j, k) for j in range(BOUND + 1)
                 for k in range(1, DIM + 1)} | {Fraction(BOUND + 1)})
SAMPLES = sorted(set(PRICES) | {(a + b) / 2 for a, b in zip(PRICES, PRICES[1:])})


def subspaces():
    result = {frozenset({0})}
    for x in V:
        result |= {a.union(v ^ x for v in a) for a in result}
    return sorted(result, key=lambda a: (len(a), sorted(a)))


SPACES = subspaces()


@cache
def chain(c):
    data = [(sum(x in a for x in c), len(a).bit_length() - 1, a) for a in SPACES]
    result = []
    for s in SAMPLES:
        scores = [(f * s.denominator - s.numerator * rank, a) for f, rank, a in data]
        best = max(v for v, _ in scores)
        opt = [a for v, a in scores if v == best]
        least = frozenset.intersection(*opt)
        assert least in opt
        if result:
            assert least <= result[-1]
        if s not in PRICES:
            assert least == result[-1]
        result.append(least)
    return tuple(result[i] for i, s in enumerate(SAMPLES) if s in PRICES)


@cache
def check_tests(left, right):
    # A decision is any function of the selected space, not necessarily
    # monotone in the price. Use the same function on the two histories.
    labels = sorted(set(left + right), key=lambda a: (len(a), sorted(a)))
    lcodes = [1 << labels.index(a) for a in left]
    rcodes = [1 << labels.index(a) for a in right]
    total = witnessed = nonmonotone = 0
    for test in range(1 << len(labels)):
        total += 1
        mask = [bool(test & a) for a in lcodes]
        if not any(ok and a == b for ok, a, b in zip(mask, lcodes, rcodes)):
            continue
        witnessed += 1
        if sum(a != b for a, b in zip(mask, mask[1:])) >= 2:
            nonmonotone += 1
        i = max(i for i, a in enumerate(lcodes) if test & a)
        j = max(j for j, a in enumerate(rcodes) if test & a)
        assert i == j and lcodes[i] == rcodes[j]
    return total, witnessed, nonmonotone


def main():
    counts = dict(pairs=0, prices=0, decision_laws=0, witnessed=0,
                  witnessed_nonmonotone=0, strict_intersection=0)
    for size in range(BOUND + 1):
        for c in combinations_with_replacement(V, size):
            right = chain(c)
            for d in V:
                kernel = frozenset(x for x in V if (x & d).bit_count() % 2 == 0)
                left = chain(tuple(x for x in c if x in kernel))
                counts["pairs"] += 1
                counts["strict_intersection"] += int(left[0] < (right[0] & kernel))
                matched = False
                for a, b in zip(left, right):
                    counts["prices"] += 1
                    assert a <= b and (a == b) == (b <= kernel)
                    assert not matched or a == b
                    matched = a == b
                total, witnessed, nonmonotone = check_tests(left, right)
                counts["decision_laws"] += total
                counts["witnessed"] += witnessed
                counts["witnessed_nonmonotone"] += nonmonotone
    print(json.dumps(dict(dimension=DIM, max_occurrences=BOUND,
                          spaces=len(SPACES), prices=len(PRICES),
                          counts=counts), indent=2))


if __name__ == "__main__":
    main()
