"""Deterministic checks of finite erasure/carry identities, Q58-59."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json


def triples(n):
    for i in range(n + 1):
        for j in range(n + 1 - i):
            yield i, j, n - i - j


def categories():
    checks = 0
    for n in range(1, 8):
        for x, y in product(triples(n), repeat=2):
            overlap = [min(a, b) for a, b in zip(x, y)]
            for blanks in range(sum(overlap) + 1):
                left = blanks
                common = []
                for value in overlap:
                    common.append(min(value, left))
                    left -= common[-1]
                assert left == 0
                for z in [x, y]:
                    rem = [a - b for a, b in zip(z, common)]
                    assert min(rem) >= 0 and sum(rem) == n - blanks
                    law = [Fraction(0)] * 3
                    for part, mass in [(rem, n - blanks), (common, blanks)]:
                        if mass:
                            for i, count in enumerate(part):
                                law[i] += Fraction(mass, n) * Fraction(count, mass)
                    assert law == [Fraction(t, n) for t in z]
                checks += 1
    return checks


def carries(k, width):
    m = 1 << width
    space = 1 << (width * k)
    positions = [sum(1 << (i * width + j) for i in range(k))
                 for j in range(width)]
    cases = []
    for z in range(space):
        total = sum((z >> (i * width)) % m for i in range(k))
        w, a = divmod(total, m)
        if a < 2:
            cases.append((z, w, a))
    assert len(cases) == 2 * space // m
    good = 0
    mix = [Fraction(0) for _ in range(5)]
    for mask in range(space):
        signed = Counter()
        for z, w, a in cases:
            signed[z & mask, w] += 1 - 2 * a
        tv = Fraction(sum(abs(x) for x in signed.values()), len(cases))
        if all(pos & ~mask for pos in positions):
            good += 1
            assert tv <= Fraction(1, m)
            if mask.bit_count() == width * (k - 1):
                assert tv == Fraction(1, m)
        else:
            assert tv <= 1
        for b in range(5):
            beta = Fraction(b, 4)
            count = mask.bit_count()
            mix[b] += tv * beta ** count * (1 - beta) ** (k * width - count)
    assert good == ((1 << k) - 1) ** width
    for b in range(5):
        cap = 1 - (1 - Fraction(1, m)) * (1 - Fraction(b, 4) ** k) ** width
        assert mix[b] <= cap
    return {"counters": k, "bits": width, "masks": space, "good_masks": good,
            "distance_at_half": str(mix[2])}


def growth():
    count = 0
    for h in range(6, 11):
        k = 1 << h
        for a in range(h, 49):
            delta = Fraction(1, 1 << a)
            assert (1 - (1 - delta) ** k) / 2 - delta / 8 >= k * delta / 8
            count += 1
    return count


if __name__ == "__main__":
    print(json.dumps({"categorical_splits": categories(),
                      "growth_checks": growth(),
                      "cases": [carries(k, w) for k in (2, 3) for w in (1, 2, 3)]},
                     sort_keys=True, indent=2))
