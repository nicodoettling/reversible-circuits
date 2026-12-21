"""Exact small combinatorial and group identities used in Q137."""

import itertools
import json
from functools import lru_cache


def covers():
    # Three vertices on either shore. Use bits 3*i+j for edges.
    subsets = [tuple(i for i in range(3) if n >> i & 1) for n in range(8)]

    def rect(x, y):
        return sum(1 << (3 * i + j) for i in x for j in y)

    def cost(x, y):
        return len(x) + len(y)

    rectangles = [(s, t, rect(s, t)) for s in subsets[1:] for t in subsets[1:]]
    overlaps = 0
    ratio = (0, 1)
    for graph in range(512):
        legal = [(s, t, e) for s, t, e in rectangles if not e & ~graph]
        maximal = {(s, t) for s, t, e in legal
                   if not any(f != e and not e & ~f for _, _, f in legal)}
        found = set()
        for s in subsets:
            y = tuple(j for j in range(3) if not rect(s, [j]) & ~graph)
            x = tuple(i for i in range(3) if not rect([i], y) & ~graph)
            if x and y:
                found.add((x, y))
        assert found == maximal

        @lru_cache(None)
        def exact(remaining):
            if not remaining:
                return 0
            bit = remaining & -remaining
            return min(cost(x, y) + exact(remaining & ~e)
                       for x, y, e in legal if bit & e)

        left, charge, repeats = graph, 0, False
        while left:
            win, num, den = None, 0, 1
            for x, y in sorted(found):
                while x and y:
                    edges = rect(x, y)
                    m, t = (edges & left).bit_count(), cost(x, y)
                    if num * t < m * den:
                        win, num, den = edges, m, t
                    dx = [((rect([i], y) & left).bit_count(), 0, i) for i in x]
                    dy = [((rect(x, [j]) & left).bit_count(), 1, j) for j in y]
                    _, side, v = min(dx + dy)
                    if side:
                        y = tuple(j for j in y if j != v)
                    else:
                        x = tuple(i for i in x if i != v)
            assert win and num > 0
            assert all(2 * num * cost(x, y) >= den * (left & e).bit_count()
                       for x, y, e in legal)
            assert 2 * num * exact(graph) >= den * left.bit_count()
            repeats |= bool(win & ~left)
            left &= ~win
            charge += den
        overlaps += repeats
        if charge * ratio[1] > ratio[0] * exact(graph):
            ratio = charge, exact(graph)
    return {"graphs": 512, "overlapping_greedy": overlaps, "max_ratio": ratio}


def count_test(n):
    pmax = 2 * n + 2
    # Slot 0 is the outside point; 1..4 are fixed buffer helpers.
    identity = tuple(range(5 + 2 * (pmax - 1)))

    def cyc(*values):
        result = list(identity)
        for a, b in zip(values, values[1:] + values[:1]):
            result[a] = b
        return tuple(result)

    def inv(x):
        y = list(x)
        for i, a in enumerate(x):
            y[a] = i
        return tuple(y)

    def times(a, b):
        return tuple(a[j] for j in b)

    def conj(a, b):
        return times(times(a, b), inv(a))

    def comm(a, b):
        return times(conj(a, b), inv(b))

    def combine(values):
        if len(values) == 1:
            return values[0]
        mid = len(values) // 2
        a = combine(values[:mid])
        b = combine(values[mid:])
        both = comm(conj(cyc(3, 2), a), conj(cyc(1, 3, 4), b))
        return times(times(a, b), inv(both))

    expected = cyc(0, 1, 3)
    count = 0
    for c in range(2 ** n + 1):
        signals = []
        for p in range(2, pmax + 1):
            lists = [tuple(range(a, a + p - 1)) for a in (5, 5 + p - 1)]
            powers = []
            for slot in lists:
                step = identity
                for v in slot:
                    step = times(cyc(0, v), step)
                assert step == cyc(0, *slot)
                power = identity
                for _ in range(c % p):
                    power = times(step, power)
                powers.append(power)
            val = identity
            for t in range(1, p):
                a = conj(powers[0], cyc(lists[0][p - t - 1], 1, 2))
                b = conj(powers[1], cyc(lists[1][p - t - 1], 3, 4))
                hit = comm(a, b)
                assert hit == (expected if c % p == t else identity)
                val = times(hit, val)
                count += 1
            signals.append(val)
        assert combine(signals) == (expected if c else identity)
    return {"n": n, "counts": 2 ** n + 1, "residue_tests": count}


def layers():
    # |L|=|A|=|R|=2. Check symbolic local products, not asymptotic savings.
    perms = list(itertools.permutations(range(4)))
    keys = list(itertools.product(range(2), repeat=3))
    cases = 0
    outputs = set()
    for u1, v1, u2, v2 in itertools.product(perms, repeat=4):
        result = [-1] * 8
        x, y = {k: [] for k in keys}, {k: [] for k in keys}
        for z, r in itertools.product(range(4), range(2)):
            d, i = divmod(u1[z], 2)
            c, s = divmod(v1[2 * i + r], 2)
            u, e = divmod(u2[2 * d + c], 2)
            result[2 * z + r] = 4 * u + v2[2 * e + s]
        for z, c in itertools.product(range(4), range(2)):
            d, i = divmod(u1[z], 2)
            u, e = divmod(u2[2 * d + c], 2)
            x[i, c, e].append((z, u))
        for i, r, e in keys:
            c, s = divmod(v1[2 * i + r], 2)
            y[i, c, e].append((r, v2[2 * e + s]))
        assert sum(len(x[k]) + len(y[k]) for k in keys) == 16
        assert sum(len(x[k]) * len(y[k]) for k in keys) == 8
        assert sorted((2 * z + r, 4 * u + w)
                      for k in keys for z, u in x[k] for r, w in y[k]) == list(enumerate(result))
        outputs.add(tuple(result))
        cases += 1
    return {"factorizations": cases, "permutations": len(outputs)}


if __name__ == "__main__":
    print(json.dumps({"cover": covers(), "count": count_test(8), "layers": layers()},
                     sort_keys=True, indent=2))
