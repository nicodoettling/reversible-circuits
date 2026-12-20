"""Finite incidence, simulation context and price checks for Q79."""

from collections import Counter
from itertools import combinations, product
import json
from math import ceil, isqrt


def rectangle(r):
    a = isqrt(r - 1) + 1
    b = (r - 1) // a + 1
    slots = [divmod(i, b) for i in range(r)]
    changes = 0
    for target in slots:
        pending = set()
        for ij in slots:
            if ij == target:
                continue
            if ij[0] == target[0]:
                assert ij[1] != target[1]
                pending.add(ij)
                end = 1
            else:
                end = 0
            assert ij[end] != target[end]
        assert len(pending) <= b - 1
        changes += len(pending)
    return changes


def check_code(q, d, t):
    l = d - t + 1
    default = tuple(range(t))
    subsets = list(combinations(range(d), t))
    slots = [
        tuple(sum(a * x**i for i, a in enumerate(f)) % q for x in range(d))
        for f in product(range(q), repeat=l)
    ]
    assert len(set(slots)) == len(slots) == q**l
    for axis in range(d):
        assert set(Counter(w[axis] for w in slots).values()) == {q**(l - 1)}
    # All incidences are translation invariant in the coefficients.
    target = slots[0]
    changes = 0
    max_agreement = 0
    for word in slots[1:]:
        omitted = tuple(j for j in range(d) if word[j] == target[j])
        assert len(omitted) <= d - t
        max_agreement = max(max_agreement, len(omitted))
        use = next(s for s in subsets if all(j not in omitted for j in s))
        assert not set(use).intersection(omitted)
        changes += use != default
        if use != default:
            assert set(default).intersection(omitted)
    assert changes <= t * q**(l - 1)
    assert max_agreement == d - t
    return len(slots) - 1, changes


def costs():
    n = 0
    for b in range(8, 151):
        for log_r in range(1, b + 1):
            a = 1 << (log_r // 2)
            r = 1 << log_r
            c = r // a
            assert a * c == r and c in (a, 2 * a)
            assert (a + c)**2 <= 5 * r
            for log_options in range(ceil(log_r / 2)):
                assert 2 * log_options < log_r
                count = (a + c) * (1 << log_options)
                assert count**2 <= 5 * r * (1 << (2 * log_options))
                n += 1
    return n


if __name__ == "__main__":
    pairs = changes = 0
    for q in (2, 3, 5, 7):
        for d in range(2, min(q, 5) + 1):
            for t in range(1, d):
                total, changed = check_code(q, d, t)
                pairs += total
                changes += changed
    print(json.dumps({"rectangle_switches": sum(rectangle(r) for r in range(1, 150)),
                      "code_differences": pairs, "code_switches": changes,
                      "price_bounds": costs()}, indent=2, sort_keys=True))
