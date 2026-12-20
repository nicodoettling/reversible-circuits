"""Q42: small exact subspace and reversible labeling checks, no randomness."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json


def extend(span, x):
    return span | frozenset(y ^ x for y in span)


def all_spaces(d, k):
    spaces = {frozenset({0})}
    for _ in range(k):
        spaces = {extend(h, x) for h in spaces for x in range(1 << d) if x not in h}
    return spaces


def listed(t, d, k, p, cap):
    result = set()
    for shifts in product(sorted(t), repeat=p-1):
        pool = {x for x in t if all((x ^ a) in t for a in shifts)}
        if len(pool) < 1 << k:
            continue
        for pivots in combinations(range(d), k):
            mask = sum(1 << i for i in pivots)
            by_key = {}
            for x in pool:
                by_key.setdefault(x & mask, []).append(x)
            if len(by_key) != 1 << k:
                continue
            basis, span, cost = [], frozenset({0}), 1
            for y in sorted(by_key, key=lambda a: (len(by_key[a]), a)):
                if y not in span:
                    span = extend(span, y)
                    basis.append(by_key[y])
                    cost *= len(by_key[y])
            assert len(basis) == k
            if cost > cap:
                continue
            for lifts in product(*basis):
                h = frozenset({0})
                for x in lifts:
                    h = extend(h, x)
                if h <= t:
                    result.add(h)
    return result


def moment(t, h, p):
    counts = Counter(min(x ^ y for y in h) for x in t)
    return sum(Fraction(c, len(h)) ** p for c in counts.values())


def dot(a, b):
    return (a & b).bit_count() & 1


def labeling(rows, d, spaces):
    balanced = {0} | {a for a in range(1 << d)
                      if 2 * sum(dot(a, x) for x in rows) == len(rows)}
    gaps = set(range(1 << d)) - {x ^ y for x, y in combinations(rows, 2)}
    for h in spaces:
        kernel = {a for a in range(1 << d) if not any(dot(a, b) for b in h)}
        injective = len({tuple(dot(a, x) for a in h) for x in rows}) == len(rows)
        assert injective == (h <= balanced) == (kernel <= gaps)
    return balanced, gaps


def check():
    out = Counter()
    for d in range(4):
        for k in range(d+1):
            spaces = all_spaces(d, k)
            for pattern in range(1 << ((1 << d)-1)):
                t = {0} | {i+1 for i in range((1 << d)-1) if pattern >> i & 1}
                truth = {h for h in spaces if h <= t}
                for p, cap in product((1, 2), (1, 2, 4, 8, 16, 512)):
                    actual = listed(t, d, k, p, cap)
                    assert actual <= truth
                    for h in truth:
                        if (2 * moment(t, h, p)) ** k <= cap:
                            assert h in actual
                            out["guaranteed_inclusions"] += 1
                    if cap == 512:
                        assert actual == truth
                    out["list_runs"] += 1
    for d in range(4):
        for n in range(d+1):
            spaces = all_spaces(d, n)
            for rows in combinations(range(1 << d), 1 << n):
                labeling(rows, d, spaces)
                out["row_sets"] += 1
                out["frame_checks"] += len(spaces)

    # Product in F_4 = F_2[z]/(z^2+z+1) in little-endian bit order.
    def field_mul(a, b):
        value = (a if b & 1 else 0) ^ (a << 1 if b & 2 else 0)
        return value ^ (7 if value & 4 else 0)

    rows = [a + 4*b + 16*field_mul(a, b) for a, b in product(range(4), repeat=2)]
    balanced, gaps = labeling(rows, 6, all_spaces(6, 4))
    assert balanced == set(range(16))
    assert gaps == {0, 16, 32, 48}
    out["field_product_masks"] = len(balanced)
    out["field_product_gaps"] = len(gaps)

    # Four spurious lifts per pattern, in 32 distinct nonzero cosets.
    h = frozenset(range(8))
    t = h | {x + 8*(1+4*x+j) for x in h for j in range(4)}
    assert moment(t, h, 1) == 5 and moment(t, h, 2) == Fraction(3, 2)
    for p in (1, 2):
        hit = h in listed(t, 9, 3, p, 32)
        assert hit == (p == 2)
        out["p%d_target_listed" % p] = hit
    return dict(out)


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True, indent=2))
