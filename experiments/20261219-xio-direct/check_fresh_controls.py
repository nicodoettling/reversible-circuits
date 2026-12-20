"""Deterministic small checks of Q122 on full tables, with no supplied cuts in the search."""

from collections import Counter
from itertools import product
import json


def dot(a, b):
    return (a & b).bit_count() & 1


def update(x, gate):
    u, v, t, e = gate
    return x ^ (t if (dot(x, u) + 2*dot(x, v)) ^ e == 3 else 0)


def apply(x, gates):
    for gate in gates:
        x = update(x, gate)
    return x


def directions(table, mask):
    f = [dot(mask, y) for y in table]
    return frozenset(a for a in range(len(f))
                     if all(f[x ^ a] ^ f[x] == f[0] ^ f[a] for x in range(len(f))))


def space(gates, size):
    return frozenset(a for a in range(size)
                     if not any(dot(a, v) for gate in gates for v in gate[:2]))


def eligible(gates, remainder, mask):
    if any(dot(mask, gate[2]) for gate in remainder):
        return False
    for i, gate in enumerate(gates):
        target = gate[2]
        if not any(dot(target, v) for later in gates[i+1:] for v in later[:2]):
            if not dot(target, mask):
                return False
    return True


stats = Counter()
for v1, v2 in product(range(4, 32, 4), [1, 2, 3, 16, 17, 18, 19]):
    for e1, e2 in product(range(4), repeat=2):
        gates = [(1, 2, v1, e1), (4, 8, v2, e2)]
        exact = space(gates, 32)
        table = [apply(x, gates) for x in range(32)]
        for mask in range(1, 32):
            if eligible(gates, [], mask):
                assert directions(table, mask) == exact
                stats["eligible_parities"] += 1
                stats["invisible_first_gate"] += int(not dot(mask, v1))
            else:
                assert directions(table, mask) != exact
                stats["missing_sink"] += 1
        stats["two_update_circuits"] += 1


def chart_menu(table, k):
    return {d for mask in range(len(table)) if len(d := directions(table, mask)) >= 1 << k}


def rooted_count(table, inverse, a, b):
    # Two roots agree exactly when propagating all labels gives a bijection.
    size = len(table)
    colors = [[x ^ v for x in range(size)] for v in sorted(a) if v]
    colors += [[inverse[y ^ v] for y in table] for v in sorted(b) if v]

    def equivalent(x, y):
        f, g = {x: y}, {y: x}
        todo = [(x, y)]
        while todo:
            x0, y0 = todo.pop()
            for color in colors:
                i, j = color[x0], color[y0]
                if i in f or j in g:
                    if f.get(i) != j or g.get(j) != i:
                        return False
                else:
                    f[i], g[j] = j, i
                    todo.append((i, j))
        return True

    reps = []
    for x in range(size):
        if not any(equivalent(x, r) for r in reps):
            reps.append(x)
    return len(reps)


for biases in product(range(4), repeat=4):
    left = [(3, 6, 8, biases[0]), (12, 24, 35, 2)]
    right = [(5, 10, 15, biases[1]), (20, 33, 2, 0)]
    m1, m2 = ((27, 12), (4, 21), (4, 12), (27, 21))[biases[3]]
    middle = [(9, 18, m1, biases[2]), (17, 34, m2, 3)]
    for block in (left, right, middle):
        assert len(space(block, 64)) == 4
        for u, v, t, e in block:
            assert not (dot(u, t) or dot(v, t))
    gates = left+middle+right[::-1]
    table = [apply(x, gates) for x in range(64)]
    assert len(set(table)) == 64
    inverse = [table.index(x) for x in range(64)]
    for outer, rest, values in ((left, gates[2:], table),
                                (right, gates[::-1][2:], inverse)):
        assert any(eligible(outer, rest, mask) for mask in range(64))
        assert space(outer, 64) in chart_menu(values, 2)
    types = rooted_count(table, inverse, space(left, 64), space(right, 64))
    assert 0 < types <= 16
    stats["three_block_tables"] += 1
    stats["largest_type_count"] = max(stats["largest_type_count"], types)

# Larger updates over the four-element field with arbitrary psi.
def mul(x, y):
    z = (x if y & 1 else 0) ^ (x << 1 if y & 2 else 0)
    return z ^ (7 if z & 4 else 0)


for psi in product(range(4), repeat=4):
    f = [mul(x >> 2, x & 3) ^ psi[x & 3] for x in range(16)]
    for delta in range(1, 16):
        assert Counter(f[x] ^ f[x ^ delta] for x in range(16)) == {i: 4 for i in range(4)}
        stats["block_derivatives"] += 1

assert stats["invisible_first_gate"] and stats["largest_type_count"] > 1
print(json.dumps(stats, indent=2, sort_keys=True))
