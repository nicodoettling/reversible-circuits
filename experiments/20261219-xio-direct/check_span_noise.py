"""Exact arithmetic in Q178; no cryptographic inputs or comparisons."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
import json


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def mv(a, x):
    return tuple(dot(row, x) for row in a)


def mm(a, b):
    return tuple(tuple(dot(row, col) for col in zip(*b)) for row in a)


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(a, k):
    return tuple(k*x for x in a)


def inv(a):
    (u, v), (w, x) = a
    det = u*x-v*w
    return abs(det), ((F(x, det), F(-v, det)), (F(-w, det), F(u, det)))


def combinations(mat, delta):
    return Counter(tuple(x % delta for x in mv(mat, v))
                   for v in product(range(delta), repeat=2))


def subgroup(j, delta):
    g = ((1, 0), (0, 1))
    for row in j:
        a = scale(row, delta)
        assert all(x.denominator == 1 for x in a)
        u, v = (int(dot(a, col)) % delta for col in zip(*g))
        if not (u or v):
            continue
        d = gcd(u, v)
        if v:
            b = pow(u//d, -1, v//d) if v > d else 0
            c = (d-b*u)//v
        else:
            b, c = 1, 0
        m = delta//gcd(d, delta)
        g = mm(g, ((m*b, -v//d), (m*c, u//d)))
        g = tuple(tuple(x % delta for x in r) for r in g)
    actual = combinations(g, delta)
    expected = {p for p in product(range(delta), repeat=2)
                if all(x.denominator == 1 for x in mv(j, p))}
    assert set(actual) == expected and len(set(actual.values())) == 1
    return sorted(expected)


def run():
    data = {"pivots": 0, "subgroups": 0, "proper_subgroups": 0,
            "nonzero_residue_groups": 0, "rounds": 0, "translations": 0,
            "nonzero_carry_translations": 0, "box_identities": 0}
    # Two independent columns plus a free column which is their difference.
    for pair in (((1, 0), (0, 1)), ((2, 0), (0, 2)), ((2, 1), (-1, 1)),
                 ((-2, 1), (2, 2)), ((1, 0), (1, 1))):
        for last in product(range(-2, 3), repeat=2):
            cols = (*pair, last)
            rows = [0, 1]
            while True:
                delta, ri = inv(tuple(cols[k] for k in rows))
                j = mm(cols, ri)
                bad = next(((s, k) for s, r in enumerate(j)
                            for k, x in enumerate(r) if abs(x) > 2), None)
                if bad is None:
                    break
                rows[bad[1]] = bad[0]
                data["pivots"] += 1
            g = subgroup(j, delta)
            data["subgroups"] += 1
            data["proper_subgroups"] += len(g) < delta**2
            data["nonzero_residue_groups"] += len(g) > 1
            y = tuple((a, b, a-b) for a, b in cols)
            h = max(abs(x) for r in y for x in r)
            q, width = 5, 2
            free = tuple(y[k][2] for k in rows)

            def output(t, b, d):
                z = mv(ri, plus(plus(t, scale(b, q)), scale(free, -d)))
                return tuple((x//1) % q for x in z) + (d % q,)

            for t, b, d in product(product(range(-1, 1), repeat=2),
                                    g, range(delta*q)):
                a = output(t, b, d)
                assert all(min(x % q, -x % q) <= 2*(width+h) for x in mv(y, a))
                raw = mv(ri, plus(plus(t, scale(b, q)), scale(free, -d)))
                err = mv(cols, tuple(x//1-x for x in raw))
                lift = plus(mv(j, t), err)
                assert all(abs(x) <= 2*(width+h) for x in lift)
                assert all((u-v) % q == 0 for u, v in zip(lift, mv(y, a)))
                data["rounds"] += 1
                for v in ((1, -2, 1), (-4, 3, 5), (10, -5, -12)):
                    # Split an integral image into a carry and a residual.
                    # Include carries not in the integer column lattice.
                    cb = plus(g[-1], (delta, -delta))
                    c = mv(j, cb)
                    e = plus(mv(y, v), scale(c, -q))
                    t1 = plus(t, tuple(e[i] for i in rows))
                    b1 = tuple(x % delta for x in plus(b, cb))
                    d1 = (d+v[2]) % (q*delta)
                    assert b1 in g
                    assert output(t1, b1, d1) == tuple(x % q for x in plus(a, v))
                    data["translations"] += 1
                    data["nonzero_carry_translations"] += cb[0] % delta != 0 or cb[1] % delta != 0
    for size in (2, 4, 8):
        pts = set(product(range(size), repeat=2))
        for t in product(range(-10, 11), repeat=2):
            overlap = len(pts & {plus(x, t) for x in pts})
            assert overlap == max(size-abs(t[0]), 0)*max(size-abs(t[1]), 0)
            assert size**2-overlap <= size*sum(map(abs, t))
            data["box_identities"] += 1
    return data


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
