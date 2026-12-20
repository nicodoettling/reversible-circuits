"""Q71: finite signed moments, threshold conversion and subcube splitting."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
import json


def even_moment(row, fixed, half):
    partial = sum(a * b for a, b in zip(row, fixed))
    values = [partial ** k for k in range(2 * half + 1)]
    for a in row[len(fixed):]:
        values = [sum(comb(k, j) * a ** j * values[k - j]
                      for j in range(0, k + 1, 2)) for k in range(2 * half + 1)]
    return values[-1]


def moments():
    checks = 0
    for row in product((-2, 0, 1), repeat=4):
        for half in range(1, 5):
            for size in range(5):
                for fixed in product((-1, 1), repeat=size):
                    actual = even_moment(row, fixed, half)
                    expected = sum(sum(a * b for a, b in zip(row, fixed + rest)) ** (2 * half)
                                   for rest in product((-1, 1), repeat=4 - size))
                    assert actual * 2 ** (4 - size) == expected
                    if not size:
                        assert actual <= prod(range(1, 2 * half, 2)) * sum(x*x for x in row) ** half
                    checks += 1
    return checks


def thresholds():
    # Coordinates are integers in [-2,2], normalized by 2.
    cases = 0
    for g in product(range(-2, 3), repeat=4):
        for score in product((-1, 1), repeat=4):
            mean = sum(score[2*i+j] * g[i] * g[2+j] for i in range(2) for j in range(2))
            tests = [sum(score[2*i+j] * (1 if g[i] > a else -1) *
                         (1 if g[2+j] > b else -1) for i in range(2) for j in range(2))
                     for a, b in product(range(-2, 2), repeat=2)]
            assert F(mean, 4) == F(sum(tests), 16) <= max(tests)
            cases += 1
    return cases


def split():
    cases = 0
    for width in range(1, 7):
        coords = set(range(width))
        for z in range(1, width + 1):
            for left, right in product(combinations(coords, z), repeat=2):
                kept = set(left[:z//2])
                kept.update(sorted(set(right) - kept)[:z//2])
                kept.update(sorted(coords - kept)[:z - len(kept)])
                assert len(kept) == z
                assert min(len(kept.intersection(t)) for t in (left, right)) >= z//2
                assert 2 ** len(coords - kept) * 2 ** len(kept) == 2 ** width
                cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps(dict(conditional_moments=moments(), threshold_pairs=thresholds(),
                          pin_splits=split()), sort_keys=True, indent=2))
