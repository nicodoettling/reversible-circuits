"""Q35 combinatorial block identities. Blocks of two instead of five."""

import json
from collections import Counter
from itertools import product


def mm(a, b):
    out = []
    for row in a:
        x = 0
        while row:
            bit = row & -row
            row ^= bit
            x ^= b[bit.bit_length()-1]
        out.append(x)
    return tuple(out)


I = (1, 2)
ZERO = (0, 0)
ALL = list(product(range(4), repeat=2))
GROUP = [a for a in ALL if any(mm(a, b) == I for b in ALL)]
INV = {a: next(b for b in GROUP if mm(a, b) == I) for a in GROUP}
BIG = tuple(1 << i for i in range(20))


def arrow(src, dst, a):
    out = list(BIG)
    for i, j in product(src, dst):
        for r in range(2):
            out[2*i+r] ^= a[r] << (2*j)
    return tuple(out)


def diag(channels, a):
    out = list(BIG)
    for i in channels:
        out[2*i:2*i+2] = [row << (2*i) for row in a]
    return tuple(out)


def comm(a, b):
    # Both child products must be involutions.
    assert mm(a, a) == mm(b, b) == BIG
    t = mm(a, b)
    return mm(t, t)


def marker(a, b, values, start, split):
    if len(values) == 1:
        return arrow((a,), (b,), values[0])
    t = len(values)//2
    colors = (2, 3, 4) if start+t < split else (5, 6, 7)
    j = next(c for c in colors if c not in (a, b))
    return comm(marker(a, j, values[:t], start, split),
                marker(j, b, values[t:], start+t, split))


def ports(count):
    for a, b in product(ALL, repeat=2):
        A = [arrow((0,), (j,), a) for j in (2, 3, 4)]
        B = [arrow((j,), (1,), b) for j in (2, 3, 4)]
        ref = arrow((0,), (1,), mm(a, b))
        assert all(comm(x, y) == ref for x, y in zip(A, B))
        x = mm(A[0], A[1])
        y = mm(B[0], B[1])
        assert x == arrow((0,), (2, 3), a)
        assert y == arrow((2, 3), (1,), b)
        assert comm(x, y) == BIG == mm(comm(A[0], B[0]), comm(A[1], B[1]))
        count["double_ports"] += 1
        for c in ALL:
            u = arrow((0,), (2,), c)
            v = arrow((2,), (1,), c)
            assert comm(mm(A[0], u), B[0]) == mm(ref, comm(u, B[0]))
            assert comm(A[0], mm(B[0], v)) == mm(ref, comm(A[0], v))
            count["leaf_sum_identities"] += 2


def guards(count):
    for t in (1, 2, 4, 8):
        for r in range(t):
            for pattern in product((ZERO, I), repeat=t):
                m = marker(0, 1, pattern, 0, r+1)
                assert m == arrow((0,), (1,), ZERO if ZERO in pattern else I)
                for u in GROUP:
                    c = u if pattern[r] == I else I
                    left = mm(mm(diag((0,), u), m), diag((0,), INV[u]))
                    assert left == mm(mm(diag((0,), c), m), diag((0,), INV[c]))
                    count["marker_identities"] += 1
            for u, literal in product(GROUP, (ZERO, I)):
                c = u if literal == I else I
                du = diag((0, 2, 3, 4), u)
                dc = diag((0, 2, 3, 4), c)
                for i, j in product((0, 2, 3, 4), (1, 5, 6, 7)):
                    y = arrow((i,), (j,), literal)
                    assert mm(du, y) == mm(mm(mm(dc, y), diag((0, 2, 3, 4), INV[c])), du)
                    count["crossing_leaf_equalities"] += 1


def boundaries(count):
    for h in range(9, 41):
        for b in range(1, h//8+1):
            for i, x in product(range(b), range(h)):
                # One of the b cut offsets crosses boundary i.
                bad = sum(i == j and (x-start) % h >= h-3*b
                          for j, start in product(range(b), range(h)))
                assert bad == 3*b
                count["offset_counts"] += 1


def main():
    count = Counter()
    ports(count)
    guards(count)
    boundaries(count)
    for a, g, b, r in product(GROUP, repeat=4):
        t = mm(INV[g], r)
        assert mm(a, r) == mm(mm(a, g), t)
        assert mm(INV[r], mm(g, b)) == mm(INV[t], b)
        count["boundary_identities"] += 1
    print(json.dumps(dict(sorted(count.items())), indent=2))


if __name__ == "__main__":
    main()
