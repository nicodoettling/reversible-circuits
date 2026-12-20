"""Elementary counting checks for Q102 only, with deterministic small boxes."""

from collections import Counter
from fractions import Fraction
from itertools import product
import json
from math import gcd


def constants():
    b = 12
    c = 1 + 20 * b * 90 ** (b - 1)
    assert c < 2**80
    tail = sum(Fraction(1, j*j) for j in range(2, 11)) + Fraction(1, 10)
    assert tail < Fraction(66, 100)
    assert Fraction(1, 4) + Fraction(66, 100) == Fraction(91, 100)
    assert Fraction(91, 100)**8 < Fraction(1, 2)
    assert Fraction(13, 256) + Fraction(300, 1536) == Fraction(63, 256)
    assert 2 * (b + 1) * 64 + 1536 == 3200
    for n in range(4, 201):
        ell = 2 * ((n**4 + 1) // 2)
        assert 11 * (ell // 4) >= 4 * n * n + 2 * ell
        assert ell // 4 >= 4 * n * n
    return dict(collision_numerator=c, tail_bound=str(tail), columns=3200)


def pairs():
    count = masses = 0
    for H, D in ((8, 8), (8, 16), (16, 16), (16, 32)):
        for f, g in product(range(-H//2, H//2), repeat=2):
            if 8 * abs(f) < H or gcd(f, g) != 1:
                continue
            count += 1
            X = Counter()
            Y = Counter()
            for u, v in product(range(-D//2, D//2), repeat=2):
                X[g*u - f*v] += 1
                Y[f*u + g*v] += 1
            assert max(map(abs, X)) <= H * D
            for hist in (X, Y):
                assert max(hist.values()) * H <= 10 * D
                masses += len(hist)
    return dict(pairs=count, bins=masses)


def directions():
    shapes = counts = 0
    for b in (3, 4):
        for R in range(2, 5):
            averaged = 0
            for a in product(range(1-R, R), repeat=b):
                A = max(map(abs, a))
                if not A:
                    continue
                g = gcd(*a)
                axis = next(i for i, t in enumerate(a) if abs(t) == A)
                rest = a[:axis] + a[axis+1:]
                nzero = sum(sum(t*x for t, x in zip(rest, y)) % A == 0
                            for y in product(range(A), repeat=b-1))
                assert nzero == g * A**(b-2)
                weight = 1
                for t in a:
                    weight *= R - abs(t)
                averaged += weight * Fraction(g, A)
                counts += 1
            assert averaged * R <= 2*b * 3**(b-1) * R**(2*b)
            shapes += 1
    return dict(shapes=shapes, nonzero_differences=counts)


def fair_bits():
    # Finite images of pairs of ordinary integer sums. Verify essential-bit
    # counting and the two coordinate-displacement identities on small lists.
    samples = list(product((0, 1), repeat=2))
    n = 4
    bits = tuple(product((0, 1), repeat=n))
    patterns = {}
    for cols in product(samples, repeat=n):
        values = {c: tuple(sum(x*y for x, y in zip(c, co)) for co in zip(*cols))
                  for c in bits}
        witnesses = {}
        for j in range(n):
            zero = {values[c]: c for c in bits if not c[j]}
            for c in bits:
                if c[j] and values[c] in zero:
                    witnesses[j] = tuple(x-y for x, y in zip(c, zero[values[c]]))
                    break
        assert 2**(n-len(witnesses)) <= len(set(values.values()))
        patterns[cols] = witnesses
    identities = 0
    for cols, witnesses in patterns.items():
        for j, a in witnesses.items():
            for axis in (0, 1):
                changed = list(cols)
                new = list(cols[j])
                new[axis] ^= 1
                changed[j] = tuple(new)
                alt = patterns[tuple(changed)].get(j)
                if alt is None:
                    continue
                diff = [u-v for u, v in zip(a, alt)]
                assert max(map(abs, diff)) <= 2
                out = [sum(x*y for x, y in zip(diff, col)) for col in zip(*cols)]
                assert out[axis] == new[axis] - cols[j][axis]
                assert out[1-axis] == 0
                identities += 1
    assert identities > 0
    return dict(lists=len(patterns), displacement_identities=identities)


if __name__ == "__main__":
    print(json.dumps(dict(constants=constants(), directions=directions(),
                          pairs=pairs(), fair=fair_bits()), indent=2, sort_keys=True))
