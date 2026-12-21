"""Finite deterministic checks of Q136's coordinate and rendering identities."""

import itertools
import json
from collections import Counter


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def mul(a, b):
    cols = list(zip(*b, strict=True))
    return [[dot(row, col) for col in cols] for row in a]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def add_multiple(a, i, j, t, q):
    a[i] = [(x + t * y) % q for x, y in zip(a[i], a[j], strict=True)]


def diagonal(lam, q):
    a = [row[:] for row in lam]
    n = len(a[0])
    c, inv = eye(n), eye(n)
    factors = []
    for k in range(min(len(a), n)):
        d, i, j = min(
            ((x & -x) or q, i, j)
            for i, row in enumerate(a) if i >= k
            for j, x in enumerate(row) if j >= k
        )
        if d == q:
            break
        factors.append(d)
        a[k], a[i] = a[i], a[k]
        for row in a + c:
            row[k], row[j] = row[j], row[k]
        inv[k], inv[j] = inv[j], inv[k]
        t = pow(a[k][k] // d, -1, q)
        a[k] = [t * x % q for x in a[k]]
        for i in range(k + 1, len(a)):
            add_multiple(a, i, k, -(a[i][k] // d), q)
        for j in range(k + 1, n):
            t = a[k][j] // d
            for row in a + c:
                row[j] = (row[j] - t * row[k]) % q
            add_multiple(inv, k, j, t, q)
    assert [[v % q for v in row] for row in mul(c, inv)] == eye(n)
    return c, factors, [[d * x % q for x in row] for d, row in zip(factors, inv)]


def pivot_rows(a, q):
    h = len(a[0])
    if not h:
        return [], []
    ids = list(range(len(a)))
    b = [row[:] for row in a]
    for j in range(h):
        i = next(i for i in range(j, len(a)) if b[i][j] % 2)
        b[j], b[i] = b[i], b[j]
        ids[j], ids[i] = ids[i], ids[j]
        for k in range(j + 1, len(a)):
            if b[k][j] % 2:
                add_multiple(b, k, j, 1, 2)
    ids = ids[:h]
    b = [a[i] + row for i, row in zip(ids, eye(h), strict=True)]
    for j in range(h):
        b[j] = [v * pow(b[j][j], -1, q) % q for v in b[j]]
        for i in range(h):
            if i != j:
                add_multiple(b, i, j, -b[i][j], q)
    assert [row[:h] for row in b] == eye(h)
    return ids, [row[h:] for row in b]


def check(lam, q, stats):
    n = len(lam[0])
    t = q ** 4
    c, ds, g = diagonal([[x % q for x in row] for row in lam], q)
    ac = mul(lam, c)
    assert all(v % d == 0 for row in ac for v, d in zip(row, ds))
    a = [[v // d for v, d in zip(row, ds)] for row in ac]
    ids, inv = pivot_rows(a, q)
    stats["matrices"] += 1
    stats["nonunit_pivot_matrices"] += any(d > 1 for d in ds)
    stats["zero_matrices"] += not ds
    stats["redundant_sources"] += len(ds) < n
    assert all(
        (dot(row, col) - val) % q == 0
        for row, old in zip(a, lam, strict=True)
        for col, val in zip(zip(*g), old)
    )
    for x in itertools.product(range(q), repeat=n):
        z = [dot(row, x) % q for row in g]
        y = [dot(lam[i], x) % q for i in ids]
        recovered = [dot(row, y) % q for row in inv]
        assert z == recovered
        temp = [val // d for val, d in zip(z, ds, strict=True)] + [0] * (n - len(ds))
        sec = [dot(row, temp) % q for row in c]
        assert [dot(row, sec) % q for row in g] == z
        assert all((dot(row, x) - dot(row, sec)) % q == 0 for row in lam)
        stats["section_changes"] += tuple(sec) != x
        stats["reconstructions"] += 1
        zcol = [dot(row, z) % t for row in a]
        stats["noncanonical_lifts"] += any(v >= q for v in zcol)
        # K = P A^tr = S A^tr - theta Z, also for signed A.
        theta = t // 3
        p = [(t - 17 * (j + 1)) % t for j in range(len(ds))]
        s = [(u + theta * v) % t for u, v in zip(p, z, strict=True)]
        for row, val in zip(a, zcol, strict=True):
            assert (dot(row, s) - theta * val - dot(row, p)) % t == 0

    for labels in itertools.product((0, 1, t // 2, t - 1), repeat=len(ds)):
        read = [0] * len(a)
        early = [0] * len(a)
        for d in sorted(set(ds)):
            vec = [sum(row[j] * labels[j] for j, b in enumerate(ds) if b == d)
                   % (t * q) for row in c]
            for m, row in enumerate(lam):
                val = dot(row, vec) % (t * q)
                assert val % d == 0
                read[m] += val // d
                early[m] += (val % t) // d
        assert [x % t for x in read] == [dot(row, labels) % t for row in a]
        stats["reader_vectors"] += 1
        stats["early_reduction_disagreements"] += any(
            (x - y) % t for x, y in zip(early, read, strict=True)
        )


def main():
    stats = Counter()
    for raw in itertools.product(range(4), repeat=4):
        check([list(raw[:2]), list(raw[2:])], 4, stats)
    check([[0, -6, 2], [4, 10, 0], [-4, 2, 4], [6, 7, -1]], 16, stats)
    check([[-6, 0, 4, 2], [4, 2, -2, 4], [6, 0, -4, -2]], 8, stats)
    assert stats["early_reduction_disagreements"] > 0
    print(json.dumps(dict(stats), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
