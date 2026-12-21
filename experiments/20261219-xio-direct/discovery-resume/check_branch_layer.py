"""Small rational comparison of direct capacities, dual fit and circular reading."""

import json
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product


def inner(x, y):
    return sum(a*b for a, b in zip(x, y))


def diff(x, y, t=1):
    return tuple(a-t*b for a, b in zip(x, y))


def basis(rows):
    out = []
    for row in rows:
        for u in out:
            row = diff(row, u, F(inner(row, u), inner(u, u)))
        if any(row):
            out.append(row)
    return out


def residual(row, directions):
    for u in directions:
        row = diff(row, u, F(inner(row, u), inner(u, u)))
    return row


def vec(g):
    return tuple(int(t == y) for t in g for y in range(4))


def mul(g, h):
    return tuple(h[x] for x in g)


def dual_solver(rows):
    # Apply precisely the same row operations to RHS in the column solve.
    pairs = []
    for i, row in enumerate(zip(*rows)):
        e = tuple(int(i == j) for j in range(16))
        for u, f in pairs:
            t = F(inner(row, u), inner(u, u))
            row, e = diff(row, u, t), diff(e, f, t)
        if any(row):
            pairs.append((row, e))
    return pairs


def capacities(out):
    letters = [tuple(x ^ m for x in range(4)) for m in (0, 1, 2)]
    letters += [tuple(x ^ t if x & c else x for x in range(4))
                for t, c in ((1, 2), (2, 1))]
    products = [mul(g, h) for g, h in product(letters, repeat=2)]
    for suffix in (letters, products):
        rows = list(map(vec, suffix))
        span = basis(rows)
        columns = dual_solver(rows)
        tables = {}
        for g in permutations(range(4)):
            y = vec(g)
            direct = residual((1,)*len(rows), basis(zip(*(diff(q, y) for q in rows))))
            m = inner(direct, direct)
            delta = residual(y, span)
            if any(delta):
                assert m == 0
                assert all(inner(delta, diff(q, y)) == -inner(delta, delta)
                           for q in rows)
                out["incompatible"] += 1
            else:
                z = [F(0)]*len(rows)
                for u, f in columns:
                    z = diff(z, u, -F(inner(f, y), inner(u, u)))
                lam = inner(z, z)
                assert m*lam == 1 and sum(z) == 1
                assert all(a == b*lam for a, b in zip(z, direct))
                for beta in (F(-1, 3), F(0), F(7, 4), 1/lam):
                    cost = sum((1+beta*(a-lam))**2 for a in z)
                    assert cost-m == (len(z)-m)*(1-beta*lam)**2
                    out["excess"] += 1
                for mask in (1, 2):
                    bit = tuple(1-2*bool(x & mask) for x in g)
                    fit = tuple(sum(a*(1-2*bool(v[i] & mask))
                                    for v, a in zip(suffix, z)) for i in range(4))
                    assert fit == bit
            tables[g] = m
        for target in permutations(range(4)):
            integrated = F(0)
            true = 0
            for p in products:
                g = mul(tuple(p.index(i) for i in range(4)), target)
                m = tables[g]
                matches = sum(mul(p, v) == target for v in suffix)
                assert m >= matches
                if m > 0 and not matches:
                    out["false_positive_prefixes"] += 1
                integrated += m
                true += matches
            assert integrated >= true
            out["layers"] += 1


def modular(out):
    mesh = 32
    for x, y, z in product((-1, 1), repeat=3):
        for mult, noise in product((0, 1, 2**400+9, -2**800), range(-23, 24)):
            target = x*y*z
            a = F(4*mult + 1, 3)
            b = F(-8*mult + 2, 7)
            c = (target - x*a - y*b + F(noise, 48))*z
            reduced = [round(mesh*((v+2) % 4-2)) for v in (a, b, c)]
            value = inner(reduced, (x, y, z))
            residue = value % (4*mesh)
            assert (1 if residue < 2*mesh else -1) == target
            out["modular"] += 1


if __name__ == "__main__":
    counts = Counter()
    capacities(counts)
    modular(counts)
    print(json.dumps(counts, sort_keys=True, indent=2))
