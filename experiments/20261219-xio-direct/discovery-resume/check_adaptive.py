"""Exact finite checks for adaptive continuation bounds and complement laws."""

import json
from collections import Counter
from fractions import Fraction as F
from itertools import permutations


def product(p, q):
    return tuple(q[z] for z in p)


def odd(q):
    return sum(a > b for i, a in enumerate(q) for b in q[i+1:]) % 2


def inverse(q):
    return tuple(q.index(y) for y in range(len(q)))


def rotate(x, offset, u):
    mask = (1 << u) - 1
    i = offset % u
    return ((x << i) & mask) | (x >> (u-i))


def turn(x, offset, u):
    mask = (1 << u) - 1
    for i in range(u):
        if offset >> i & 1:
            x = rotate(x, -i, u)
            for bit in reversed(range(u)):
                if (x + 1) % (1 << bit) == 0:
                    x ^= 1 << bit
            if x < 2:
                x ^= 1
            x = rotate(x, i, u)
    assert x <= mask
    return x


def even_extension(target, n):
    domain = range(len(target))
    rest = sorted(set(target) - set(domain))
    q = list(range(n))
    q[:len(target)] = target
    for x, y in zip(rest, sorted(set(domain) - set(target))):
        q[x] = y
    if odd(q):
        a, b = sorted(set(range(n)) - set(target) - set(domain))[:2]
        q[a], q[b] = q[b], q[a]
    assert sorted(q) == list(range(n)) and not odd(q)
    return tuple(q)


def overlay(out):
    for u in range(2, 9):
        k = (1 << u) - 1
        for offset in range(k):
            for x in range(k+1):
                expected = 0 if not x else 1 + (x-1+offset) % k
                assert turn(x, offset, u) == expected
                out["shift_calls"] += 1
    for u, m in ((2, 4), (3, 4), (2, 8)):
        n = m << u
        raw = []
        for offset in range((1 << u)-1):
            for shift in range(m):
                q = tuple(turn(x//m, offset, u)*m + (x%m ^ shift) if x >= m else x
                          for x in range(n))
                assert not odd(q)
                raw.append(q)
        for a in range(n):
            # Vary overlap with the aligned block. Include a transposed target.
            xs = tuple((a+(2*a+1)*i) % n for i in range(m))
            ys = tuple((3*a+(2*a+3)*i) % n for i in reversed(range(m)))
            left = inverse(even_extension(xs, n))
            right = even_extension(ys, n)
            paths = [product(product(left, q), right) for q in raw]
            for x in range(n):
                hits = Counter(q[x] for q in paths)
                if x in xs:
                    assert hits == {ys[xs.index(x)]: n-m}
                else:
                    assert hits == {y: 1 for y in set(range(n)) - set(ys)}
                out["overlay_rows"] += 1


def cuts(out):
    # Exact finite outer test over permutations satisfying the prior cuts.
    # It is valid but tighter than testing only linear inequalities on a
    # fractional matrix. This is not the asymptotic weak feasibility solver.
    e = tuple(range(4))
    gates = [e, (1, 0, 3, 2), (2, 3, 0, 1), (0, 1, 3, 2), (0, 3, 2, 1)]
    perms = list(permutations(e))
    T = 5
    actual = [{e}]
    for _ in range(T):
        actual.append({product(g, q) for q in actual[-1] for g in gates})
    assert actual[-1] == set(perms)
    for target in perms:
        for scale in (3, 4, 8):
            for weights in ((1, 1, 1, 1), (5, 3, 2, 1)):
                def value(q):
                    return F(sum(a for a, x, y in zip(weights, q, target) if x == y),
                             sum(weights))
                bounds = [[] for _ in range(T+1)]
                levels = [F(2*T+i, T*scale) for i in range(T+1)]

                def walk(u, t):
                    if not t:
                        return u if value(u) >= levels[0] else None
                    x = next((q for q in perms if value(product(u, q)) >= levels[t]
                              and all(value(product(v, q)) <= levels[t-1]
                                      for v in bounds[t])), None)
                    if x is None:
                        assert all(value(product(u, q)) < levels[t] for q in actual[t])
                        out["reused_bounds"] += 1
                        return None
                    for g in gates:
                        hit = walk(product(u, g), t-1)
                        if hit is not None:
                            return hit
                    assert all(value(product(u, q)) <= levels[t-1] for q in actual[t])
                    assert x not in actual[t]
                    out["fresh_bounds"] += 1
                    bounds[t].append(u)
                    return None

                hit = walk(e, T)
                assert hit in actual[T] and value(hit) >= levels[0]
                out["price_paths"] += 1


if __name__ == "__main__":
    counts = Counter()
    overlay(counts)
    cuts(counts)
    print(json.dumps(counts, sort_keys=True, indent=2))
