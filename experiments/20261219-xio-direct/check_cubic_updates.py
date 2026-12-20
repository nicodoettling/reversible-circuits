"""Finite rank, counting and exact mask-recovery checks for Q122 Section 7."""

from collections import Counter
from math import comb
import json


def monomials(d):
    return [sum(1 << x for x in range(1 << d) if (x & m) == m)
            for m in range(1 << d) if m.bit_count() <= 3]


def diff(f, a, size):
    return f ^ sum(((f >> (x ^ a)) & 1) << x for x in range(size))


def rank(values):
    pivots = {}
    for v in values:
        while v:
            i = v.bit_length()
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    return len(pivots)


def values(m):
    space = [0]
    for v in m:
        space += [s ^ v for s in space]
    return space


def dot(x, y):
    return (x & y).bit_count() & 1


stats = Counter()
for d in range(2, 8):
    size = 1 << d
    basis = monomials(d)
    m = 1+(d-1)+comb(d-1, 2)
    for a in range(1, size):
        derivatives = [diff(f, a, size) for f in basis]
        assert rank(derivatives) == m
        stats["derivative_ranks"] += 1
        if d <= 4:
            counts = Counter(values(derivatives))
            assert len(counts) == 1 << m
            assert set(counts.values()) == {1 << (len(basis)-m)}
            # Include a core term of degree d, not part of the cubic law at d=4.
            for core in (0, 1, 5, 23):
                v = diff(core, a, size)
                bad = counts[v]+counts[v ^ ((1 << size)-1)]
                assert bad <= 2 << (len(basis)-m)
                stats["shift_count_inequalities"] += 1

# Seven wires, four active bits, two inert bits besides the cubic target.
# Cross-coupled core and cubic, then a different block on the other side.
size = 128
for coef in range(0, 1 << 15, 103):
    f = 0
    for j, monomial in enumerate(monomials(4)):
        if coef >> j & 1:
            f ^= monomial
    table = []
    for x in range(size):
        t = x & 15
        y = x ^ (((f >> t) & 1) << 4)
        y ^= ((y & 7) == 5) << 3
        y ^= ((y & 12) == 8) << 1
        # The latter block only changes bits invisible to 0b11000.
        y ^= ((y & 80) == 80) << 5
        y ^= ((y & 36) == 32)
        table.append(y)
    assert len(set(table)) == size
    obs = [dot(y, 24) for y in table]
    g = sum(obs[t] << t for t in range(16))
    passing = all(diff(g, a, 16) not in (0, 65535) for a in range(1, 16))
    kernel = [a for a in range(size)
              if all(obs[x] ^ obs[x ^ a] == obs[0] ^ obs[a] for x in range(size))]
    assert passing == (kernel == list(range(0, size, 16)))
    stats["good" if passing else "exceptional"] += 1
assert stats["good"] and stats["exceptional"]
# Rotation by one in both maps: the right mask space must account
# for two rotations on the left displacement, not just one.
def rotate(x, i):
    return ((x << i) | (x >> (5-i))) & 31


def reverse_middle(y):
    return rotate(y ^ ((y & 6) == 6), 4)


def reverse_left(z):
    x = rotate(z, 4)
    return x ^ (2 if x & 5 == 5 else 0)


differences = [rotate(reverse_left(reverse_middle(y)), 2) ^ y for y in range(32)]
assert set(differences) == {0, 1, 8, 9}
for mask in range(32):
    seen = {dot(mask, v) for v in differences}
    assert (len(seen) == 1) == (mask & 9 == 0)
    stats["right_mask_tests"] += 1
    stats["one_rotation_mismatches"] += int((len(seen) == 1) != (mask & 5 == 0))
assert stats["one_rotation_mismatches"]
print(json.dumps(stats, indent=2, sort_keys=True))
