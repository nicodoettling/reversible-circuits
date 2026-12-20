"""Exact XOR, counting and linear identities for the public corrections."""
from fractions import Fraction
from itertools import product
import json


def corrected_tables():
    cases = 0
    for s, t, u, v in product(range(8), repeat=4):
        w = s ^ t
        b = w ^ u ^ v
        assert (s ^ u) ^ (t ^ v) == b
        assert (s ^ u) ^ u == s
        assert (t ^ v) ^ b ^ u == s
        cases += 1
    return cases


def absolute_value():
    cases = 0
    grid = [Fraction(i, 3) for i in range(-3, 4)]
    for p, m, pp, mm in product(grid, repeat=4):
        sign = 1 if pp >= mm else -1
        loss = abs(p - m) - sign * (p - m)
        assert 0 <= loss <= 2 * (abs(p - pp) + abs(m - mm))
        cases += 1
    return cases


def binary_rank(columns):
    pivots = {}
    for value in columns:
        while value:
            pivot = value.bit_length()
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return len(pivots)


def connector(m):
    # At a single address the unused port in each public switch has
    # a free pair bit; its triangle contribution can be eliminated.
    columns = []
    for i in range(m):
        a = 6 * i
        for start in [a, a + 3]:
            columns.extend((1 << start) ^ (1 << (start + j)) for j in (1, 2))
        columns.extend((1 << (a + j)) ^ (1 << (a + 3 + j)) for j in (0, 2))
        columns.append((1 << (a + 4)) ^ (1 << ((a + 7) % (6 * m))))
    assert all(v.bit_count() == 2 for v in columns)
    assert binary_rank(columns) == 6 * m - 1
    for inactive in [1, m]:
        extras = [1 << (6 * m + j) for j in range(inactive)]
        assert binary_rank(columns + extras) == 6 * m + inactive - 1
    return dict(requests=m, active_rank=6 * m - 1, all_split_rank=7 * m - 1)


def strips():
    cases = 0
    for a in range(1, 4):
        for table in range(1 << (1 << a)):
            def read(i):
                return table >> i & 1

            for address in range(1 << a):
                x = address
                bit = read(0)
                for k in range(a):
                    if x & (1 << k):
                        y = x ^ (1 << k)
                        bit ^= read(x) ^ read(y)
                        x = y
                assert not x and read(address) == bit
                cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps(dict(correction_cases=corrected_tables(),
                          sign_inequalities=absolute_value(),
                          connectors=[connector(m) for m in (1, 2, 3, 5, 512)],
                          strip_cases=strips()), indent=2, sort_keys=True))
