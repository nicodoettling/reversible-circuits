"""Finite forward calculations for Q231. No assumption or security tests."""

from collections import Counter
from itertools import product
import json


def dot(x, y):
    return (x & y).bit_count() & 1


def mat(cols, x):
    v = 0
    for i, c in enumerate(cols):
        if (x >> i) & 1:
            v ^= c
    return v


def systematic():
    # r=3, p=2, w=2; P has 3 columns of two bits each.
    full = bad = fibers = checks = 0
    maps = list(product(range(4), repeat=3))
    for head in product(range(8), repeat=2):
        if len({mat(head, x) for x in range(4)}) != 4:
            bad += 1
            continue
        full += 1
        hist = Counter(tuple(mat(P, c) for c in head) for P in maps)
        assert len(hist) == 16 and set(hist.values()) == {4}
        fibers += len(hist)
        for P in maps:
            g, b = [h | (mat(P, h) << 3) for h in head]
            for e in range(32):
                for s in (0, 1):
                    a = b ^ (g*s) ^ e
                    assert (mat(P, a & 7) ^ (a >> 3)) == (mat(P, e & 7) ^ (e >> 3))
                    checks += 1
    # Conditional on fixed panel base, X and private e, translation of
    # the full fair raw column induces the fair remaining panel column.
    for g, e, s in product(range(32), range(32), (0, 1)):
        assert len({a ^ (g*s) ^ e for a in range(32)}) == 32
    return dict(full=full, deficient=bad, equal_fibers=fibers,
                projected=checks, translations=32*32*2*32)


def strips():
    # r=1,w=2: all two-sided systematic actions on a 3x3 matrix.
    def cell(a, x, y):
        return (a >> (3*x+y)) & 1

    def apply(a, x, y, P, Q):
        return (cell(a, x, y) ^ (P[x-1] & cell(a, 0, y))
                ^ (Q[y-1] & cell(a, x, 0))
                ^ (P[x-1] & Q[y-1] & cell(a, 0, 0)))

    def outer(P, Q):
        return sum((x & y) << (3*i+j) for i, x in enumerate(P)
                   for j, y in enumerate(Q))

    panels = list(product((0, 1), repeat=2))
    ids = weighted = 0
    for P, Q in product(panels, repeat=2):
        freq = Counter()
        for a in range(512):
            value = 0
            lift = 0
            for i, j in product(range(1, 3), repeat=2):
                u = tuple([P[i-1], int(i == 1), int(i == 2)])
                v = tuple([Q[j-1], int(j == 1), int(j == 2)])
                true = dot(outer(u, v), a)
                assert apply(a, i, j, P, Q) == true
                value |= true << (2*i+j-3)
                lift |= true << (3*i+j)
                ids += 1
            freq[value] += 1
            row = tuple(cell(a, 0, j) for j in range(3))
            col = (0,) + tuple(cell(a, i, 0) ^ (P[i-1] & cell(a, 0, 0))
                               for i in range(1, 3))
            assert lift ^ outer((1,)+P, row) ^ outer(col, (1,)+Q) == a
            for delta in range(16):
                noise = sum(((delta >> (2*i+j-3)) & 1) << (3*i+j)
                            for i, j in product(range(1, 3), repeat=2))
                assert ((lift ^ noise) ^ lift).bit_count() == delta.bit_count()
                weighted += 1
        assert len(freq) == 16 and set(freq.values()) == {32}
    return dict(entries=ids, restored=weighted)


def tails():
    # r=2,w=2, one lane, every setting of both tails and panels.
    tests = off = differences = errors = 0
    for p, q, e, f in product(range(16), repeat=4):
        for flag in (0, 1):
            tests += 1
            off += 1-flag
            for x, y in product(range(2), repeat=2):
                a, b = dot(e & 3, p >> (2*x)), dot(f & 3, q >> (2*y))
                u, v = (e >> (2+x)) & 1, (f >> (2+y)) & 1
                exact = flag & (a ^ u) & (b ^ v)
                left = flag & u & b
                right = flag & a & v
                delta = exact ^ (flag & a & b)
                assert delta == left ^ right ^ (flag & u & v)
                assert not delta or (u or v)
                differences += delta
                errors += delta ^ left ^ right
    return dict(inputs=tests, disabled=off, head_only_differences=differences,
                intersection_only=errors)


if __name__ == "__main__":
    print(json.dumps(dict(systematic=systematic(), strips=strips(), tails=tails()),
                     indent=2))
