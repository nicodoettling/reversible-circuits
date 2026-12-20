"""Finite algebra for Q54-Q56. No cryptographic instances or security tests."""

import json
from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial


def convolutions():
    terms = increments = wraps = 0
    for t in range(1, 10):
        size = 1 << t
        # Coefficients in the formal ordered tensor basis of two cyclic lists.
        got = Counter()
        for j in range(t):
            d = 1 << j
            scale = -(size >> (j + 1))
            frequencies = [0] * t
            for r in range(size):
                s = (-r) % size
                a = (r + d) % size
                b = (s + d) % size
                got[a, b] += scale
                got[r, b] -= scale
                got[a, s] -= scale
                got[r, s] += scale
                for bit in range(t):
                    frequencies[bit] += ((r ^ a) >> bit) & 1
                increments += 1
            assert frequencies == [0 if i < j else size >> (i-j) for i in range(t)]
        for r in range(size):
            got[r, (1-r) % size] -= size
            got[r, -r % size] += size
        assert not any(got.values())
        terms += size * size

        for a in range(2):
            events = 0
            for r in range(size):
                s = (a-r) % size
                w = int(r + s >= size)
                assert r + s - w * size == a
                events += 1-w
                wraps += 1
            assert events == a+1
    return dict(tensor_entries=terms, carry_cases=increments, wrap_cases=wraps)


def labels():
    # For d=L=1 and modulus two, a lift is a length-four vector.
    # Check every centered Boolean observable on the two parent values.
    vectors = list(product(range(2), repeat=4))
    projections = [(1,) + s for s in product(range(2), repeat=3)]
    def dot(x, y):
        return sum(a*b for a, b in zip(x, y)) % 2

    values = [[dot(a, u) for u in projections] for a in vectors]
    assert all(sum(column) == 8 for column in zip(*values))
    # Frobenius sum of squares of averages on the centered sign.
    norm_sq = sum(Fraction(sum(1-2*v for v in row), 8)**2 for row in values) / 16
    assert norm_sq == Fraction(1, 8)
    # Conditional sampler given a label and a projection has the
    # prescribed eight possible lifts for each new projection.
    pairs = Counter()
    for a in vectors:
        for u, v, x in product(projections, projections, product(range(2), repeat=3)):
            b = (dot(a, u) ^ dot((0,)+x, v),) + x
            assert dot(b, v) == dot(a, u)
            pairs[a, b] += 1
    assert all(pairs[a, b] == pairs[b, a] for a, b in product(vectors, repeat=2))
    assert all(sum(pairs[a, b] for a in vectors) == 512 for b in vectors)
    return dict(lift_draws=sum(pairs.values()), centered_norm_squared=str(norm_sq))


def signs():
    # Check the arithmetic after abstracting each dot product to a scalar.
    checks = 0
    for q in (4, 8):
        for z, y, b, f, s, v, h, j in product(range(q), range(q), (0, 1),
                                             (0, 1), (-1, 1), range(q), (-1, 0, 1), range(3)):
            k = 1 - 2*f
            bit = b ^ f
            target = z + b * (1 << j) * y
            correction = v - f*s*(1 << j)*y
            value = s*z + v + bit*(s*k*(1 << j)*y + h)
            assert (value - (s*target + correction + bit*h)) % q == 0
            assert (-s*correction - target - (-s*value + s*bit*h)) % q == 0
            # The neutral change is a scalar formal identity in four variables.
            assert (f + k*bit) == b
            checks += 1
    # Rational envelope on all weighted carry costs.
    assert (factorial(6) * 4**7)**2 * factorial(12) * 2**12 < 2**96
    return dict(phase_identities=checks)


if __name__ == "__main__":
    print(json.dumps(dict(**convolutions(), **labels(), **signs()), sort_keys=True, indent=2))
