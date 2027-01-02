"""Compare the two star formulas with exact counts by endpoint and used set."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
from math import comb, factorial

from check import cycles, report, swap

LIMIT = 16


@lru_cache(maxsize=None)
def full_support(parts):
    """Expand the formula using an ordinary polynomial through degree LIMIT."""
    n = sum(parts)
    if n == 1:
        return (1,) + (0,) * LIMIT
    polynomial = [Fraction(1)] + [Fraction(0)] * LIMIT
    for length in parts + (1,) * (n - 2):
        # s_length(x) has only odd powers.
        coefficients = {
            k: Fraction(length**k, 2**(k - 1) * factorial(k))
            for k in range(1, LIMIT + 1, 2)
        }
        polynomial = [
            sum((polynomial[t - k] * c for k, c in coefficients.items() if k <= t),
                Fraction(0))
            for t in range(LIMIT + 1)
        ]
    counts = [a * factorial(t) / factorial(n) for t, a in enumerate(polynomial)]
    assert all(c.denominator == 1 for c in counts)
    return tuple(map(int, counts))


def verify(n):
    center = n - 1
    all_leaves = (1 << center) - 1
    identity = tuple(range(n))
    types = {p: tuple(sorted(cycles(p))) for p in permutations(identity)}
    states = Counter({(identity, 0): 1})
    for t in range(LIMIT + 1):
        totals = Counter()
        for (p, mask), value in states.items():
            totals[p] += value
        assert sum(totals.values()) == center**t
        for p, parts in types.items():
            assert states[p, all_leaves] == full_support(parts)[t]
            # The fixed center, if present, must stay in the declared label set.
            leaves = sum(p[i] == i for i in range(center))
            expected = sum(comb(leaves, omit) * full_support(parts[omit:])[t]
                           for omit in range(leaves + 1))
            assert totals[p] == expected
        if t < LIMIT:
            next_states = Counter()
            for (p, mask), value in states.items():
                for leaf in range(center):
                    next_states[swap(p, (leaf, center)), mask | (1 << leaf)] += value
            states = next_states
    report(test="star", n=n, through=LIMIT, endpoints=len(types),
           comparisons=2 * len(types) * (LIMIT + 1))


if __name__ == "__main__":
    for size in range(1, 8):
        verify(size)
