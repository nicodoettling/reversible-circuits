"""Finite integer and ring identities for Q166, no security experiment."""

import json
from itertools import product


def fields(modulus, q, y, h, v, a, f, n, x, p, rho, rlo, rhi, mark):
    # Scalar component of the shear. At mark=0, changes of P,X on
    # rows and lanes are independent of whether H changes there.
    s = modulus // q
    r = rlo + q*rhi
    c = v*a + f - mark*s
    o = x*y + r
    l = v*p + c*x + s*h + rho
    k = p*y - a*r + n
    read = (l*y - c*o - v*k) % modulus
    effective = s*h*y + rho*y - (f-mark*s)*r - v*n
    assert read == effective % modulus
    assert (mark*s*r) % modulus == (mark*s*rlo) % modulus
    return tuple(value % modulus for value in (c, o, l, k, read))


def check_lift():
    count = high = 0
    modulus, q = 4096, 8
    for v, a, f, mark in product((0, 1), (0, 13, 4095), (-1, 0, 1), (0, 1)):
        for y, delta, x, p, rlo, rhi in product(
            range(q), range(-4, 4), (0, 4095), (0, 4095), (-1, 0, 1), (-2, 1)
        ):
            error = (y*delta + q//2) % q - q//2
            carry = (y*delta - error) // q
            args = (modulus, q, y)
            old = fields(*args, 6, v, a, f, 5, x, p, 1, rlo, rhi, mark)
            new = fields(*args, 6 + mark*delta, v, a, f, 5, (x+delta) % modulus,
                         (p-a*delta) % modulus, 1-f*delta,
                         rlo-error, rhi-carry, mark)
            assert old == new
            high += carry != 0
            count += 1
    return count, high


def check_multicolumn():
    q = 8
    count = 0
    for y in product(range(q), repeat=2):
        for v in product(range(-4, 4), repeat=2):
            z = sum(a*b for a, b in zip(y, v, strict=True))
            e = (z + q//2) % q - q//2
            c = (z-e) // q
            assert abs(c) <= 2*q+1
            assert z == e + q*c
            count += 1
    return count


if __name__ == "__main__":
    total, nonzero = check_lift()
    print(json.dumps({
        "joint_field_equalities": total,
        "nonzero_signed_carries": nonzero,
        "two_column_splits": check_multicolumn(),
    }, indent=2))
