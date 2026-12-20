"""Finite algebra checks for Q132-133. No asymptotic parameter claim."""

from collections import Counter
from itertools import combinations
import json
from math import comb


def basis(cols):
    pivots = {}
    for value in cols:
        while value:
            i = value.bit_length()-1
            if i not in pivots:
                pivots[i] = value
                break
            value ^= pivots[i]
    return tuple(pivots.values())


def span(cols):
    result = {0}
    for v in cols:
        result |= {a ^ v for a in result}
    return result


def translations(f, size):
    return [sum(((f >> (x ^ y)) & 1) << x for x in range(size))
            for y in range(size)]


def encode(size, func):
    return sum(func(x) << x for x in range(size))


def rank_mod(space, cols):
    return len(basis([*space, *cols]))-len(space)


stats = Counter()
for f in range(256):
    table = translations(f, 8)
    r = len(basis(table))
    degree = max((u.bit_count() for u in range(8)
                  if sum((f >> x) & 1 for x in range(8) if x & u == x) % 2),
                 default=-1)
    if f:
        assert r >= 1 << degree
    moment = 0
    for x in range(8):
        if (f >> x) & 1:
            moment ^= x
    defects = []
    for v in range(8):
        delta = len(basis(table[x] ^ table[x ^ v] for x in range(8)))
        result = r-2*delta
        assert 0 <= result <= r
        if degree == 3:
            assert r == 8 and result == 8*(v == 0)
        if degree == 2:
            assert r == 4 and moment and (v in (0, moment) or result == 0)
        defects.append(result)
        stats["defects"] += 1
    # The pivot-imbalance bound at fixed rank is at most the sum
    # of the r largest imbalances on the full cube, in any basis.
    for l in range(1, 4):
        cap = sum(sorted((2*(x % (1 << l)).bit_count()-l for x in range(8)),
                         reverse=True)[:r])
        for dirs in combinations(range(1, 8), l):
            if len(basis(dirs)) == l:
                assert sum(defects[v] for v in dirs) <= cap
                stats["independent_sets"] += 1
    stats["tables"] += 1

# Two disjoint coordinate quotients with different ranks, plus an affine bit.
size = 64
left = encode(size, lambda x: int((x & 7) == 7))
right = encode(size, lambda x: int((x >> 3) in (1, 2)))
extra = encode(size, lambda x: (x >> 5) & 1)
matrix = translations(left ^ right ^ extra, size)
affine = basis([(1 << size)-1] +
               [encode(size, lambda x: (x >> i) & 1) for i in range(6)])
assert [len(basis(translations(f, size))) for f in (left, right)] == [8, 4]
for mask, remaining, value in [(7, right, left), (56, left, right)]:
    cells = [encode(size, lambda x: int((x & mask) == c))
             for c in sorted({x & mask for x in range(size)})]
    W = basis([*affine, *cells])
    assert rank_mod(W, translations(value, size)) == 0
    active = translations(remaining, size)
    assert rank_mod(W, matrix) == rank_mod(W, active) > 0
    for v in range(size):
        lhs = [matrix[x] ^ matrix[x ^ v] for x in range(size)]
        rhs = [active[x] ^ active[x ^ v] for x in range(size)]
        assert rank_mod(W, lhs) == rank_mod(W, rhs)
        stats["projected_differences"] += 1
    assert rank_mod(basis([*W, *active]), matrix) == 0
    stats["projection_orders"] += 1

# Selection can start with a subspace not contained in the true enlargement.
K = span([1, 2, 4])
H = span([1, 2, 4, 8])
center = span([1, 2, 8, 16])
assert not center <= H and len(center & H) >= len(K)
assert len(center & K) >= len(K)//2
assert len(center) <= 4*len(center & K)
for k in range(32, 129):
    for a in range(1, k//32+1):
        for j in range(a+1):
            count = sum(comb(k+j, q) for q in range(2*a+1))
            assert count <= 2**j*sum(comb(k, q) for q in range(2*a+1))
            assert count**2 <= 2**(k+2*j)
            stats["dictionary_bounds"] += 1
print(json.dumps(stats, indent=2, sort_keys=True))
