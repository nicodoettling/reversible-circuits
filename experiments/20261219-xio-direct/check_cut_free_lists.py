"""Q131: recover independent rules from two-pass tables, without a given cut."""

from collections import Counter
from itertools import combinations
import json


def dot(x, y):
    return (x & y).bit_count() & 1


def affine(x, seed):
    for j in range(3*n):
        i = (3*j+seed) % n
        k = (i+1+(j+seed) % (n-1)) % n
        x ^= dot(x, 1 << k) << i
    return x ^ (seed % size)


def pass_once(x, seed, first):
    # F is triangular in higher input bits; G uses lower output bits.
    # Traversing G in increasing order actually implements its inverse.
    for i in range(n):
        live = range(i+1, n) if first else range(i)
        for a, b in combinations(live, 2):
            if (seed + a*b + i + a) % 4:
                x ^= (dot(x, 1 << a) & dot(x, 1 << b)) << i
    return x


def make(x, seed):
    y = pass_once(affine(x, seed), seed, True)
    y = pass_once(affine(y, seed+1), seed+2, False)
    return affine(y, seed+3)


def reduce_column(basis, column, code=0):
    while column:
        j = column.bit_length()-1
        if j not in basis:
            return column, code
        z, e = basis[j]
        column ^= z
        code ^= e
    return column, code


def masks(table, degree):
    # Deterministic greedy choices at zero clock, in the formal output dual.
    directions, expressions = [], []
    known = {0}
    coords = [sum(dot(x, 1 << i) << x for x in range(size)) for i in range(n)]
    outputs = [sum(dot(y, a) << x for x, y in enumerate(table)) for a in range(size)]
    for j in range(n):
        basis = {}
        terms = []
        for d in range(degree+1):
            for subset in combinations(range(n+j), d):
                mask = sum(1 << i for i in subset)
                col = (1 << size)-1
                for i in subset:
                    col &= coords[i]
                v, e = reduce_column(basis, col, 1 << len(terms))
                if v:
                    basis[v.bit_length()-1] = v, e
                terms.append(mask)
        for a in reversed(range(1, size)):
            if a in known:
                continue
            v, code = reduce_column(basis, outputs[a])
            if not v:
                expressions.append([m for t, m in enumerate(terms) if (code >> t) & 1])
                directions.append(a)
                coords.append(outputs[a])
                known |= {a ^ b for b in known}
                break
        assert len(directions) == j+1
    assert len(known) == size
    return directions, expressions


def evaluate(terms, x):
    return sum(x & m == m for m in terms) % 2


def check(table):
    dirs, eqs = masks(table, 2)
    labels = [sum(dot(y, a) << i for i, a in enumerate(dirs)) for y in range(size)]
    assert len(set(labels)) == size
    for x, y in enumerate(table):
        z = x
        for j, q in enumerate(eqs):
            z |= evaluate(q, z) << (n+j)
        assert z >> n == labels[y]
        for proposed in range(size):
            w = x | (labels[proposed] << n)
            ok = all(evaluate(q, w) == dot(proposed, a) for q, a in zip(eqs, dirs))
            assert ok == (proposed == y)
            stats["formal_pairs"] += 1
        stats["readers"] += 1
    stats["triangular_lists"] += 1
    stats["mixed_masks"] += sum(a.bit_count() > 1 for a in dirs)
    stats["feedback_rules"] += sum(any(m >> n for m in q) for q in eqs)


n = 6
size = 1 << n
stats = Counter()
for seed in range(16):
    table = [make(x, seed) for x in range(size)]
    assert sorted(table) == list(range(size))
    check(table)
    check([table.index(y) for y in range(size)])
assert stats["mixed_masks"] and stats["feedback_rules"]
print(json.dumps(stats, indent=2, sort_keys=True))
