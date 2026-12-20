"""Finite GF(2) checks for Q23. No security premise or routing simulation."""

import json
from collections import defaultdict
from itertools import permutations, product


def dot(x, y):
    return (x & y).bit_count() & 1


def combine(rows, mask):
    result = 0
    for i, row in enumerate(rows):
        if mask >> i & 1:
            result ^= row
    return result


def independent(rows):
    return all(combine(rows, i) for i in range(1, 1 << len(rows)))


def margins():
    # Coordinates of each nonzero form in every basis, grouped by prefix.
    groups = defaultdict(list)
    bases = 0
    for basis in permutations(range(1, 8), 3):
        if independent(basis):
            coords = {combine(basis, i): i for i in range(8)}
            bases += 1
            for p in range(4):
                groups[basis[:p]].append(coords)
    assert bases == 168
    checks = 0
    for prefix, completions in groups.items():
        p = len(prefix)
        for mask, form in product(range(8), range(1, 8)):
            actual = sum(c[form] & ~mask == 0 for c in completions)
            prefix_coords = {combine(prefix, i): i for i in range(1 << p)}
            if form in prefix_coords:
                assert actual == len(completions)*(prefix_coords[form] & ~mask == 0)
            else:
                j = (mask & ((1 << p)-1)).bit_count()
                t = mask.bit_count()-j
                assert p < 3
                assert actual*(8-(1 << p)) == len(completions)*(1 << j)*((1 << t)-1)
            checks += 1
    return bases, len(groups), checks


def chart(rows, bias):
    return [combine([dot(r, x) << i for i, r in enumerate(rows)], 7) ^ bias
            for x in range(8)]


def submask(mask):
    return [v for v in range(8) if v & ~mask == 0]


def complete(rows, bias, mask, extra):
    specified = [r for i, r in enumerate(rows) if mask >> i & 1]
    if not independent(specified + [extra]):
        return None
    ids = submask(7 ^ mask)
    # Choose the missing coordinate whose change flips the extra form.
    back = chart(rows, bias)
    pivot = next(i for i in (1, 2, 4) if i in ids and
                 dot(extra, back.index(0) ^ back.index(i)))
    by = {}
    for value, bit in product(submask(mask), range(2)):
        indices = []
        for v in ids:
            if v & pivot:
                continue
            j = v ^ value
            if dot(extra, back.index(j)) != bit:
                j ^= pivot
            indices.append(back.index(j))
        assert set(indices) == {x for x in range(8) if back[x] & mask == value
                                and dot(extra, x) == bit}
        by[value, bit] = indices
    return by


def parity_repairs():
    perm = [x ^ (4 if x & 3 == 3 else 0) for x in range(8)]
    G = set(enumerate(perm))
    bad = G - {(2, perm[2]), (7, perm[7])}
    bad.update((x, y) for x, y in product(range(8), repeat=2) if x < 2 or y < 2)
    assert bad - G and G - bad
    A, B = 3, 5
    p = [dot(B, perm[x]) ^ (x == 7) for x in range(8)]
    q = [dot(A, perm.index(y)) ^ (y == 0) for y in range(8)]
    tested = [0, 0]
    extra_load = changed = parities = 0
    charts = [((1, 2, 4), 0), ((3, 6, 4), 5), ((5, 1, 7), 3)]
    for (rx, bx), (ry, by) in product(charts, repeat=2):
        X, Y = chart(rx, bx), chart(ry, by)
        for mx, my in product(range(8), repeat=2):
            ex, ey = mx.bit_count(), my.bit_count()
            if ex+ey < 3:
                continue
            reverse = ex < ey
            candidates = complete(rx, bx, mx, A) if reverse else complete(ry, by, my, B)
            if candidates is None:
                continue
            if reverse:
                raw = {(x, y) for x, y in bad if dot(A, x) == q[y]}
            else:
                raw = {(x, y) for x, y in bad if dot(B, y) == p[x]}
            correction = raw ^ G
            assert len(correction) <= len(bad ^ G)+1
            for u, v in product(submask(mx), submask(my)):
                if reverse:
                    pairs = [(x, y) for y in range(8) if Y[y] & my == v
                             for x in candidates[u, q[y]]]
                else:
                    pairs = [(x, y) for x in range(8) if X[x] & mx == u
                             for y in candidates[v, p[x]]]
                assert len(set(pairs)) == len(pairs) == 1 << (5-ex-ey)
                def cell(S):
                    return {(x, y) for x, y in S if X[x] & mx == u and Y[y] & my == v}
                got = set(pairs) & bad
                assert got == cell(raw)
                true, fix = cell(G), cell(correction)
                extra_load += len(got) > len(true)
                tested[reverse] += 1
                for a, b in product(range(8), repeat=2):
                    def parity(S):
                        return sum((x & a == a) and (y & b == b) for x, y in S) & 1
                    assert parity(got) ^ parity(fix) == parity(true)
                    changed += parity(fix)
                    parities += 1
    assert min(tested) and changed and extra_load
    return tested, extra_load, parities, changed


if __name__ == "__main__":
    print(json.dumps({"rank": margins(), "repair": parity_repairs()}))
