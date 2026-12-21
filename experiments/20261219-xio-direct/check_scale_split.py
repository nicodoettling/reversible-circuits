"""Finite forward calculations of Q235. No security tests."""

from collections import Counter
from itertools import product
import json


def dot(x, y):
    return (x & y).bit_count() & 1


def cell():
    # A two-bit dictionary row, first bit reused, and a two-bit local row.
    # X here is unrestricted. Noise bits stand for realized products.
    trials = 0
    marginals = [Counter() for _ in range(3)]
    both = (0, 1)
    for d, p, x, z, v in product(range(4), repeat=5):
        for s, e, star, f, g, h in product(both, repeat=6):
            a = z ^ s
            b = x ^ v
            left = dot(d, z)
            right = dot(p, x)
            y = left ^ right ^ e
            mask1 = dot(d & 1, s) ^ f ^ star
            mask2 = dot(p, v) ^ g
            yg = left ^ mask1 ^ h
            yk = mask1 ^ mask2
            yl = y ^ left ^ mask2 ^ h
            assert yg == dot(d, a) ^ star ^ f ^ h
            assert yk == dot(d & 1, s) ^ dot(p, v) ^ star ^ f ^ g
            assert yl == dot(p, b) ^ e ^ g ^ h
            assert yg ^ yk ^ yl == y
            assert a ^ s == z and b ^ x == v
            marginals[0][(d, a, star, f, h, s)] += 1
            marginals[1][(d & 1, p, s, v, star, f, g)] += 1
            marginals[2][(p, b, e, g, h, x)] += 1
            trials += 1
    assert [len(u) for u in marginals] == [256, 512, 512]
    assert all(len(set(u.values())) == 1 for u in marginals)
    return dict(cases=trials, fibers=[next(iter(u.values())) for u in marginals])


def final_law():
    # Two-bit tables; fix arbitrary original answers, splits and shared h.
    tapes = 0
    for y, left, h in product(range(4), repeat=3):
        hist = Counter()
        for a, b in product(range(4), repeat=2):
            yg = left ^ a ^ h
            yk = a ^ b
            yl = y ^ left ^ b ^ h
            hist[yg, yl, yk] += 1
            tapes += 1
        assert hist == Counter((u, v, y ^ u ^ v) for u, v in product(range(4), repeat=2))
    return dict(tapes=tapes, outputs_per_split=len(hist))


def feature_check():
    # Scalar AND of three parities, including constant and repeated variables.
    checks = 0
    for bits, x, y, z in product(range(8), repeat=4):
        t = 0
        for i, j, k in product(range(3), repeat=3):
            t ^= ((bits & x) >> i) & ((bits & y) >> j) & ((bits & z) >> k) & 1
        assert t == dot(bits, x) * dot(bits, y) * dot(bits, z)
        checks += 1
    return checks


if __name__ == "__main__":
    print(json.dumps(dict(cell=cell(), final=final_law(), cubics=feature_check()), indent=2))
