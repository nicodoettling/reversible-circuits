"""Q149: exact discrete fourth-moment and stopping-budget arithmetic."""

from fractions import Fraction as F
from itertools import product
import json


# Small integer complex values and halves are exact in binary arithmetic.
SCALARS = [(0j, 4)] + [(complex(x, y), 1) for x, y in product((-1, 1), repeat=2)]


def norm(z):
    q = z.real * z.real + z.imag * z.imag
    assert (q * 4).is_integer() and q < 2**50
    return int(4 * q)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def single(u, v, s):
    return dot(u, [x.conjugate() for x in s]) * dot(s, v)


def check_moment(u, v, retained):
    target = retained + dot(u, v)
    total = avg = energy = 0
    for (a, pa), (b, pb), (c, pc), (d, pd) in product(SCALARS, repeat=4):
        draw = (retained + (1 + 1j) * single(u, v, (a, b)) / 2
                + (1 - 1j) * single(u, v, (c, d)) / 2)
        weight = pa * pb * pc * pd
        total += weight
        avg += weight * draw
        energy += weight * norm(draw)
    assert total == 8**4 and avg == total * target
    assert 4 * energy == total * (4 * norm(target) + sum(map(norm, u)) * sum(map(norm, v)))


def main():
    vectors = [(0j, 0j), (1 + 0j, 0j), (1j, -1), (2 - 1j, -1 + 3j)]
    tests = 0
    for u, v in product(vectors, repeat=2):
        for retained in (0, 1 + 1j, -dot(u, v), 1000 - 713j):
            check_moment(u, v, retained)
            tests += 1
    # Check the sufficient budget, with R standing for a rank upper bound.
    budget = 0
    for width in range(8, 201):
        k = width // 2
        h = (width - k) // 2
        assert k + 2 * h <= width
        for t in (1, 2, 5, 17, 100):
            for r in (width + 1, 5 * width, 257 * width):
                ratio = F(h, 8 * t * r)
                factor = 1 + 4 * r * ratio / h
                assert factor**t < 2
                old_ratio = F(1, 2048 * r * t**2)
                assert ratio / old_ratio == 256 * t * h
                budget += 1
    # A rational upper bound for the final probability, using
    # 2/3 <= log(2) <= 1, aggregate finite-precision error <= 2^(-16(b+1)).
    stopping = 0
    for b in range(4, 301):
        steps = 12 * (b + 1)
        eps = F(1, 2**(8 * (b + 1)))
        rounding = eps**2
        final = F(2**b, 4**steps) + rounding
        assert 1 + 2**b + rounding <= 2**(b + 1)
        assert (1 + final / eps + b + 1) / (8 * (b + 1) * F(2, 3)) < F(1, 4)
        stopping += 1
    print(json.dumps({"discrete_moments": tests, "atoms_per_case": len(SCALARS)**4,
                      "budget_cases": budget, "stopping_cases": stopping},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
