"""Forward truth tables, conditional fibers and interval geometry."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import json

from check_all_arcs_cut import family, inv, mul, table


def layout(d):
    a, b, _, _, c, *e = family(1, d)
    return [c, a, b, *e, a, b]


def check_geometry(d):
    gates = layout(d)
    m = len(gates)
    n = 2 * d + 5
    eye = tuple(range(1 << n))
    masks = set()
    for i in range(1 << m):
        word = [g for j, g in enumerate(gates) if i >> j & 1]
        if table(n, word) == eye:
            masks.add(i)
    full = 7 | (3 << (m - 2))
    short = 2 | (1 << (m - 2))
    assert {u for u in masks if u & 1} == {full}
    assert short in masks and len(masks) == 4
    spans = []
    for u in masks - {full}:
        diff = u ^ full
        spans.append(diff.bit_length() - (diff & -diff).bit_length() + 1)
    assert min(spans) == d * d + 4
    assert min((u ^ full).bit_count() for u in masks - {full}) == 3
    # Resample the first m-1 positions of J4 after a two-pin redraw.
    # The last B survives. Counts of each valid J4 mask are equal.
    to_full = []
    for c in range(2):
        source = [v for v in masks if v & 1 == c]
        prob = Fraction(0)
        for u in source:
            dest = [w for w in masks if (u ^ w) >> (m - 1) == 0]
            prob += Fraction(int(full in dest), len(dest) * len(source))
        to_full.append(prob)
    assert to_full == [Fraction(1, 6), Fraction(1, 2)]
    return {"d": d, "masks": 1 << m, "identity_masks": len(masks),
            "to_full_from_pins": list(map(str, to_full)),
            "min_interval_leaving_full": min(spans)}


def whole_line():
    # The d=1 boundary checks the algebra only. Join exact permutation
    # tables of the two halves; no algebraic characterization is assumed.
    gates = layout(1)
    n, m = 7, len(gates)
    eye = tuple(range(1 << n))
    t = tuple((x & ~7) | (1, 0, 2, 4, 3, 5, 6, 7)[x & 7] for x in eye)
    j = [table(n, [g for a, g in enumerate(gates) if mask >> a & 1])
         for mask in range(1 << m)]
    left, right = defaultdict(list), []
    for bit, mark in enumerate((eye, t)):
        for u, v in product(range(len(j)), repeat=2):
            half = mul(inv(j[u]), mul(mark, j[v]))
            left[mul(inv(half), t)].append((bit, u, v))
            right.append((half, bit, u, v))
    by_pins, triple, right_counts = Counter(), Counter(), Counter()
    seen = set()
    for half, f, u, v in right:
        for e, a, b in left[half]:
            assert e != f
            by_pins[f, v & 1] += 1
            if f:
                right_counts[v] += 1
                entry = tuple((i >> 3) & 1 for i in (a, b, u))
                assert sum(entry) % 2 == 0
                triple[v & 1, entry] += 1
            # Verify uniqueness of the free-bit parameterization for
            # both orientations. The four pivots have positions 0..3.
            key = (f, a >> 4, b, u, v) if f else (f, a, b >> 4, u, v)
            assert key not in seen
            seen.add(key)
    assert sorted(right_counts.values()) == [16384] * 4
    assert len(triple) == 8
    for (pin, _), size in triple.items():
        assert size * 4 == by_pins[1, pin]
    counts = [by_pins[f, c] for f, c in product(range(2), repeat=2)]
    assert counts == [32768, 32768, 49152, 16384]
    return {"L": 4 * m + 2, "assignments": len(seen),
            "counts_f_C4_00_01_10_11": counts,
            "right_per_mask": sorted(right_counts.values()),
            "right_conditional_triple_classes": len(triple)}


if __name__ == "__main__":
    print(json.dumps({"geometry": [check_geometry(d) for d in (1, 2)],
                      "boundary": whole_line()}, indent=2, sort_keys=True))
