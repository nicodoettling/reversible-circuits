"""Q45/Q46 matrix identities only; exhaustive binary matrices, no generators."""

import json
from itertools import combinations, product


def mm(a, b):
    rows = []
    for r in a:
        x = 0
        for i, t in enumerate(b):
            if (r >> i) & 1:
                x ^= t
        rows.append(x)
    return tuple(rows)


def transpose(a, width):
    return tuple(sum(((r >> j) & 1) << i for i, r in enumerate(a))
                 for j in range(width))


I = (1, 2)
SQUARE = list(product(range(4), repeat=2))
INV = {a: b for a, b in product(SQUARE, repeat=2) if mm(a, b) == I}
SHIFTS = (I, (3, 2), (1, 3))


def select(c):
    w = len(c)
    cols = [tuple(1 << i for i in p) for p in combinations(range(w), 2)]
    for r, s in product(cols, repeat=2):
        little = mm(mm(r, c), transpose(s, w))
        if little in INV:
            return mm(transpose(s, w), mm(INV[little], r))
    return None


def links(w):
    count = bad = moves = 0
    for x in product(range(1 << w), repeat=2):
        for y in product(range(4), repeat=w):
            c = mm(y, x)
            k = select(c)
            if k is None:
                bad += 1
            else:
                assert mm(mm(x, k), y) == I
                count += 1
            for g in SHIFTS:
                xp = mm(g, x)
                yp = mm(y, g)
                assert mm(y, mm(g, xp)) == c == mm(yp, xp)
                assert mm(yp, I) == mm(y, g)
                for a in INV:
                    left = mm(a, x)
                    assert left == mm(mm(a, g), xp)
                    if k is not None:
                        assert mm(mm(left, k), yp) == mm(a, g)
                    moves += 1
    assert count == ((2**w - 1) * (2**w - 2)) ** 2
    return dict(width=w, full=count, singular=bad, slot_pairs=moves)


def dual(b):
    return transpose(INV[b], 2)


def alternating():
    triples = changes = 0
    for a, b, c in product(INV, repeat=3):
        g2 = dual(b)
        for s, t in product(INV, repeat=2):
            first = mm(a, s)
            second = mm(mm(transpose(s, 2), g2), t)
            third = mm(transpose(t, 2), c)
            assert mm(mm(first, dual(second)), third) == mm(mm(a, b), c)
            triples += 1
    for a, g, s, even in product(INV, SHIFTS, INV, (False, True)):
        h = dual(g) if even else g
        sp = mm(h, s)
        left = dual(a) if even else a
        right = g if even else dual(g)
        ag = dual(mm(a, g)) if even else mm(a, g)
        assert mm(ag, sp) == mm(left, s)
        assert transpose(sp, 2) == mm(transpose(s, 2), right)
        changes += 1
    return dict(ordered_triples=triples, neighbor_changes=changes)


def labels():
    n1 = n2 = 0
    for g, a in product(SHIFTS, (0, 1)):
        for s, t in product(INV, repeat=2):
            col = mm(mm(g, s), INV[t]) if not a else mm(mm(INV[g], t), INV[s])
            f = mm(col, s) if a else s
            fp = t if a else mm(col, t)
            assert fp == mm(g, f)
            n1 += 1
        for d in (g, transpose(INV[g], 2)):
            for s, t in product(range(4), repeat=2):
                def act(h, u):
                    return mm((u,), transpose(h, 2))[0]

                col = t ^ act(d, s) if not a else s ^ act(INV[d], t)
                assert (t if a else t ^ col) == act(d, s ^ col if a else s)
                n2 += 1
    return dict(group_equalities=n1, vector_equalities=n2)


if __name__ == "__main__":
    print(json.dumps(dict(**labels(), **alternating(), links=[links(w) for w in (1, 2, 3)]),
                     indent=2, sort_keys=True))
