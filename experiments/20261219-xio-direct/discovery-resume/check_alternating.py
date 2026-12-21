"""Exact four-layer grouping and unranking on L=A=R={0,1}."""

from collections import Counter
from itertools import permutations, product
import json


P4 = list(permutations(range(4)))
I = P4[0]
BITS = range(2)


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def evaluate(c, d):
    # c is the inverse first right gate, d the second left gate.
    table = [None] * 8
    for i, b, t in product(BITS, repeat=3):
        table[4*i+c[2*b+t]] = 2*d[2*i+b]+t
    return tuple(table)


def orbit(p):
    for x, y in product(P4, repeat=2):
        yield tuple((p[2*x[j//2]+j%2] & 4) + y[p[2*x[j//2]+j%2] % 4]
                    for j in range(8))


def actual_groups(c, d):
    singletons = tuple((i,) for i in I)
    gx = ((0, 1), (2, 3)) if c[0]//2 != c[1]//2 else singletons
    gy = ((0, 2), (1, 3)) if d[0]%2 != d[2]%2 else singletons
    return gx, gy


def links(p, boundary, inverse=False):
    # Guess both full anchor tuples. Only the induced pairing matters.
    pairs = ((boundary[0], boundary[1]), (boundary[2], boundary[3]))
    adj = [{j} for j in I]
    for pair, r in product(pairs, BITS):
        a, b = [p[4*r+j]//2 if inverse else p[2*j+r] % 4 for j in pair]
        adj[a].add(b)
        adj[b].add(a)
    for k in I:
        for j in I:
            if k in adj[j]:
                adj[j].update(adj[k])
    return tuple(tuple(sorted(s)) for j, s in enumerate(adj) if j == min(s))


def groupings(p):
    pairings = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))
    ys = {links(p, b) for b in pairings}
    xs = {links(inv(p), b, True) for b in pairings}
    return ((x, y) for x, y in product(xs, ys)
            if len(x) in (2, 4) and len(y) in (2, 4)
            and max(map(len, x+y)) <= 2)


def signature(p, gx, gy):
    # Direct small-case substitute for multiplicity allocation:
    # canonicalize the columns in each possible order of the rows.
    left = [sorted({p[2*j+r]//4 for j in row for r in BITS}) for row in gx]
    right = [sorted({j % 2 for j in range(8) if p[j] % 4 in col}) for col in gy]
    cells = [[[] for _ in gy] for _ in gx]
    for j in range(8):
        x, r = divmod(j, 2)
        l, y = divmod(p[j], 4)
        i = next(i for i, row in enumerate(gx) if x in row)
        t = next(t for t, col in enumerate(gy) if y in col)
        cells[i][t].append((gx[i].index(x), right[t].index(r),
                            left[i].index(l), gy[t].index(y)))
    rows = [[tuple(sorted(cell)) for cell in row] for row in cells]
    best = None
    for order in permutations(range(len(gx))):
        cols = sorted(((len(gy[t]), len(right[t]), tuple(rows[i][t] for i in order)), t)
                      for t in range(len(gy)))
        key = (tuple((len(gx[i]), len(left[i])) for i in order), tuple(c for c, t in cols))
        if best is None or key < best[0]:
            best = key, [(gx[i], left[i]) for i in order], [(gy[t], right[t]) for c, t in cols]
    return best


def templates():
    out = {}
    for c, d in product(P4, repeat=2):
        gx, gy = actual_groups(c, d)
        p = evaluate(c, d)
        for order in product(*(permutations(s) for s in gx + gy)):
            k, lx, ry = signature(p, order[:len(gx)], order[len(gx):])
            out[k] = (lx, ry, c, d)
    return out


def recognize(p, library):
    for x, y in groupings(p):
        key, actual_left, actual_right = signature(p, x, y)
        if key not in library:
            continue
        left, right, c, d = library[key]
        xname, yname, cx, dx = {}, {}, {}, {}
        for (src, before), (dst, after) in zip(left, actual_left):
            xname.update(zip(src, dst))
            for i, b in product(BITS, repeat=2):
                if 2*i+c[2*b]//2 in src:
                    l, color = divmod(d[2*i+b], 2)
                    dx[2*i+b] = 2*after[before.index(l)] + color
        for (src, before), (dst, after) in zip(right, actual_right):
            yname.update(zip(src, dst))
            for b, t in product(BITS, repeat=2):
                if 2*(d[b] % 2)+t in src:
                    a, r = divmod(c[2*b+t], 2)
                    cx[2*b+t] = 2*a + after[before.index(r)]
        assert sorted(cx.values()) == sorted(dx.values()) == list(I)
        mid = evaluate(cx, dx)
        for j in range(8):
            assert p[2*xname[j//2] + j%2] == (mid[j] & 4) + yname[mid[j] % 4]
        return True
    return False


def check():
    counts = Counter()
    library = templates()
    counts["normalized_templates"] = len(library)
    truth = set()
    for p in {evaluate(c, d) for c, d in product(P4, repeat=2)}:
        truth.update(orbit(p))
    seen = set()
    for p in permutations(range(8)):
        if p in seen:
            continue
        boundary_orbit = set(orbit(p))
        seen.update(boundary_orbit)
        passes = recognize(p, library)
        counts["boundary_orbits"] += 1
        counts["accepted_orbits"] += int(passes)
        counts["accepted_permutations"] += len(boundary_orbit) * int(passes)
        assert all((u in truth) == passes for u in boundary_orbit)
    counts["permutations"] = len(seen)
    # Also test literal recognition on all true endpoints, not just representatives.
    assert all(recognize(p, library) for p in sorted(truth))
    counts["products_reconstructed"] = len(truth)
    return counts


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True, indent=2))
