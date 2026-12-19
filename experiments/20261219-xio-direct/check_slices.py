"""Exhaustive conditional rank calculation for sliced-graphs.md."""

from collections import Counter
from fractions import Fraction
from itertools import permutations
import json


def span(rows):
    space = {0}
    for v in rows:
        space.update([x ^ v for x in space])
    return frozenset(space)


def dim(space):
    assert len(space).bit_count() == 1
    return len(space).bit_length() - 1


def selected(rows, mask):
    return span(v for i, v in enumerate(rows) if mask >> i & 1)


def probability(n, fixed, mask, target):
    u = span(fixed)
    u0 = selected(fixed, mask)
    if not (target & u) <= u0:
        return Fraction(0)
    v = dim(target) - dim(target & u)
    w = mask.bit_count() - dim(u0)
    if w < v:
        return Fraction(0)
    p = Fraction(1, 1 << (v * (dim(u) - dim(u0))))
    for j in range(v):
        p *= Fraction((1 << w) - (1 << j), (1 << (n - dim(u))) - (1 << j))
    return p


def check(n):
    bases = [b for b in permutations(range(1, 1 << n), n) if dim(span(b)) == n]
    targets = {span(b[:r]) for b in bases for r in range(n + 1)}
    totals = Counter()
    hits = Counter()
    for b in bases:
        for mask in range(1 << n):
            space = selected(b, mask)
            for r in range(n + 1):
                prefix = b[:r]
                totals[prefix, mask] += 1
                for target in targets:
                    if target <= space:
                        hits[prefix, mask, target] += 1
    counts = Counter()
    for (prefix, mask), denominator in totals.items():
        for target in targets:
            p = probability(n, prefix, mask, target)
            assert p == Fraction(hits[prefix, mask, target], denominator)
            counts["zero" if not p else "one" if p == 1 else "between"] += 1
    return dict(n=n, bases=len(bases), spaces=len(targets),
                comparisons=counts.total(), cases=dict(counts))


if __name__ == "__main__":
    print(json.dumps([check(n) for n in range(4)], sort_keys=True, indent=2))
