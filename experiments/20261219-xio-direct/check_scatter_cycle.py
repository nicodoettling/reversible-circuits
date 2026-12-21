"""Forward identities for Q162; no sampling premise or security tests."""

from fractions import Fraction
from itertools import combinations, product
import json


def parity(x):
    return x.bit_count() & 1


def check_punctured_cube():
    # Pair of arbitrary bits, arbitrary linear coefficients.
    count = 0
    for a, b in product((0, 1), repeat=2):
        for p, q in product(range(8), repeat=2):
            rows = [(a ^ parity(i & p), b ^ parity(i & q)) for i in range(1, 8)]
            assert sum(x*y for x, y in rows) % 2 == a*b
            count += 1
        for i, j in combinations(range(1, 8), 2):
            counts = {x: 0 for x in product((0, 1), repeat=4)}
            for p, q in product(range(8), repeat=2):
                counts[a ^ parity(i & p), b ^ parity(i & q),
                       a ^ parity(j & p), b ^ parity(j & q)] += 1
            assert set(counts.values()) == {4}
    return count


def check_colors():
    color_a = {0, 2, 4}
    color_b = set(range(7)) - color_a
    cases = 0
    for dictionary in range(2):
        matrices = [d for d in product((0, 1), repeat=7)
                    if all(sum(d[i] for i in c) % 2 == dictionary
                           for c in (color_a, color_b))]
        for i, j in combinations(range(7), 2):
            if (j-i) in (1, 6):
                continue
            edges = ((i-1) % 7, i, (j-1) % 7, j)
            counts = {x: 0 for x in product((0, 1), repeat=4)}
            for d in matrices:
                counts[tuple(d[t] for t in edges)] += 1
            assert set(counts.values()) == {2}
            cases += 1
        for d in matrices:
            for y, ya in product((0, 1), repeat=2):
                yb = y ^ ya
                assert sum(d[i] * (ya if i in color_a else yb)
                           for i in range(7)) % 2 == dictionary * y
    return cases


def check_scattering():
    # Arbitrary marks per child, even entire bad copies.
    m, r = 4, 3
    count = 0
    for masks in product(range(1 << m), repeat=r):
        weights = [mask.bit_count() for mask in masks]
        product_moment = 1
        for e in weights:
            product_moment *= m + e
        for x in range(m):
            total = 0
            for shifts in product(range(m), repeat=r):
                hits = sum((mask >> (x ^ a)) & 1 for mask, a in zip(masks, shifts))
                total += 1 << hits
            assert total == product_moment
            count += 1
    return count


def check_gate():
    # Carry identity used in the literal A5 price improvement.
    def mul(p, q):
        return tuple(p[i] for i in q)

    one = tuple(range(5))
    t = (1, 2, 0, 3, 4)
    v = (1, 0, 3, 2, 4)
    w = (3, 2, 1, 0, 4)
    d = mul(w, v)
    assert mul(v, w) == d
    assert mul(mul(t, v), mul(t, t)) == w
    for x, y, z in product((0, 1), repeat=3):
        a, b = x ^ y, x ^ z
        p = one
        for g, flag in [(t, a), (v, b), (mul(t, t), a), (v, z), (w, x)]:
            if flag:
                p = mul(p, g)
        assert p == (d if x+y+z >= 2 else one)
    assert 3**64 <= 2**102 and 12**64 <= 2**230
    assert Fraction(1275, 1000)**20 > 2**7
    assert Fraction(172, 100)**32 > 2**25
    return 8


if __name__ == "__main__":
    print(json.dumps({
        "punctured_cube": check_punctured_cube(),
        "color_pair_marginals": check_colors(),
        "scatter_moments": check_scattering(),
        "carry_cases": check_gate(),
    }, indent=2))
