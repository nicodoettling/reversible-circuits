"""Q104-Q105 finite arithmetic only. No evaluation of security or of any code."""

from fractions import Fraction
from itertools import product
from math import comb
import json


def hit():
    # Hit one differing coordinate at the conditional scale.
    for d in range(1, 257):
        width = 1 << (d - 1).bit_length()
        p = Fraction(1, width)
        assert d * p * (1 - p)**(d - 1) >= Fraction(1, 8)
    for count in range(1, 257):
        masses = [0] + [comb(count, k) for k in range(count+1)] + [0]
        tv = sum(abs(a-b) for a, b in zip(masses, masses[1:]))
        assert tv == 2*max(masses)
        assert count*max(masses)**2 <= 4*(1 << (2*count))
    assert Fraction(4, 2**17) + Fraction(2, 256) < Fraction(1, 64)
    return dict(hit_scales=256, binomial_translates=256)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def bits(j, width):
    return tuple((j >> k) & 1 for k in range(width))


def counter():
    cases = 0
    M = 1024
    for b0, b1, w0, w1, toggles in product(*[list(product((0, 1), repeat=2))]*4, (0, 1)):
        masks = (w0, w1)
        coeff = (b0, b1)
        q = sum(dot(b, w) for b, w in zip(coeff, masks)) + toggles
        tag = bits(q, 3)
        assert dot(tag, (1, 2, 4)) == q
        rows = (b0, b1, tag)
        offsets = (tuple(-x for x in w0), tuple(-x for x in w1), (1, 2, 4))
        noise = ((1, -3), (0, 2), (-4, 1, 3))
        terms = [tuple(M*x-y for x, y in zip(v, e))
                 for v, e in zip(offsets, noise)]
        total = sum(dot(row, term) for row, term in zip(rows, terms))
        err = sum(dot(row, e) for row, e in zip(rows, noise))
        assert total == M*toggles - err
        assert abs(err) <= (2*2+3)*4
        cases += 1
    return cases


def mask_identity():
    Q = 256
    count = 0
    for X, r, w, q, d in product((0, 1, 127, 254), (0, 27, 128, 255),
                                  (0, 1, 9), (1, 3, 5), (0, 5, 15)):
        z = (X+r) % Q
        public = (-q * (d*16+w*r)) % Q
        full = (-q * (d*16+w*z)) % Q
        assert (public - full - q*w*X) % Q == 0
        count += 1
    return count


def rotations():
    # Exact signed lifts and worst grid perturbations, including wraps.
    Q, H, tmax, grid = 1 << 22, 3*5*7, 9, 4096
    cases = wrapped = 0
    for q, x, bias in product((1, 3, 5, 7), range(0, Q, 16381), (-1, 0, 1)):
        phases = []
        for t in range(tmax+1):
            turn = (q*(1 << t)*x) % Q
            step = Q//grid
            z = (turn//step)*step + (-1)**t * bias * (Q//256)
            wrapped += int(not 0 <= z < Q)
            phases.append(z % Q)
        assert phases[-1] % (1 << tmax) == 0
        scaled = phases[-1] >> tmax
        for t in range(tmax):
            c = (2*phases[t] - phases[t+1] + Q//2)//Q
            scaled += c*(Q >> (t+1))
        E = ((H//q)*scaled) % Q
        diff = (E-H*x) % Q
        assert min(diff, Q-diff) <= (H//q)*(Q >> (tmax+7))
        for bit in (0, 1):
            assert H*(Q//2)*bit % Q == bit*(Q//2)
        cases += 1
    assert wrapped
    return dict(estimates=cases, wraps=wrapped)


def rational_scales():
    # One half turn becomes zero on doubling, with a carry of +1.
    g0, g1 = Fraction(1, 2), 0
    carry = 2*g0-g1
    assert g1/2 + carry/2 == g0 and g0 - carry/2 != g0
    H, tmax, count = 15, 5, 0
    candidates = sorted({Fraction(i, q) for q in range(1, 26, 2)
                         for i in range(-2*q, 3*q+1)})
    for x, step, sign in product(range(27), range(3), (-1, 0, 1)):
        z = Fraction(x, 27)
        shifts = (Fraction(0), Fraction(1, 3), Fraction(2, 5))
        errors = [Fraction(sign*(-1)**t, 65536) for t in range(tmax+1)]
        grid = [((2**t)*z + shifts[(t+step) % 3] + errors[t]) % 1
                for t in range(tmax+1)]
        total = H * grid[tmax] / (2**tmax)
        for t in range(tmax):
            c = min(candidates, key=lambda a: abs(2*grid[t]-grid[t+1]-a))
            assert (H*c).denominator == 1
            total += H*c / (2**(t+1))
        assert (total - H*z - H*errors[tmax]/(2**tmax)) % 1 == 0
        count += 1
    return count


if __name__ == "__main__":
    print(json.dumps(dict(counting=hit(), counter=counter(),
                          masks=mask_identity(), rotations=rotations(),
                          rational_scales=rational_scales()),
                     indent=2, sort_keys=True))
