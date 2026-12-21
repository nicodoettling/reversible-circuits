"""Finite forward arithmetic checks for Q164. No cryptographic experiment."""

import json
from itertools import product


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def response_cases():
    # One component of (164.1), at arbitrary test residues.
    total = 0
    q, p = 8, 2
    for a, b, e, f, g, j, s, t in product(range(2), range(2), range(-1, 2),
                                         range(-1, 2), range(q), range(q),
                                         range(q), range(q)):
        left = (p*a + g*s + e) % q
        right = (p*b + j*t + f) % q
        u = (p*b - right + j*t) % q
        coeff = [u, -s*u, p*a, -t*p*a]
        assert (dot([left, g, right, j], coeff) - p*p*a*b + e*f) % q == 0
        total += 1
    return total


def paired_cases():
    total = 0
    for p in (1, 2, 4):
        delta, q = p*p, 2*p*p
        # A two-term integer dot product, with a binary offset choosing
        # either common output bit. Include repeated and zero terms.
        operands = list(product(range(2), repeat=4))
        for x, y, bit in product(operands, operands, range(2)):
            xval, yval = dot(x[:2], x[2:]), dot(y[:2], y[2:])
            for e, f, g, h in product(range(-1, 2), repeat=4):
                first = delta*(xval+(bit ^ (xval % 2))) - (e*f+g*h)
                second = delta*(yval+(bit ^ (yval % 2))) - (e*h+g*f)
                assert (second-first - (e*f+g*h-e*h-g*f)) % q == 0
                total += 1
    return total


def lift_cases():
    # Public row [2, 4, 0] mod 8 includes a nonunit and zero.
    q, z = 8, 64
    row = (2, 4, 0)
    cols = ((4, 0, 0), (6, 1, 0), (0, 0, 1),
            (8, 0, 0), (0, 8, 0), (0, 0, 8))
    numerators = [dot(row, col) for col in cols]
    assert all(v % q == 0 for v in numerators)
    hi = [v//q for v in numerators]
    count = wrapped = 0
    for c in product((0, 1, 3, 8, 32, 63), repeat=len(cols)):
        precalc = [dot(entries, c) % (q*z) for entries in zip(*cols)]
        raw = dot(row, precalc)
        assert raw % q == 0
        assert (raw % (q*z))//q == dot(hi, c) % z
        wrapped += (raw % z)//q != dot(hi, c) % z
        count += 1
    assert wrapped > 0
    return count, wrapped


if __name__ == "__main__":
    lifts, wrapped = lift_cases()
    print(json.dumps({
        "forward_coefficient_cases": response_cases(),
        "paired_integer_changes": paired_cases(),
        "high_division_cases": lifts,
        "cases_requiring_wider_residue": wrapped,
    }, indent=2))
