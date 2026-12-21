"""Exhaustive binary checks of the row-sum and coefficient-cover lemma."""

import json
from collections import Counter
from fractions import Fraction
from itertools import product


def bits(v):
    while v:
        p = v & -v
        yield p.bit_length() - 1
        v ^= p


def subsets(v):
    u = v
    while True:
        yield u
        if not u:
            break
        u = (u - 1) & v


def factor(rows):
    # Each elimination pivot gives one right factor and a mask of uses.
    pivots = {}
    masks = Counter()
    for i, x in enumerate(rows):
        while x:
            p = x.bit_length() - 1
            pivot = pivots.setdefault(p, x)
            masks[p] |= 1 << i
            x ^= pivot
    return [(masks[p], v) for p, v in pivots.items()]


def parity(table, mask):
    return (table & mask).bit_count() & 1


def face(s):
    return sum(1 << x for x in subsets(s))


def translations(table, shifts):
    return [sum(((table >> (i ^ j)) & 1) << j for j in shifts) for i in shifts]


def exhaust():
    # Pack truth tables and translation rows as integers. A difference
    # is the sum over a two-point fiber, replicated at both points.
    points = range(16)
    faces = [face(s) for s in points]
    stats = Counter()
    for table in range(1 << 16):
        tr = translations(table, points)
        rank = len(factor(tr))
        anf = [parity(table, f) for f in faces]
        if any(anf[i] for i in (15, 14, 13, 11, 7)):
            assert rank >= 8
            stats["moment_hits"] += 1
        if anf[15]:
            assert rank == 16
        for t in (0, 1, 5, 7, 15):
            agg = [parity(table >> x, faces[t]) if not x & t else 0 for x in points]
            free = [x for x in points if not x & t]
            packed = sum(agg[x] << x for x in free)
            r = len(factor(translations(packed, free)))
            assert (r << t.bit_count()) <= rank
            rows = []
            for a in range(4):
                if a & t:
                    continue
                row = 0
                for j in range(4):
                    b = j << 2
                    if b & t:
                        continue
                    val = parity(packed, faces[a | b])
                    assert val == anf[t | a | b]
                    row |= val << j
                    stats["face_entries"] += 1
                rows.append(row)
            assert len(factor(rows)) <= r
            stats["cores"] += 1
    return dict(stats, tables=1 << 16)


def catalog(masks, cores):
    return {t: frozenset(x for x in masks if x & t == t) for t in cores}


def cover(domain, options):
    # An option (price for h, family, capacity) can take any h fresh
    # members up to capacity. Its cost per member decreases with h.
    remaining = set(domain)
    groups = []
    while remaining:
        proposals = []
        for key, (base, rate, family, capacity) in options.items():
            take = sorted(remaining & family)[:capacity]
            if take:
                cost = base + rate * len(take)
                proposals.append((Fraction(cost, len(take)), key, take, cost))
        _, key, take, cost = min(proposals)
        groups.append((key, take, cost))
        remaining.difference_update(take)
    return groups


def check_cover():
    # Three masks of weight two per side. Each belongs to two possible
    # singleton cores. Enumerate all coefficient matrices and compare
    # against the best independent (not adaptive) assignment of masks.
    masks = (3, 5, 6)
    cat = catalog(masks, (1, 2, 4))
    assignments = list(product(*[[t for t in cat if t & a] for a in masks]))
    stats = Counter()
    for seed in range(512):
        def coeff(a, b):
            return (seed >> (3 * masks.index(a) + masks.index(b))) & 1

        def decompose(xs, ys):
            rows = [sum(coeff(x, y) << j for j, y in enumerate(ys)) for x in xs]
            return factor(rows)

        ranks = {(a, b): len(decompose(sorted(xs), sorted(ys)))
                 for a, xs in cat.items() for b, ys in cat.items()}
        plans = {}
        outer = {}
        for a, xs in cat.items():
            for s in range(1, len(xs) + 1):
                inner = {b: (s*ranks[a, b], ranks[a, b], ys, len(ys))
                         for b, ys in cat.items()}
                plans[a, s] = cover(masks, inner)
                price = sum(p for _, _, p in plans[a, s])
                outer[a, s] = (price, 0, xs, s)
        groups = cover(masks, outer)
        paid = sum(p for _, _, p in groups)
        best = min(sum((left.count(a)+right.count(b))*ranks[a, b]
                       for a in set(left) for b in set(right))
                   for left, right in product(assignments, repeat=2))
        assert 36 * paid <= 121 * best  # harmonic(3)^2
        formulas = []
        real_cost = 0
        for key, xs, _ in groups:
            for _, ys, _ in plans[key]:
                for u, v in decompose(xs, ys):
                    formulas.append(([xs[i] for i in bits(u)], [ys[j] for j in bits(v)]))
                    real_cost += len(xs) + len(ys)
        assert real_cost <= paid
        for x, y in product(range(8), repeat=2):
            value = sum(sum(a & x == a for a in left) * sum(b & y == b for b in right)
                        for left, right in formulas) % 2
            direct = sum(coeff(a, b) for a, b in product(masks, repeat=2)
                         if a & x == a and b & y == b) % 2
            assert value == direct
            stats["formula_values"] += 1
        stats["matrices"] += 1
    return stats


def check_scaling():
    # GF(4) = F2[t]/(t^2+t+1), lambda is the constant coefficient.
    # Average the signed score of a field approximation over all scales.
    comparisons = 0
    for a, b in product(range(4), repeat=2):
        score = sum((-1)**parity(a ^ b, scale) for scale in range(4))
        assert score == 4 * (a == b)
        comparisons += 1
    return comparisons


def check_exponents():
    # Raise entropy comparisons to base 2 at scale 300.
    common = 3**300 * 100**100
    assert common * 47**47 < 2**(200+144) * 147**147
    assert common * 53**53 > 2**(200+133) * 153**153
    assert 2**(200-33) * 53**53 * 147**147 > 200**200
    return 3


if __name__ == "__main__":
    print(json.dumps({"rank": exhaust(), "cover": check_cover(),
                      "entropy_inequalities": check_exponents(),
                      "field_pairs": check_scaling()}, indent=2, sort_keys=True))
