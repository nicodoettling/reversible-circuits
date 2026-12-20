"""Finite algebra checks for Q77--Q78; no security experiments."""

import json
from itertools import permutations, product
from math import comb, factorial


def affine(c, a, x, q):
    return (c + sum(u * v for u, v in zip(a, x))) % q


def toggle(c, a, mask, q):
    return affine(c, a, mask, q), [
        (-u if v else u) % q for u, v in zip(a, mask)
    ]


def xor(x, y):
    return tuple(a ^ b for a, b in zip(x, y))


def algebra():
    # Rectangular gadget identity and the approximate left-vector recurrence.
    # Work with fixed public integer arrays, not samples of a security game.
    count = 0
    q = 16
    for s, x, y, a, b in product(range(q), range(2), range(2), range(q), range(q)):
        h = (-s, 1)
        g = [(2**j, 0) for j in range(4)] + [(0, 2**j) for j in range(4)]
        e = [i % 3 - 1 for i in range(8)]
        cols = [((a + i + x * u) % q, (s * (a + i) + w + x * v) % q)
                for i, ((u, v), w) in enumerate(zip(g, e))]
        t = (a, b)
        bits = [(z >> j) & 1 for z in t for j in range(4)]

        def mul(mat):
            return tuple(sum(u * v for u, v in zip(row, bits)) % q
                         for row in zip(*mat))

        def dot(t):
            return sum(u * v for u, v in zip(h, t)) % q

        assert mul(g) == t
        for j in (0, 3, 5, 7):
            ey = dot(t) - y * dot(g[j])
            value = dot(g[j]) - dot(mul(cols))
            assert (value - (1 - x * y) * dot(g[j]) + x * ey
                    + sum(u * v for u, v in zip(e, bits))) % q == 0
            count += 1
    return count


def rounding():
    q, p = 32, 8
    count = 0
    for c, a0, a1 in product(range(q), repeat=3):
        for mask in product(range(2), repeat=2):
            c1, a = toggle(c, [a0, a1], mask, q)
            cr, ar = c1 * p // q, [v * p // q for v in a]
            cu, au = toggle(cr, ar, mask, p)
            for x in product(range(2), repeat=2):
                z = xor(x, mask)
                v = affine(c, [a0, a1], x, q)
                assert affine(c1, a, z, q) == v
                vr = affine(cr, ar, z, p)
                assert affine(cu, au, x, p) == vr
                assert (v * p - vr * q) % (p * q) < (1 + sum(z)) * q
                count += 1
    return count


def block(bit, active, a, p):
    s = (bit,) * (4 * p) if active else (0,) * (2 * p) + (1,) * (2 * p)
    q = (0, 0) * a + (0, 1) * (2 * p - a)
    return s, q


def distance(x, y):
    assert len(x) == len(y)
    return sum(a != b for a, b in zip(x, y))


def hamming():
    # Tiny moduli check (78.2), not the large-parameter margin premise.
    count = 0
    for p in (3, 4):
        period = 2 * p
        total = period**2
        core = 8 * p
        rem = total - core - period
        assert rem >= 0
        for c, a0, a1 in product(range(p), repeat=3):
            common = (2 * c + a0 + a1 + p) % period
            for b0, b1 in product(range(2), repeat=2):
                prefixes = []
                for side in range(2):
                    s0, q0 = block(b0, side == 0, a0, p)
                    s1, q1 = block(b1, side == 1, a1, p)
                    prefixes.append(s0 + s1 + (0,) * period)
                    pat = q0 + q1 + (1,) * common + (0,) * (period - common)
                assert distance(*prefixes) == core // 2
                for w in range(total + 1):
                    prefix = min(rem, max(0, w - core // 2))
                    keys = (prefixes[0] + (0,) * rem,
                            prefixes[1] + (1,) * prefix + (0,) * (rem - prefix))
                    query = pat + (0, 1) * (rem // 2)
                    assert distance(*keys) == prefix + core // 2
                    assert len(query) == total
                    for i, a, b in ((0, a0, b0), (1, a1, b1)):
                        want = 2 * (c + a * b) + i * (prefix % 2)
                        assert (distance(keys[i], query) - want) % period == 0
                        count += 1
    return count


def permutation_law():
    # A fixed vector of a binomially distributed weight, uniformly shuffled.
    count = 0
    for u in range(1, 8):
        hist = {}
        for perm in permutations(range(u)):
            for w in range(u + 1):
                diff = tuple(int(j < w) for j in perm)
                hist[diff] = hist.get(diff, 0) + comb(u, w)
        assert len(hist) == 2**u and set(hist.values()) == {factorial(u)}
        count += len(hist)
    return count


if __name__ == "__main__":
    print(json.dumps({"gadget_columns": algebra(), "xor_and_round": rounding(),
                      "hamming": hamming(), "shuffled_differences": permutation_law()},
                     sort_keys=True, indent=2))
