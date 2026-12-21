"""Exhaustive identities for Q137 Section 7 and Q138. No random choices."""

import itertools
import json
from collections import Counter
from fractions import Fraction
from functools import lru_cache


@lru_cache(None)
def opt(edges):
    # Each edge corresponds to one bit of the uncovered mask.
    rectangles = []
    for selected in range(1, 1 << len(edges)):
        x, y = set(), set()
        for i, (a, b) in enumerate(edges):
            if selected >> i & 1:
                x.add(a)
                y.add(b)
        if selected.bit_count() == len(x) * len(y):
            rectangles.append((selected, len(x) + len(y)))

    @lru_cache(None)
    def cover(mask):
        if not mask:
            return 0
        edge = mask & -mask
        return min(w + cover(mask & ~s) for s, w in rectangles if edge & s)

    return cover((1 << len(edges)) - 1)


def graph(p, a, b):
    # Canonicalize by first encounter of each vertex.
    left, right, edges = {}, {}, []
    for x, y in enumerate(p):
        z, r = divmod(x, 1 << (3 - a))
        u, w = divmod(y, 1 << (3 - b))
        edges.append((left.setdefault((z, u), len(left)),
                      right.setdefault((r, w), len(right))))
    return tuple(edges)


def tables():
    dcounts = Counter()
    affine = total = 0
    for p in itertools.permutations(range(8)):
        diff = max(max(Counter(p[x] ^ p[x ^ a] for x in range(8)).values())
                   for a in range(1, 8))
        dcounts[diff] += 1
        linear = all(p[x] ^ p[x ^ (1 << j)] == p[0] ^ p[1 << j]
                     for j in range(3) for x in range(8))
        for a, b in itertools.product((1, 2), repeat=2):
            val = opt(graph(p, a, b))
            assert val * diff >= 16
            if linear:
                cross = 1 << (3 - b)
                lker = sum((p[x] ^ p[0]) % cross == 0
                           for x in range(0, 8, 1 << (3 - a)))
                rker = sum((p[x] ^ p[0]) // cross == 0 for x in range(1 << (3 - a)))
                assert val == 8 // lker + 8 // rker
                affine += 1
            total += 1
    return {"D_counts": dict(dcounts), "cuts": total, "affine_formula_checks": affine,
            "distinct_numbered_graphs": opt.cache_info().currsize}


def shear_pair():
    # Four bits, two points. For an ideal table shear, the XOR difference
    # on the modified bank is uniform iff the controlling halves differ.
    states = list(itertools.product(range(4), repeat=2))[1:]
    uniform = {s: Fraction(1, len(states)) for s in states}

    def block(law):
        for flip in (1, 0, 1):
            out = Counter()
            for state, mass in law.items():
                targets = range(4) if state[1 - flip] else (state[flip],)
                for value in targets:
                    new = list(state)
                    new[flip] = value
                    out[tuple(new)] += mass / len(targets)
            law = out
        return law

    def tv(p, q):
        return sum(abs(p.get(s, 0) - q.get(s, 0)) for s in states) / 2

    assert block(uniform) == uniform
    rows = [block({s: Fraction(1)}) for s in states]
    d = max(tv(x, uniform) for x in rows)
    coeff = max(tv(x, y) for x in rows for y in rows)
    assert coeff <= 2 * d and d <= Fraction(3, 4)
    for x in rows:
        assert tv(block(x), uniform) <= coeff * tv(x, uniform)
    return {"difference_rows": len(rows), "max_tv": str(d), "contraction": str(coeff)}


if __name__ == "__main__":
    print(json.dumps({"tables": tables(), "pair": shear_pair()}, indent=2, sort_keys=True))
