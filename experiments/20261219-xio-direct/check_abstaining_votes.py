"""Q70: exact rounding, sparse parity and capped-update arithmetic."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
import json


@cache
def rounds(b):
    # Numerators in quarters with integral total mass.
    live = [i for i, t in enumerate(b) if 0 < t < 4]
    if not live:
        return {b: F(1)}
    i, j = live[:2]
    first = max(0, b[i] + b[j] - 4)
    last = min(4, b[i] + b[j])
    p = F(b[i] - first, last - first)
    out = defaultdict(F)
    for end, mass in [(first, 1 - p), (last, p)]:
        row = list(b)
        row[i], row[j] = end, b[j] + b[i] - end
        for t, w in rounds(tuple(row)).items():
            out[t] += mass * w
    return dict(out)


def mgfs():
    cases = 0
    for b in product(range(5), repeat=4):
        if sum(b) != 8:
            continue
        law = rounds(b)
        assert all(sum(v) == 8 and all(t in (0, 4) for t in v) for v in law)
        assert sum(law.values()) == 1
        for i in range(4):
            assert sum(v[i] * w for v, w in law.items()) == b[i]
        for mask in range(16):
            indices = [i for i in range(4) if (mask >> i) & 1]
            for z in (F(1, 3), F(3)):
                value = sum(w * z ** sum(v[i] // 4 for i in indices) for v, w in law.items())
                bound = F(1)
                for i in indices:
                    bound *= 1 + F(b[i], 4) * (z - 1)
                assert value <= bound
                cases += 1
    return cases


def parity():
    masks = 0
    for b in (1, 2, 4, 8, 16):
        p = F(1, 4 * b)
        prev = None
        for m in range(b + 1):
            count = 0
            for row in range(1 << m):
                k = row.bit_count()
                if k % 2:
                    count += (4 * b - 1) ** (m - k)
                masks += 1
            mean = F(count, (4 * b) ** m)
            assert mean == (1 - (1 - 2 * p) ** m) / 2
            if prev is not None:
                assert mean - prev >= F(1, 8 * b)
            prev = mean
    return masks


def updates():
    cases = 0
    for w in product(range(1, 5), repeat=4):
        if sum(w) != 8:
            continue
        for g in product((-1, 0, 1), repeat=4):
            u = [x * (8 - y) for x, y in zip(w, g)]
            free = set(range(4))
            while True:
                den = 2 * sum(u[i] for i in free)
                left = 2 - (4 - len(free))
                high = {i for i in free if 2 * left * u[i] > den}
                if not high:
                    break
                free -= high
            actual = [F(left * x, den) if i in free else F(1, 2) for i, x in enumerate(u)]
            assert sum(actual) == 1 and 0 < min(actual) <= max(actual) <= F(1, 2)
            ratios = [a / x for a, x in zip(actual, u)]
            assert all(ratios[j] <= ratios[i] == F(left, den)
                       for i in free for j in range(4))
            cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps(dict(subset_moments=mgfs(), parity_masks=parity(),
                          capped_updates=updates()), sort_keys=True, indent=2))
