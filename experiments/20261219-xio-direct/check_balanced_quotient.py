"""Finite forward identities for Q159. No security experiments."""

import json
from fractions import Fraction
from itertools import product


def section(columns):
    # Independent columns in order; leftmost address is the low bit.
    basis = {}
    for j, value in enumerate(columns):
        coefficient = 1 << j
        while value:
            pivot = value & -value
            if pivot not in basis:
                basis[pivot] = value, coefficient
                break
            v, c = basis[pivot]
            value ^= v
            coefficient ^= c

    def split(value):
        coordinate = 0
        for pivot in sorted(basis):
            if value & pivot:
                v, c = basis[pivot]
                value ^= v
                coordinate ^= c
        return value, coordinate

    return split


def image(columns, coordinate):
    value = 0
    for bit, column in enumerate(columns):
        if (coordinate >> bit) & 1:
            value ^= column
    return value


def check_pivots():
    count = dependent = 0
    for cols in product(range(8), repeat=3):
        split = section(cols)
        singular = len({image(cols, i) for i in range(8)}) < 8
        for value, shift in product(range(8), repeat=2):
            reading, c = split(value)
            assert reading ^ image(cols, c) == value
            assert split(value ^ image(cols, shift))[0] == reading
            assert split(reading) == (reading, 0)
            count += 1
            dependent += singular
    return count, dependent


def check_groups():
    # T=2. First two are actual, third is the common extra and fourth
    # the last extra. Arbitrary binary two-address data and one D column.
    count = zero = 0
    for d, *tables in product(range(4), repeat=5):
        for bits in product(range(2), repeat=4):
            rows = [v ^ (d * b) for v, b in zip(tables, bits)]
            u0 = rows[2]
            u = u0 ^ rows[0] ^ rows[1] ^ rows[3]
            cols = [d, u]
            split = section(cols)
            for i in (0, 1):
                a = tables[2] ^ tables[i]
                b = tables[1 - i] ^ tables[3]
                assert u == a ^ b ^ (d * (sum(bits) % 2))
                assert u == u0 ^ rows[i] ^ rows[1 - i] ^ rows[3]
                normal, c = split(rows[i] ^ u0)
                assert split(a)[0] == split(b)[0] == normal
                assert normal ^ image(cols, c) ^ u0 == rows[i]
                count += 1
                zero += u == 0
    return count, zero


def check_parity():
    count = 0
    for delta in map(Fraction, ("1/2", "1/4", "1/8")):
        for t in (1, 2, 4):
            total = [Fraction(0), Fraction(0)]

            def prob(h, bit):
                return (1 + (-1) ** bit * (1 - 2 * delta) ** h) / 2

            for bits in product((0, 1), repeat=2 * t):
                s = sum(bits)
                b = s % 2
                direct = delta**s * (1 - delta) ** (len(bits) - s)
                total[b] += direct
                lifted = prob(len(bits), b)
                for i, bit in enumerate(bits):
                    h = len(bits) - i
                    w0 = (1 - delta) * prob(h - 1, b)
                    w1 = delta * prob(h - 1, b ^ 1)
                    assert w0 + w1 == prob(h, b)
                    lifted *= (w0, w1)[bit] / (w0 + w1)
                    b ^= bit
                assert b == 0 and lifted == direct
                count += 1
            assert total == [prob(2 * t, bit) for bit in (0, 1)]
    return count


def check_tile_sums():
    count = 0
    for x, y, z, w in product(range(4), repeat=4):
        for i, j in product(range(2), repeat=2):
            a, b = (x >> i) & 1, (y >> j) & 1
            c, d = (z >> i) & 1, (w >> j) & 1
            assert (a & b) ^ (c & d) == (((2 * a + c) & (2 * b + d)).bit_count() % 2)
            count += 1
    return count


if __name__ == "__main__":
    pivots, dependent = check_pivots()
    groups, zero = check_groups()
    print(json.dumps({
        "group_designations": groups,
        "group_zero_direction": zero,
        "parity_lifts": check_parity(),
        "pivot_with_shift": pivots,
        "pivot_with_singular_dictionary": dependent,
        "tile_entries": check_tile_sums(),
    }, indent=2))
