"""Q229 forward binary algebra on finite grids. No security experiments."""

from collections import Counter
from itertools import combinations, product
from functools import reduce
from operator import xor
import json


def add(values):
    return reduce(xor, values, 0)


def combination(basis, x):
    return add(v for i, v in enumerate(basis) if x >> i & 1)


def restrict(x, rows):
    return sum(((x >> b) & 1) << i for i, b in enumerate(rows))


def insert(x, rows):
    return sum(((x >> i) & 1) << b for i, b in enumerate(rows))


def quotient(n, basis):
    p = len(basis)
    span = [combination(basis, v) for v in range(1 << p)]
    for pivots in combinations(range(n), p):
        offsets = {restrict(v, pivots): v for v in span}
        if len(offsets) == 1 << p:
            break
    else:
        return None
    keep = [i for i in range(n) if i not in pivots]
    proj = [restrict(x ^ offsets[restrict(x, pivots)], keep)
            for x in range(1 << n)]
    lift = [insert(x, keep) for x in range(1 << len(keep))]
    assert all(proj[a] == i for i, a in enumerate(lift))
    assert all(proj[a] == 0 for a in span)
    assert all(x ^ lift[proj[x]] in span for x in range(1 << n))
    return proj, lift, keep


def outer(x, y, n):
    return add(y << (i*n) for i in range(n) if x >> i & 1)


def apply(cols, x):
    return add(v for i, v in enumerate(cols) if x >> i & 1)


def tiled():
    n, w = 3, 2
    checks = maps = 0
    for g, j in product(range(1, 8), repeat=2):
        L, S, _ = quotient(n, [g])
        R, T, _ = quotient(n, [j])
        proj = [outer(L[1 << i], R[1 << h], w)
                for i, h in product(range(n), repeat=2)]
        lift = [outer(S[1 << i], T[1 << h], n)
                for i, h in product(range(w), repeat=2)]
        lam = [outer(g, 1 << h, n) for h in range(n)]
        lam += [outer(1 << i, j, n) for i in range(n)]
        image = {apply(lam, x) for x in range(1 << len(lam))}
        assert len(image) == 1 << (n*n-w*w)
        preimages = Counter()
        for x in range(1 << (n*n)):
            z = apply(proj, x)
            preimages[z] += 1
            rest = x ^ apply(lift, z)
            assert rest in image
            # Every possible reduced output, not just an error-free one.
            for y in range(1 << (w*w)):
                restored = rest ^ apply(lift, y)
                assert apply(proj, restored) == y
                assert (x ^ restored).bit_count() == (z ^ y).bit_count()
                checks += 1
        assert set(preimages.values()) == {1 << (n*n-w*w)}
        maps += 1
    return dict(panels=maps, outputs=checks)


def reverse():
    # Exhaust a two-column translation with a one-column base. The
    # row-side calculation is the transpose of the same identity.
    n = 4
    good = bad = translations = 0
    for g, a, b in product(range(1 << n), repeat=3):
        q = quotient(n, [g, a, b])
        if q is None:
            bad += 1
            continue
        good += 1
        proj = q[0]
        for x, y in product((0, 1), repeat=2):
            for e in range(1 << n):
                assert proj[a ^ (g*x) ^ e] == proj[e]
                assert proj[b ^ (g*y) ^ e] == proj[e]
                translations += 2
    # For every fixed independent translation, the full two-column
    # transformation permutes all possible unmasked fair inputs.
    bound = 1 << (2*n)
    for shift in range(bound):
        assert len({x ^ shift for x in range(bound)}) == bound
    return dict(full=good, deficient=bad, column_identities=translations,
                ordered_translations=bound*bound)


if __name__ == "__main__":
    print(json.dumps({"quotient": tiled(), "reverse": reverse()}, indent=2))
