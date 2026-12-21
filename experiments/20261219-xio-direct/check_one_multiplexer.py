"""Forward identities and exact finite probability counts for Q239."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json


def dot(x, y):
    return (x & y).bit_count() & 1


def gate_tables():
    # Order the 3 inputs by the low, middle and high bit.
    def table(fun):
        return sum(fun(i) << i for i in range(8))

    affine = {table(lambda i: dot(i, a) ^ b)
              for a, b in product(range(8), range(2))}
    wanted = {i for i in range(256) if i.bit_count() == 4} - affine
    counts = Counter()
    for x, y, z in product(range(8), repeat=3):
        if not x or y in (0, x) or z in (0, x, y, x ^ y):
            continue
        p = z
        q = z ^ y
        for i in range(8):
            f = (dot(i, x) & dot(i, y)) ^ dot(i, z)
            assert f == dot(i, q if dot(i, x) else p)
            assert f == (sum(dot(i, w) for w in (z, z ^ x, z ^ y)) >= 2)
        truth = table(lambda i: (dot(i, x) & dot(i, y)) ^ dot(i, z))
        counts[truth] += 1
        counts[255 ^ truth] += 1
    assert set(counts) == wanted
    return {"nonlinear_balanced": len(wanted),
            "multiplicity": sorted(set(counts.values()))}


def project(v, columns):
    # First independent columns with first available row pivots.
    basis = {}
    for value in columns:
        for pivot, col in sorted(basis.items()):
            if value & (1 << pivot):
                value ^= col
        if value:
            basis[(value & -value).bit_length() - 1] = value
    for pivot, col in sorted(basis.items()):
        if v & (1 << pivot):
            v ^= col
    return v


def balanced():
    # Each list has a supplied product sum R before introducing
    # its linear contribution. Exhaust arbitrary sums, not just
    # those attainable without noise.
    vectors = range(8)
    cases = 0
    null = 0
    dependent = 0
    for j0, j1, r0, r1, z, u0 in product(vectors, vectors, vectors,
                                               vectors, range(4), vectors):
        jz = (j0 * (z & 1)) ^ (j1 * (z >> 1))
        u = r0 ^ r1 ^ jz
        cols = (j0, j1, u)
        assert project(r0, cols) == project(r1, cols)
        # Include every possible linear contribution to the first list.
        for affine in {0, j0, j1, j0 ^ j1}:
            y = r0 ^ affine ^ u0
            correction = (y ^ u0) ^ project(y ^ u0, cols)
            assert (project(r1, cols) ^ correction ^ u0) == y
            cases += 1
        null += u == 0
        dependent += u in {0, j0, j1, j0 ^ j1}
    return {"restorations": cases, "zero_helper": null,
            "dependent_helper": dependent}


def noise():
    cases = 0
    for delta in (Fraction(1, 4), Fraction(1, 8), Fraction(1, 16)):
        tau = 2 * delta * (1 - delta)
        for t, u in product(range(2), repeat=2):
            if t ^ u:
                joint = tau / 2
            else:
                joint = (1-tau) * (delta if t else 1-delta)**2 / (
                    (1-delta)**2 + delta**2)
            assert joint == delta**(t+u) * (1-delta)**(2-t-u)

        def prob(h, parity):
            return (1 + (-1)**parity * (1 - 2*tau)**h) / 2

        for length in (1, 2, 4, 8):
            for bits in product(range(2), repeat=length):
                parity = sum(bits) % 2
                joint = prob(length, parity)
                for h, bit in zip(range(length, 0, -1), bits, strict=True):
                    one = tau * prob(h-1, 1-parity) / prob(h, parity)
                    joint *= one if bit else 1-one
                    parity ^= bit
                assert not parity
                assert joint == tau**sum(bits) * (1-tau)**(length-sum(bits))
                cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({"gates": gate_tables(), "pairs": balanced(),
                      "noise_assignments": noise()},
                     sort_keys=True, indent=2))
