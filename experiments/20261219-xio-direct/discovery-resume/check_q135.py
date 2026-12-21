"""Exhaustive small identities for unmasked Q135 discovery (no source oracle)."""

import json
from collections import Counter
from itertools import product


def chi(mask, val):
    return (-1) ** ((mask & val).bit_count() & 1)


def pair_checks(stats):
    # Four u values, two slots, no extra context for the scalar inequality.
    # Correlations of paired words are expressed in units of 1/8.
    vectors = list(product(range(4), repeat=4))
    signs = {x: [tuple(chi(m, y) for y in x) for m in range(4)] for x in vectors}
    for x, y in product(vectors, repeat=2):
        mass = max(Counter(a ^ b for a, b in zip(x, y)).values())
        total = 0
        for g, h in zip(signs[x], signs[y]):
            paired = [sum(g[u]*(h[u]-h[u ^ d]) for u in range(4)) for d in (1, 2, 3)]
            same = sum(a*b for a, b in zip(g, h))
            assert sum(paired) == 4*same-sum(g)*sum(h)
            score = max(2*abs(sum(g)), *map(abs, paired))
            assert 3*score >= 2*abs(same)
            total += score
        assert 3*total >= 8*mass
        stats["table_pairs"] += 1
    for m, i, row in product(range(16), range(4), range(16)):
        acc = 1
        for j in range(4):
            slot = i ^ j
            if m >> slot & 1:
                acc *= (-1) ** ((row >> slot) & 1)
        assert acc == chi(m, row)
        stats["slot_shifts"] += 1
    # Four local labels bits: b and three unused bits.
    for h in product((-1, 1), repeat=2):
        def action(t):
            if h[0] == h[1]:
                return (t & 12) | ((t & 1) << 1) | ((t & 2) >> 1)
            return t ^ (h[0] == -1)
        p = list(map(action, range(16)))
        assert len(set(p)) == 16
        assert sum(a > b for i, a in enumerate(p) for b in p[i+1:]) % 2 == 0
        for b in (0, 1):
            assert sum(chi(1, p[b+2*j]) for j in range(8)) == 4*(h[b]-h[b ^ 1])
        stats["local_actions"] += 1


def projection(stats):
    reg = (1, 1, 1, -1)
    assert sum(reg[m]*reg[m ^ 1] for m in range(4)) == 0 and sum(reg)**2 == 4
    for signs in product((-1, 1), repeat=8):
        for x in range(8):
            mean8 = sum(chi(m, x)*signs[m] for m in range(8))
            sq = 0
            for a, b in product(range(8), repeat=2):
                shifts = (0, a, b, a ^ b)
                for m in range(8):
                    est8 = 2*sum(signs[m ^ s]*chi(s, x) for s in shifts)
                    sq += (est8 - mean8*chi(m, x))**2
            assert 4*sq == 64*8*(64-mean8**2)
            stats["signed_tables_and_targets"] += 1
            stats["projection_locations"] += 64*8


def cycle(n, *labels):
    p = list(range(n))
    for i, j in zip(labels, labels[1:] + labels[:1]):
        p[i] = j
    return p


def mul(p, q):
    return [p[x] for x in q]


def comm(p, q):
    return mul(mul(p, q), mul(list(map(p.index, range(len(p)))),
                               list(map(q.index, range(len(q))))))


def counter_checks(stats):
    for t in (1, 2, 4, 8, 16, 32):
        mod = 2*t+1
        a, b, c, d = range(mod, mod+4)
        n = mod+4
        for value, query in product(range(t+1), repeat=2):
            turn = cycle(n, *range(mod))
            moved = [0, a, b]
            for _ in range(value):
                moved = [turn[x] for x in moved]
            p = comm(cycle(n, *moved), cycle(n, query, c, d))
            assert p == (cycle(n, query, a, c) if value == query else list(range(n)))
            stats["counter_queries"] += 1


if __name__ == "__main__":
    counts = Counter()
    for check in (pair_checks, projection, counter_checks):
        check(counts)
    print(json.dumps(counts, indent=2, sort_keys=True))
