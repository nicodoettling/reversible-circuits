"""Exact finite checks for Q163. Deterministic abstract scores only."""

import json
from fractions import Fraction
from itertools import product


def mean(values):
    return Fraction(sum(values), len(values))


def norm2(values):
    return mean([x*x for x in values])


def check_positions(values):
    # Two iid blocks, a binary alphabet and a fixed address. Values
    # already include the correct label. Condition on either block.
    a, b, c, d = values
    estimates = [mean([a, b, a, c]), mean([c, d, b, d])]
    baseline = mean(values)
    assert mean(estimates) == baseline
    assert 2 * (norm2(estimates)-baseline**2) <= norm2(values)-baseline**2


def score_tables():
    yield from product((-64, -8, -1, 0, 1, 8, 64), repeat=4)
    for copies in (128, 512, 2048):
        for outlier in (16, 32, 64, 128):
            yield (1,) * copies + (outlier,)


def check_clipping():
    count = clipped = 0
    for v in score_tables():
        if len(v) == 4:
            check_positions(v)
        mu, s = mean(v), norm2(v)
        if mu <= 0:
            continue
        count += 1
        h = 1
        while h < 4*s/mu:
            h *= 2
        assert h <= 8*s/mu
        z = [min(h, max(-h, x)) for x in v]
        clipped += tuple(z) != v
        assert mean(z) >= 3*mu/4
        assert norm2(z) <= s
        assert norm2([x*x for x in z]) <= h*h*s
        if len(z) == 4:
            check_positions(z)
            check_positions([x*x for x in z])
    assert clipped > 0
    return count, clipped


def check_partitions():
    count = 0
    for y in product((-1, 1), repeat=5):
        for cells in product(range(3), repeat=len(y)):
            sizes = [cells.count(i) for i in range(3)]
            totals = [sum(v for v, c in zip(y, cells) if c == i) for i in range(3)]
            coeffs = [Fraction(t, w) if w else 0 for t, w in zip(totals, sizes)]
            p = [coeffs[c] for c in cells]
            energy = sum(Fraction(t*t, w) for t, w in zip(totals, sizes) if w) / len(y)
            assert mean([v*z for v, z in zip(y, p)]) == norm2(p) == energy
            count += 1
    return count


if __name__ == "__main__":
    positive, altered = check_clipping()
    assert 1024*257*16 < 2**24
    print(json.dumps({
        "two_block_score_tables": 7**4,
        "additional_outlier_laws": 12,
        "positive_mean": positive,
        "changed_by_clipping": altered,
        "partition_projections": check_partitions(),
    }, indent=2))
