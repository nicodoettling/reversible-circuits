"""Finite checks for the weighted vote and affine precompositions of Q116."""

from collections import Counter
from itertools import permutations, product
import json


def dot(a, b):
    return (a & b).bit_count() & 1


def addresses(columns):
    return [dot(columns[0], x) + 2*dot(columns[1], x) + 4*dot(columns[2], x)
            for x in range(8)]


def prediction(mask, u, suffix):
    # Arbitrary deterministic bits, varying even on the ignored suffix.
    return (mask*3 + u + suffix + u*mask*suffix).bit_count() & 1


stats = Counter()
maps = [a for c in permutations(range(1, 8), 3)
        if len(set(a := addresses(c))) == 8]
assert len(maps) == 168
for rows in product(range(16), repeat=2):
    # phi is fixed here, so these rows can be any table.
    signs = []
    for mask in range(16):
        for u, row in enumerate(rows):
            signs.append(sum((-1)**(prediction(mask, u, j) ^ dot(mask, row))
                             for j in range(4)))
    for u, row in enumerate(rows):
        for i in range(4):
            scores = []
            for mask in range(16):
                offset = mask ^ (1 << i)
                anchor = dot(mask, row)
                assert anchor ^ dot(offset, row) == (row >> i) & 1
                score = sum((-1)**(prediction(offset, u, i ^ j)
                                    ^ anchor ^ ((row >> i) & 1))
                            for j in range(4))
                assert score == signs[2*offset + u]
                scores.append(score)
                stats["slot_offset_tests"] += 1
            assert sum(scores) == sum(signs[u::2])
            stats["marginal_equalities"] += 1

for width, mass in ((1, [1, 3, 0, 0, 1, 0, 2, 1]),
                    (2, [1, 1, 1, 1, 1, 1, 1, 1]),
                    (2, [0, 3, 2, 1, 0, 1, 1, 0])):
    total = sum(mass)
    num_rows = 8 >> width
    moment = 0
    for chart in maps:
        for shift in range(8):
            p = [0]*num_rows
            for x in range(8):
                p[(chart[x] ^ shift) >> width] += mass[x]
            moment += sum((num_rows*a - total)**2 for a in p)
            stats["weight_charts"] += 1
            # One marked child error, with the old ignored bit retained.
            child = [(chart[x] ^ shift)*2 + j for x in range(8) for j in range(2)]
            assert set(child) == set(range(16))
            for bad in range(16):
                assert sum(v == bad for v in child) == 1
                stats["bijective_error_charges"] += 1
    assert moment <= len(maps)*8*num_rows**2 * sum(a*a for a in mass)
    stats["second_moment_bounds"] += 1
print(json.dumps(stats, indent=2, sort_keys=True))
