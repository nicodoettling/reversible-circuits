"""Direct Boolean identities and price arithmetic for Q80."""

from itertools import product
from math import comb
import json


def dot(a, b):
    return (a & b).bit_count() & 1


def cell_law():
    cases = 0
    for a, first, second, third, fourth, last in product(range(4), repeat=6):
        u, v, w = first ^ second, third, fourth
        a1, a2, a3, a4, a5 = [
            dot(a, t) for t in (first, second, third, fourth, last)
        ]
        for e1, e2, e3, e4, e5 in product(range(2), repeat=5):
            y = ((a1 ^ e1 ^ a2 ^ e2) & (a3 ^ e3)) ^ a4 ^ e4
            column = y ^ a5 ^ e5
            error = ((e1 ^ e2) & dot(a, v)) ^ (dot(a, u) & e3)
            error ^= ((e1 ^ e2) & e3) ^ e4
            assert not error or (e1 or e2 or e3 or e4)
            assert dot(a, w) ^ (dot(a, u) & dot(a, v)) ^ error == y
            assert column ^ a5 ^ e5 == y
            cases += 1
    return cases


def blocks():
    cases = 0
    for side in (1, 2, 3, 4):
        for bits in range(1 << (side * side)):
            pairs = [(1 << (i // side), 1 << (i % side))
                     for i in range(side * side) if bits >> i & 1]
            pairs.append((0, 0))
            rebuilt = 0
            for row, col in pairs:
                for x in range(side):
                    if row >> x & 1:
                        rebuilt ^= col << (x * side)
            assert rebuilt == bits
            cases += 1
    return cases


def bounds():
    count = 0
    for b in range(9, 541):
        s = 1 << (b // 9)
        block = s * s
        k = block * block
        assert (1 << b) % block == 0
        assert k**2 <= (1 << b) // s
        assert s**9 <= 1 << b < (2 * s)**9
        count += 1
    return count


def load():
    # Exact support containment bound, without a probability approximation.
    cases = 0
    for side in (2, 3, 4):
        b = side * side
        for num in (1, 4):
            n = b * num
            tail = 0
            for t in range(n, 0, -1):
                tail += comb(n, t) * (b - 1)**(n - t)
                assert tail <= comb(n, t) * b**(n - t)
                cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({"cell_identities": cell_law(), "supports": blocks(),
                      "integer_sizes": bounds(), "load_bounds": load()},
                     indent=2, sort_keys=True))
