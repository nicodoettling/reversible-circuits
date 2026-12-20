"""Q72-73: finite permutation identities and exact correlated color moments."""
from fractions import Fraction as F
from itertools import permutations, product
from math import prod
import json


ID = tuple(range(5))
B = (1, 0, 2, 3, 4)
S5 = tuple(permutations(ID))


def mul(x, y):
    return tuple(x[i] for i in y)


def inv(x):
    return tuple(x.index(i) for i in ID)


def shift(a):
    return tuple((i + a) % 5 for i in ID)


def normal_form():
    # One affine exponent takes arbitrary prescribed values at 0 and 1.
    letters = [mul(shift(a), B) for a in range(5)]
    steps = list(product(letters, repeat=2))
    reached = {(ID, ID)}
    todo = list(reached)
    while todo:
        x, y = todo.pop()
        for u, v in steps:
            nxt = (mul(u, x), mul(v, y))
            if nxt not in reached:
                todo.append(nxt)
                reached.add(nxt)
    even = [x for x in S5 if sum(a > b for i, a in enumerate(x)
                                for b in x[i+1:]) % 2 == 0]
    assert all(pair in reached for pair in product(even, repeat=2))
    assert len(reached) == 2 * len(even) ** 2
    return len(even) ** 2


def probe_identity():
    checks = 0
    for s, t in product(S5, repeat=2):
        for f in range(5):
            letter = mul(shift(f), B)
            edge = mul(inv(s), mul(letter, t))
            first = mul(shift(-f), s)
            second = mul(B, t)
            for x in ID:
                assert first[edge[x]] == second[x]
                checks += 1
    return checks


def transport():
    # Vary the two gauge changes and check both probe halves on a letter.
    checks = 0
    for base in (ID, B, shift(1), mul(shift(2), B)):
        ibase = inv(base)
        for q, r in product(S5, repeat=2):
            new = mul(q, mul(base, inv(r)))
            assert mul(inv(new), q) == mul(r, ibase)
            assert mul(inv(q), mul(new, r)) == base
            checks += 1
    return checks


def joint_moments():
    # Count ordered probe pairs out of 25; in the shared case ignore
    # the second draw. A relation of -1 denotes distinct target colors.
    counts = {}
    for rel in (-1, 0, 1):
        masses = [0] * 4
        for x, y in product(ID, repeat=2):
            a = int(x == 0)
            b = int(y == 0) if rel == 0 else int(x == (rel == -1))
            masses[2 * a + b] += 1
        counts[rel] = masses
    bits = tuple(product((0, 1), repeat=3))
    weights = [prod(1 if b else 4 for b in x) for x in bits]
    pairs = list(product(range(8), repeat=2))
    laws = {}
    for rels in product((-1, 0, 1), repeat=3):
        mass = [prod(counts[r][2 * a + b] for a, b, r in zip(bits[i], bits[j], rels))
                for i, j in pairs]
        rho = [F(-1, 4) if r == -1 else F(r) for r in rels]
        laws[rels] = (mass, [prod(r for r, b in zip(rho, subset) if b)
                             for subset in bits])
    checks = 0
    for table in product((0, 1), repeat=8):
        mean = sum(t * w for t, w in zip(table, weights))
        coeff = [sum(F(t * w) * prod(F(5 * b - 1, 2) for b, flag in zip(x, subset)
                                    if flag) for t, w, x in zip(table, weights, bits))
                 for subset in bits]
        assert sum(c*c for c in coeff) == 125 * mean
        for mass, factors in laws.values():
            centered = sum(w * table[i] * table[j] for w, (i, j) in zip(mass, pairs)) - mean**2
            assert centered == sum(c*c*r for c, r in zip(coeff[1:], factors[1:]))
            checks += 1
    return checks


def sparse_sets():
    # A two-bit affine hash on three input bits. For each nontrivial
    # subset and marked coordinate count surviving terms directly.
    maps = [tuple(int(all((row & (8 + z)).bit_count() % 2 == 0 for row in rows))
                  for z in range(8)) for rows in product(range(16), repeat=2)]
    checks = 0
    for m in range(8):
        selected = [u for u in maps if u[m]]
        assert len(selected) == 64
        for mask in range(1, 256):
            if mask == 1 << m:
                continue
            hits = sum(all(u[z] or not (mask >> z & 1) for z in range(8)) for u in selected)
            assert 4 * hits <= len(selected)
            checks += 1
    return checks


if __name__ == "__main__":
    print(json.dumps(dict(even_pairs=normal_form(), label_identities=probe_identity(),
                          gauge_changes=transport(), correlated_moments=joint_moments(),
                          sparse_subsets=sparse_sets()), sort_keys=True, indent=2))
