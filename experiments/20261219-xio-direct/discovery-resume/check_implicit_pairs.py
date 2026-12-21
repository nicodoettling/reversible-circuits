"""Small deterministic identities for the implicit-pairs notes."""

import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product


def image(x):
    # Swap low and fourth bits when the second bit is set.
    return x ^ (9 if x & 2 and (x ^ (x >> 3)) & 1 else 0)


def coarse(x, y):
    return (x >> 1) | ((y & 7) << 5) | ((y >> 4) << 8)


def record(x, y, t):
    """Pack all degree <=2 name monomials at this name into one integer."""
    w = coarse(x, y) | (t << 10)
    bits = [i for i in range(11) if w >> i & 1]
    tests = 1 | (w << 1)
    for i, j in combinations(bits, 2):
        tests |= 1 << (12 + 11 * i + j)
    a, d = x >> 4, y >> 4
    tag = (a & 1) + 2 * d
    keep = a < 2 and d < 2
    for step in range(4):
        if keep:
            address = (y & ((1 << step) - 1)) | ((x >> (step + 1) & 7) << step & 7)
            yield (step, address, tag), tests
            for side, z in enumerate([x, y]):
                if z >> step & 1:
                    yield (step, address, tag, side), tests
    for side, (z, slot) in enumerate([(x, d), (y, a)]):
        yield (4 + side, z), tests | ((slot + 4 * keep) << 140)


def stats(edges, late=frozenset()):
    out = defaultdict(int)
    for x, y in edges:
        for key, value in record(x, y, int((x, y) in late)):
            out[key] ^= value
    return {k: v for k, v in out.items() if v}


def cancel():
    xs = range(64)
    graph = [(x, image(x)) for x in xs]
    assert sorted(y for x, y in graph) == list(xs)
    groups = defaultdict(list)
    for e in graph:
        groups[coarse(*e)].append(e)
    assert max(map(len, groups.values())) == 2
    late = {s[-1] for s in groups.values() if len(s) == 2}
    actual = stats(graph)
    assert not stats(product(xs, repeat=2))
    changed = [(x, image(x ^ u) ^ v) for u, v in [(1, 0), (0, 8), (1, 8)] for x in xs]
    assert stats(changed) == actual
    corrected = defaultdict(int, actual)
    for t in (0, 1):
        for x, y in late:
            for key, value in record(x, y, t):
                corrected[key] ^= value
    assert {k: v for k, v in corrected.items() if v} == stats(graph, late)
    # In each orientation, parity collapse the entire fiber, also for
    # dense nonfunctional arrays. Compare to the uncollapsed statistics.
    dense = [(x, y) for x, y in product(xs, repeat=2) if (x + 5*y) % 7 < 3]
    answers = stats(dense)
    for left in (True, False):
        counts = Counter((x, y & ~8) if left else (x & ~1, y) for x, y in dense)
        folded = stats(e for e, count in counts.items() if count & 1)
        for key in answers.keys() | folded.keys():
            if (key[0] in (0, 1, 4)) == left:
                assert folded.get(key, 0) == answers.get(key, 0)
    return dict(records=len(graph), late=len(late), shifted=len(changed),
                dense=len(dense), raw_nonzero_blocks=len(actual))


def simultaneous():
    # m=8, h=3, slot width two. Omit a[0], v[7]. Use degree-one tests.
    def word(x):
        return x ^ (129 if x & 8 and (x ^ (x >> 7)) & 1 else 0)

    def parities(graph):
        out = defaultdict(int)
        for x, y in graph:
            w = 1 | (x & ~1) | ((y & ~128) << 10)
            a, d = x >> 8, y >> 8
            keep = a < 2 and d < 2
            out[8, x] ^= w | ((d + 4*keep) << 20)
            out[9, y] ^= w | ((a + 4*keep) << 20)
            if keep:
                for i in range(8):
                    u = (y & ((1 << i)-1)) | ((x & 255) >> (i+1) << i)
                    out[i, u, a, d, x >> i & 1, y >> i & 1] ^= w
        return {k: v for k, v in out.items() if v}

    xs = range(1024)
    graph = [(x, word(x)) for x in xs]
    changed = [(x, word(x ^ (i << 1)) ^ (j << 5))
               for i, j in product(range(4), repeat=2) if i or j for x in xs]
    assert len(set(changed + graph)) == 16*len(graph)
    assert parities(graph) == parities(changed)
    return dict(words=15, shifted=len(changed), common_edges=0)


def injections():
    # n=6, m=4. Pack coordinates on each side as supplied, free, dummy.
    calls = 0
    for short in (0, 1, 1, 0):
        long = 3 - short
        xfree = 6 - long
        yfree = 5 - short
        completions = [set() for _ in range(8)]
        for p, q in product(range(1 << xfree), range(1 << yfree)):
            xs, ys = set(), set()
            for u in range(8):
                a, v = u >> short, u & ((1 << short) - 1)
                x, y = a | ((v ^ p) << long), v | ((a ^ q) << short)
                xs.add(x)
                ys.add(y)
                completions[u].add((x, y & 31))
                calls += 1
            assert len(xs) == len(ys) == 8
        assert all(len(s) == 256 for s in completions)
    return calls


def registers():
    labels = tuple(range(16))

    def cycle(i, j, k):
        c = list(labels)
        c[i], c[j], c[k] = j, k, i
        return tuple(c)

    def mul(*words):
        v = labels
        for a in reversed(words):
            v = tuple(a[t] for t in v)
        return v

    def inv(a):
        return tuple(a.index(t) for t in labels)

    def comm(a, b):
        return mul(a, b, inv(a), inv(b))

    tested = 0
    for p in permutations(range(4)):
        u = p + labels[4:]
        first = mul(u, cycle(0, 4, 5), inv(u))
        for mask in range(16):
            b = mul(*(cycle(i, 6 + 2*i, 7 + 2*i) for i in range(4) if mask >> i & 1))
            c = mul(inv(u), comm(first, b), u)
            answer = comm(inv(c), cycle(4, 14, 15))
            assert answer == (cycle(4, 0, 14) if mask >> p[0] & 1 else labels)
            tested += 1
    return tested


def distances(edges, weights):
    # Shortest paths on the two sheets, retaining the original edge indices.
    n = 2 * (1 + max(max(a, b) for a, b, _ in edges))
    inf = (n+1)*sum(weights)
    d = [[(0 if i == j else inf, ()) for i in range(n)] for j in range(n)]
    for k, (a, b, bit) in enumerate(edges):
        for t in (0, 1):
            i, j = 2*a + t, 2*b + (t ^ bit)
            d[i][j] = d[j][i] = min(d[i][j], (weights[k], (k,)))
    for z, i, j in product(range(n), repeat=3):
        if d[i][j][0] > d[i][z][0] + d[z][j][0]:
            d[i][j] = (d[i][z][0]+d[z][j][0], d[i][z][1]+d[z][j][1])
    return d


def repair():
    pairs = [(0, 2), (1, 2), (1, 3), (0, 3), (0, 2)]
    cases = Counter()
    for bits in product(range(2), repeat=len(pairs)):
        edges = [(a, b, bit) for (a, b), bit in zip(pairs, bits)]

        def loss(g):
            return sum(g[a] ^ g[b] ^ t for a, b, t in edges)

        optimum = min(map(loss, product(range(2), repeat=4)))
        w = [1] * len(pairs)
        best = None
        for _ in range(8*len(w)*(2*len(w)-1).bit_length()):
            d = distances(edges, w)
            lam, cycle = min(d[i][i+1] for i in range(0, 8, 2))
            if not cycle:
                assert optimum == 0
                break
            assert len(set(cycle)) == len(cycle)
            ratio = Fraction(sum(w), lam)
            if best is None or ratio < best[0]:
                best = (ratio, d, lam)
            for i in cycle:
                w[i] *= 2
        if best is None:
            cases[(0, 0)] += 1
            continue
        ratio, d, lam = best
        assert ratio <= 2*optimum
        # Enumerate radii and orders directly to test the averaging inequality.
        upper = Fraction(lam, 3)
        endpoints = sorted({upper} | {t for row in d for t, _ in row if t < upper})
        mean = Fraction()
        least = len(pairs)
        for a, b in zip(endpoints, endpoints[1:]):
            for order in permutations(range(4)):
                g = [next(t for c in order for t in (0, 1) if d[i][2*c+t][0] <= a)
                     for i in range(0, 8, 2)]
                cost = loss(g)
                least = min(least, cost)
                mean += (b-a)*cost/(24*upper)
        assert optimum <= least <= mean <= 3*ratio*sum(Fraction(1,i) for i in range(1,5))
        cases[(optimum, least)] += 1
    return [[*k, v] for k, v in sorted(cases.items())]


if __name__ == "__main__":
    print(json.dumps(dict(cancellation=cancel(), simultaneous=simultaneous(),
                          injection_calls=injections(),
                          register_cases=registers(), repair=repair()), indent=2))
