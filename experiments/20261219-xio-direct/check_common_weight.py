"""Exact finite checks of Q204; the illustrative replies know the truth."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from json import dumps
from math import comb, factorial

M = 8
LABELS = range(M)
Q = 2


def sign(u, z):
    return 1 - 2 * ((u & z).bit_count() & 1)


def check_moment():
    # A nonuniform row law and overlapping two-element rival sets.
    rows = [(1, (0, 1)), (2, (1, 3)), (3, (4, 5)), (1, (2, 6)), (1, (5, 7))]
    mass = sum(a for a, _ in rows)
    signs = list(product((1, -1), repeat=M))
    balanced = {b for b in signs if sum(b) == 0}
    assert len(balanced) == comb(M, M // 2)
    for u in range(1, M):
        histogram = Counter(tuple(sign(u, z) for z in f) for f in permutations(LABELS))
        assert set(histogram) == balanced
        assert set(histogram.values()) == {factorial(M // 2) ** 2}
    power = {}
    for b in signs:
        z = sum(F(a * (b[i] + b[j]) ** 2, 4 * mass) for a, (i, j) in rows)
        w = sum(F(a * b[i] * b[j], 2 * mass) for a, (i, j) in rows)
        assert z == F(1, Q) + w
        power[b] = w ** 12
    # Group ordered edge products by their odd endpoints for an independent sum.
    p = {0: F(1)}
    for _ in range(12):
        out = Counter()
        for odd, v in p.items():
            for a, (i, j) in rows:
                out[odd ^ (1 << i) ^ (1 << j)] += v * F(a, 2 * mass)
        p = out
    fair = sum(power.values()) / len(signs)
    conditioned = sum(power[b] for b in balanced) / len(balanced)
    assert fair == p[0] and conditioned <= (M + 1) * fair
    return dict(fair=str(fair), balanced=str(conditioned), sign_strings=len(balanced))


def check_shears():
    # Project to three distinct labels. Enumerate every 1+2 bit shear.
    states = list(permutations(LABELS, 3))
    steps = []
    for side in (0, 1):
        maps = list(product(range(2 if side == 0 else 4), repeat=4 if side == 0 else 2))
        kernel = {}
        for state in states:
            if side == 0:
                row = [tuple(z ^ (f[z % 4] << 2) for z in state) for f in maps]
            else:
                row = [tuple(z ^ f[z >> 2] for z in state) for f in maps]
            assert all(len(set(t)) == 3 for t in row)
            kernel[state] = Counter(row)
        assert all(sum(row[t] for row in kernel.values()) == len(maps) for t in states)
        steps.append((kernel, len(maps)))
    # Start with a collision of second halves, not an iid tuple.
    dist = {(0, 4, 5): 1}
    den = 1
    distances = []
    for _ in range(16):
        for kernel, factor in (steps[0], steps[1], steps[0]):
            nxt = Counter()
            for s, weight in dist.items():
                for t, count in kernel[s].items():
                    nxt[t] += weight * count
            dist = nxt
            den *= factor
            assert sum(dist.values()) == den
        size = len(states)
        distances.append(F(sum(abs(dist[s] * size - den) for s in states), 2 * size * den))
    assert all(a >= b for a, b in zip(distances, distances[1:]))
    assert distances[-1] < F(1, M ** 5)
    return dict(states=size, tv_1=str(distances[0]), tv_16=str(distances[-1]))


def chart_family():
    # Identify charts with the same seven cuts, ignoring orientation.
    seen = set()
    for perm in permutations(range(1, M)):
        cuts = tuple(tuple(sign(u, z) for z in (0,) + perm) for u in range(1, M))
        key = tuple(sorted(cuts))
        if key not in seen:
            seen.add(key)
            yield cuts


CHARTS = list(chart_family())


def check_experts(skew, adaptive, q):
    # Scaled example, not the asymptotic thresholds. Each y has two preimages.
    truth = [(3 * x + 1) % M for x in range(16)]
    weights = {(x, s): 1 for x, y in enumerate(truth)
               for s in combinations([z for z in LABELS if z != y], q)}
    if skew:
        weights = {(x, s): (10000 if x == 0 else 100 if 6 in s else w)
                   for (x, s), w in weights.items()}
    discarded, banned = set(), set()
    scores = [[0] * M for _ in truth]
    replies = []
    chosen = set()
    initial = sum(weights.values())
    for _ in range(32):
        while True:
            total = sum(weights.values())
            assert total
            v, p = Counter(), Counter()
            for (x, s), w in weights.items():
                v[x] += w
                for z in s:
                    p[z] += w
            x = max(v, key=v.get)
            z = max(p, key=p.get)
            if 4 * v[x] > total:
                discarded.add(x)
                weights = {k: w for k, w in weights.items() if k[0] != x}
            elif (5 if q == 4 else 3) * p[z] > q * total:
                banned.add(z)
                weights = {(i, s): w for (i, s), w in weights.items()
                           if z not in s and truth[i] != z}
            else:
                break
        c = Counter()
        for (_, s), weight in weights.items():
            for pair in combinations(s, 2):
                c[pair] += weight

        def potential(chart):
            # W_u times q^2 * total / 2 is the signed sum over pairs.
            return sum(sum(value * b[i] * b[j] for (i, j), value in c.items()) ** 12
                       for b in chart)

        chart = min(CHARTS, key=potential) if adaptive else CHARTS[0]
        chosen.add(chart)
        # Choose the least favorable mask for the mean gain. For each mask,
        # inject an error on one row of smallest mass rather than perfect votes.
        worst = None
        for u, b in enumerate(chart, 1):
            h = [b[y] for y in truth]
            h[min(v, key=v.get)] *= -1
            scaled = {(x, s): h[x] * (q * b[truth[x]] - sum(b[z] for z in s))
                  for x, s in weights}
            gain = sum(weights[k] * g for k, g in scaled.items())
            if worst is None or gain < worst[0]:
                worst = (gain, u, b, h, scaled)
        gain, u, b, h, scaled = worst
        replies.append(u)
        assert gain > 0
        # eta=1/4, clearing the common denominator 8q at each step.
        weights = {k: w * (8 * q - scaled[k]) for k, w in weights.items()}
        assert sum(weights.values()) == 8 * q * total - gain
        for x, row in enumerate(scores):
            for z in LABELS:
                row[z] += h[x] * b[z]
    assert sum(weights.values()) < initial * (8 * q) ** len(replies)
    covered = strict = 0
    for x, row in enumerate(scores):
        y = truth[x]
        if x in discarded or y in banned:
            continue
        remaining = sorted(set(LABELS) - banned, key=lambda z: (-row[z], z))
        max_sum = max(sum(row[z] for z in s) for s in combinations(
            [z for z in remaining if z != y], q))
        strict += int(q * row[y] > max_sum)
        if q == 4:
            assert q * row[y] > max_sum
            assert y in remaining[:q]
        covered += int(y in remaining[:q])
    if skew:
        assert discarded and banned
    return dict(discarded=sorted(discarded), banned=sorted(banned),
                covered=covered, strict=strict, masks=sorted(set(replies)), charts=len(chosen))


def check_ties():
    cases = 0
    for row in product((-1, 0, 1), repeat=5):
        ranks = sorted(range(5), key=lambda z: (-row[z], z))
        for y in range(5):
            others = [z for z in range(5) if z != y]
            best = max(sum(row[z] for z in s) for s in combinations(others, Q))
            if Q * row[y] > best:
                assert y in ranks[:Q]
            cases += 1
    return cases


if __name__ == "__main__":
    print(dumps(dict(moment=check_moment(), shears=check_shears(),
                     chart_count=len(CHARTS), fixed_q2=check_experts(False, False, 2),
                     adaptive_q2=check_experts(False, True, 2),
                     unit_q4=check_experts(False, True, 4), skew_q4=check_experts(True, True, 4),
                     tie_cases=check_ties()), sort_keys=True, indent=2))
