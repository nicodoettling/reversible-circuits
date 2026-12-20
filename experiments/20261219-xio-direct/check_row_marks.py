"""Small transparent checks of the Q82 table identities and distributions."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb
import json


def dot(x, y):
    return (x & y).bit_count() & 1


def matvec(a, x):
    return sum(dot(r, x) << j for j, r in enumerate(a))


def mul(x, y):
    # y is a matrix of two rows, x a row of two bits.
    return (y[0] if x & 1 else 0) ^ (y[1] if x & 2 else 0)


def pivot():
    # K=2, R=1, two labels. Both openings and the top-table change.
    n = 0
    for top in product(range(4), repeat=2):
        if len(set((0, *top))) != 3:
            continue
        for x in range(4):
            h = top + (mul(x, top),)
            def col(u, e):
                return tuple(mul(a, u) ^ b for a, b in zip(h, e))
            def split(y):
                return y[:2], y[2] ^ mul(x, y[:2])
            assert len({split(y) for y in product(range(4), repeat=3)}) == 64
            labels = list(product(range(3), repeat=3))
            for u in product(range(4), repeat=2):
                for e, f in product(labels, repeat=2):
                    y, z = col(u, e), col((2, 1), f)
                    w = tuple(a ^ b for a, b in zip(y, z))
                    assert split(y)[1] == split(e)[1]
                    assert split(w)[1] ^ split(f)[1] == split(e)[1]
                    assert y[2] == split(e)[1] ^ mul(x, y[:2])
                    n += 1
    return n


def cosets():
    # All binary masks of a two by two matrix, including deficient cases.
    cases = 0
    for base in product(range(4), repeat=2):
        shifts = [tuple(mul(a, t) for a in base)
                  for t in product(range(4), repeat=2)]
        counts = Counter(shifts)
        assert len(set(counts.values())) == 1
        for z in product(range(4), repeat=2):
            orbit = [tuple(a ^ b for a, b in zip(z, h)) for h in counts]
            pairs = Counter((x, tuple(a ^ b for a, b in zip(x, g)))
                            for x in orbit for g in shifts)
            assert set(pairs) == set(product(orbit, repeat=2))
            assert len(set(pairs.values())) == 1
            def score(v):
                return (v[0] - 2) * (v[1] + 1)
            mean = sum(abs(score(x)) for x in orbit)
            joint = sum(score(x)**2 * score(y)**2 for x, y in pairs)
            assert joint * len(orbit)**2 >= mean**4
            cases += 1
    return cases


def split_coefficients():
    cases = 0
    for v in range(4):
        for z in product(range(4), repeat=2):
            for shift in product(range(4), repeat=2):
                other = tuple(a ^ b for a, b in zip(z, shift))
                for w0 in range(4):
                    w1 = w0 ^ v
                    assert (matvec(z, w0) ^ matvec(z, w1)
                            ^ matvec(other, w0) ^ matvec(other, w1)) == matvec(shift, v)
                    cases += 1
    return cases


def labels():
    n = 0
    for width, pden, pairs in product((1, 2, 4), (256, 512), (2, 3, 5)):
        p = Fraction(1, pden)
        h = 1 - (1 - p)**4
        size = {t: comb(width, t) * h**t * (1 - h)**(width - t)
                for t in range(width + 1)}
        rho = sum(t * a for t, a in size.items() if t <= pairs) / (2 * pairs * width)
        q = (p - rho) / (2 * size[0])
        assert 0 < 2 * pairs * width * q < 1
        for present in (False, True):
            probs = {}
            for t, a in size.items():
                hit = 2 * q if t == 0 else (Fraction(t, 2 * pairs * width)
                                             if t <= pairs else 0)
                probs[t] = a * (hit if present else 1 - width * hit)
            weight = p if present else 1 - width * p
            assert sum(probs.values()) == weight
            assert sum(a / weight for a in probs.values()) == 1
            n += 1
    return n


def dimensions():
    cases = 0
    for b in range(80, 3201):
        width = 4**(b // 80)
        k0 = 4**(b // 5)
        k = 4**((5 * b) // 12)
        l0 = width * (k0 + k0**2)
        assert l0**40 <= 2**(33 * b + 40)
        assert (k * width)**120 <= 2**(103 * b)
        if b >= 480:
            assert l0 <= k
        cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({"pivot_identities": pivot(), "cosets": cosets(),
                      "split_coefficients": split_coefficients(),
                      "conditional_labels": labels(), "dimensions": dimensions()},
                     sort_keys=True, indent=2))
