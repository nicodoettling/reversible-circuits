"""Finite public trigonometric, projection, and integer identities in Q19-20."""

from cmath import exp
from fractions import Fraction
from itertools import product
import json
from math import cos, sin, pi


def chi(q, z):
    return exp(2j*pi*(z % q)/q)


def half(q, z):
    return int(q//4 <= z % q < 3*q//4)


def waves():
    sine = cosine = 0
    for q in (4, 8, 16, 32):
        for x, z, sign, bit in product(range(q), range(q), (-1, 1), (-1, 1)):
            d = x-sign*z
            observed = 1j*sign*bit*chi(q, -sign*d)
            angle = 2*pi*x/q
            ideal = chi(q, z)*bit*(sin(angle)+1j*sign*cos(angle))
            assert abs(observed-ideal) < 1e-12
            sine += 1
        for z, Y, a, v, f, output in product(range(q), range(q), (0, 1),
                                             range(q), (0, 1), (-1, 1)):
            b = half(q, Y)
            total = 0j
            for sign in (-1, 1):
                rho = v - sign*(z-a*Y)
                total += (-1)**(f*b)*output*chi(q, -sign*rho)/2
            ideal = ((-1)**((a ^ f)*b)*output*cos(2*pi*v/q)
                     * chi(q, z + a*(b*(q//2)-Y)))
            assert abs(total-ideal) < 1e-12
            cosine += 1
    return dict(sine=sine, cosine=cosine)


def boundaries():
    checks = taps = 0
    for q in (4, 8, 16, 32, 64):
        for b in (0, 1):
            values = [b*(q//2)-y for y in range(q) if half(q, y) == b]
            values = [(x+q//2) % q-q//2 for x in values]
            assert sorted(values) == list(range(1-q//4, 1+q//4))
            mean = sum(chi(q, x) for x in values)/(q//2)
            assert abs(mean-2*(cos(pi/q)/sin(pi/q)+1j)/q) < 1e-12
            checks += 1
        for sign, delta in product((-1, 1), range(-q//2, q//2+1)):
            bad = sum(half(q, x) != half(q, sign*x+delta) for x in range(q))
            assert bad <= 4*abs(delta)+4
            taps += 1
    return dict(intervals=checks, translations=taps)


def lifts():
    total = flips = 0
    for p0, p1 in [(2, 2), (3, 5), (4, 7)]:
        q = 1 << p1
        for z in range(q):
            for errors in product((-7, 0, 7), repeat=p1-p0+1):
                m = list(range(p0, p1+1))
                phases = [(Fraction(z, 1 << p)+Fraction(delta, 64)) % 1
                          for p, delta in zip(m, errors)]
                carries = [round(2*y-x) for x, y in zip(phases, phases[1:])]
                flips += any(d not in (0, 1) for d in carries)
                out = (1 << p0)*phases[0] + sum((1 << p)*d for p, d
                                                in zip(m, carries))
                assert (out-z-(1 << p0)*Fraction(errors[0], 64)) % q == 0
                total += 1
    assert flips > 0
    return dict(lifts=total, signed_carries=flips)


def projections():
    # D=1 over F_2: top identity, middle 3 by 1, last row 0,1.
    pairs = [(1 | (s << 1), 16 | rho) for s in range(8) for rho in range(16)]
    bad = 0
    for (a, b), (c, d) in product(pairs, repeat=2):
        span = {0}
        for v in (a, b, c, d):
            span |= {z ^ v for z in span}
        bad += len(span) < 16
    assert bad*8 <= len(pairs)**2*3
    return dict(projection_pairs=len(pairs)**2, dependent=bad)


if __name__ == "__main__":
    print(json.dumps({**waves(), **boundaries(), **lifts(), **projections()}, indent=2))
