"""Exact, tiny functional and distribution checks for quotient.md. Standard library."""

from collections import Counter
from fractions import Fraction
from itertools import product
import json


def read(x, t, q):
    return tuple(sum(a * b for a, b in zip(x, col)) % q for col in zip(*t))


def canonical(x, t, q):
    """Reduce known coefficients to one representative of their reading."""
    b, j = len(t), len(t[0])
    a = [[c % q for c in row] for row in t]
    u = [[int(i == k) for k in range(b)] for i in range(b)]
    y = list(read(x, t, q))
    z = [0] * b
    for p in range(min(b, j)):
        pivots = [(v & -v, r, c) for r in range(p, b) for c in range(p, j)
                  if (v := a[r][c])]
        if not pivots:
            break
        w, r, c = min(pivots)
        for mat in (a, u):
            mat[p], mat[r] = mat[r], mat[p]
        for row in a:
            row[p], row[c] = row[c], row[p]
        y[p], y[c] = y[c], y[p]
        inv = pow(a[p][p] // w, -1, q)
        for mat in (a, u):
            mat[p] = [v * inv % q for v in mat[p]]
        for r in range(p + 1, b):
            scale = a[r][p] // w
            for mat in (a, u):
                mat[r] = [(v - scale * d) % q for v, d in zip(mat[r], mat[p])]
        for c in range(p + 1, j):
            scale = a[p][c] // w
            for row in a:
                row[c] = (row[c] - scale * row[p]) % q
            y[c] = (y[c] - scale * y[p]) % q
        assert y[p] % w == 0
        z[p] = y[p] // w
    return read(z, u, q)


def check_matrices(q, b, j):
    seen = 0
    inputs = list(product(range(q), repeat=b))
    for flat in product(range(q), repeat=b * j):
        t = [flat[r * j:(r + 1) * j] for r in range(b)]
        representatives = {}
        for x in inputs:
            y = read(x, t, q)
            c = canonical(x, t, q)
            assert read(c, t, q) == y
            assert representatives.setdefault(y, c) == c
            seen += 1
    return dict(q=q, b=b, j=j, matrices=q ** (b * j), inputs=seen)


def check_boxes():
    # The second and third rows have a relation not equal to integer equality.
    q, h = 16, 4
    t = ((1, 0, 1, 0), (0, 2, 2, 0), (0, 6, 6, 0))
    x = (7, 9, 5)
    k = (0, 5, 1)
    assert read(k, t, q) == (0,) * 4

    def law(base):
        return Counter(canonical(tuple(a + b for a, b in zip(base, noise)), t, q)
                       for noise in product(range(-h // 2, h // 2), repeat=3))

    a = law(x)
    tvs = {}
    for d in product(range(-1, 2), repeat=3):
        other = law(tuple((v + w + z) % q for v, w, z in zip(x, k, d)))
        tv = Fraction((a - other).total(), h ** 3)
        cost = sum(map(abs, d))
        assert tv <= Fraction(cost, h)
        tvs[cost] = max(tvs.get(cost, Fraction(0)), tv)
    return dict(q=q, h=h, shifts=27, largest_tv_by_cost={v: str(w) for v, w in sorted(tvs.items())})


def separate_columns():
    # Uniformly tiny readings, short per-coordinate witnesses, no shared short one.
    q = 16
    t = ((1, 1), (1, 4))
    y = (1, -1 % q)
    domain = range(-q // 2, q // 2)
    pairs = [(sum(map(abs, x)), read(x, t, q)) for x in product(domain, repeat=2)]
    single = [min(n for n, z in pairs if z[i] == y[i]) for i in (0, 1)]
    joint = min(n for n, z in pairs if z == y)
    assert single == [1, 1] and joint == 13
    return dict(q=q, individual=single, joint=joint)


if __name__ == "__main__":
    cases = [(2, 2, 3), (4, 2, 2), (4, 3, 1), (4, 1, 3), (8, 2, 1)]
    print(json.dumps(dict(matrices=[check_matrices(*c) for c in cases],
                          boxes=check_boxes(), separate=separate_columns()),
                     sort_keys=True, indent=2))
