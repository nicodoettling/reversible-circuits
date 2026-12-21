"""Finite identities for Q170, using exact rationals and a numerical integral."""

import cmath
import json
from fractions import Fraction as F
from itertools import product
from math import cos, log, pi


def multiply(x, y):
    out = [F(0)] * (len(x) + len(y) - 1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            out[i+j] += a*b
    return out


def priced_mass(p, k, bias):
    return sum(a*a for a in p) - 2*bias*sum(a*b for a, b in zip(p, p[k:]))


def check_paired_sites():
    # The protected entries have first derivative zero even though a
    # nonzero one-site move cannot leave the two entries unchanged.
    slopes = (1, 0)
    mass = slope = 0
    polys = []
    for x, y in product(range(2), repeat=2):
        a, b = 2-x, 1+y
        p = multiply((a, a*slopes[x]), (b, -b*slopes[y]))
        polys.append(p)
        assert (p[1] == 0) == (x == y)
        if x == y:
            assert a*b == 2
        mass += p[0]**2
        slope += p[0]*p[1]
    assert (mass, slope) == (25, 15)
    bias, radius = F(1, 8), F(1, 16)
    price = sum(priced_mass([a * radius**i for i, a in enumerate(p)], 1, bias)
                for p in polys)
    assert price < mass
    return {"start": str(mass), "slope": str(slope), "expected": str(price)}


def check_coefficients():
    # Independent Laurent product: p(z) p(1/z) times the density.
    count = 0
    for degree in range(1, 6):
        bias = F(1, 4*degree)
        for coeff in product((-1, 0, 1), repeat=degree+1):
            corr = multiply(coeff, coeff[::-1])
            for k in range(1, degree+1):
                density = [-bias] + [F(0)]*(k-1) + [F(1)] + [F(0)]*(k-1) + [-bias]
                constant = multiply(corr, density)[degree+k]
                assert priced_mass(coeff, k, bias) == constant
                count += 1
    return count


def check_log():
    # Numerical consistency only. Include a small root, no roots, a unit
    # root and a vanishing log coefficient with nonzero lower term.
    tests = [((1,), 1), ((1, 0, -1), 1), ((1, 0, -144), 1),
             ((1, 0, 1e-4), 1), ((1, 2, 2), 2), ((1, 0, 0, 3), 2),
             ((0, 1), 1), ((2, 0, -2, 3), 1)]
    grid = 8192
    for coeff, k in tests:
        bias = 1/(4*max(1, len(coeff)-1))
        if coeff[0]:
            assert k != 1 or len(coeff) < 2 or coeff[1] == 0
            assert k != 2 or 2*coeff[2]*coeff[0] == coeff[1]**2
        mean = 0.
        for j in range(grid):
            t = (j+.5)*2*pi/grid
            v = sum(a*cmath.exp(i*t*1j) for i, a in enumerate(coeff))
            mean += (1-2*bias*cos(k*t))*log(max(.5, abs(v)))/grid
        assert mean >= log(max(.5, abs(coeff[0]))) - 1e-9
    return {"polynomials": len(tests), "midpoints_per_circle": grid}


def check_constants():
    cases = 0
    for t, bits in product(range(1, 129), range(9)):
        bias, beta = F(1, 4*t), F(1, 2**bits)
        x = bias*beta/(128*t)
        r = x/(2*t)
        assert 16*x**2*(1 + 2*bias*x)/(1-x*x) <= 32*x*x <= bias*beta*r
        cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({
        "two_site_example": check_paired_sites(),
        "exact_laurent_checks": check_coefficients(),
        "finite_quadrature": check_log(),
        "radius_checks": check_constants(),
    }, indent=2))
