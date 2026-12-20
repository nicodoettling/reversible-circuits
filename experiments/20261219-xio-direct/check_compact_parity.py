"""Local field, interpolation and graph identities for Q117-Q118."""

from collections import Counter
from functools import reduce
from itertools import product
from operator import xor
import json


def times(x, y):
    result = 0
    while y:
        if y & 1:
            result ^= x
        y >>= 1
        x <<= 1
        if x & 8:
            x ^= 0b1011
    return result


field = range(8)
nonzero = range(1, 8)
mul = [[times(x, y) for y in field] for x in field]
inv = [0] + [mul[x].index(1) for x in nonzero]
stats = Counter()


def power(x, i):
    return reduce(times, [x]*i, 1)


def poly(f, t):
    return reduce(xor, (mul[c][power(t, i)] for i, c in enumerate(f)), 0)


def evaluate(f, t, y, derivative=False):
    return reduce(xor, (mul[c][mul[power(t, i)][power(y, j-derivative)]]
                        for (i, j), c in f.items() if not derivative or j % 2), 0)


def interpolate(lists, r, w):
    basis = {}
    # Insert columns by increasing weight; the first dependence has
    # minimal maximum weight among nonzero vanishing polynomials.
    terms = sorted((i+r*j, i, j) for j in range(w//r+1) for i in range(w+1-r*j))
    for height, i, j in terms:
        f = {(i, j): 1}
        vals = [evaluate(f, t, y) for t, ys in lists.items() for y in sorted(ys)]
        for col in range(len(vals)):
            scale = vals[col]
            if not scale:
                continue
            if col not in basis:
                basis[col] = ([mul[v][inv[scale]] for v in vals],
                              {k: mul[c][inv[scale]] for k, c in f.items()})
                break
            row, g = basis[col]
            vals = [a ^ mul[scale][v] for a, v in zip(vals, row, strict=True)]
            for k, c in g.items():
                f[k] = f.get(k, 0) ^ mul[scale][c]
        else:
            assert all(not evaluate(f, t, y) for t, ys in lists.items() for y in ys)
            return f, height
    raise AssertionError("no relation")


def lift(f, start, y, r):
    # Coefficient-by-coefficient version of the unique simple root lift.
    if evaluate(f, start, y) or not evaluate(f, start, y, True):
        return None
    coeff = [y]
    for h in range(1, r+1):
        possible = []
        for c in field:
            def coeff_of_product(parts, degree):
                if not parts:
                    return int(not degree)
                return reduce(xor, (mul[u][coeff_of_product(parts[1:], degree-i)]
                                    for i, u in enumerate(parts[0]) if i <= degree), 0)
            next_term = 0
            for (i, j), a in f.items():
                parts = [[start, 1]]*i + [coeff+[c]]*j
                next_term ^= mul[a][coeff_of_product(parts, h)]
            if next_term == 0:
                possible.append(c)
        assert len(possible) == 1
        coeff.append(possible[0])
    # Here r=2, W=4, so eight evaluations certify the identity.
    if any(evaluate(f, t, poly(coeff, t ^ start)) for t in field):
        return None
    answer = poly(coeff, start)
    return answer if answer in (0, 1) else None


r, w = 2, 4
for j in range(12):
    left = [j % 2, (3*j) % 8, 1]
    right = [1-left[0], (j+1) % 8, 2]
    for curves in ((left,), (left, right)):
        lists = {t: {poly(p, t) for p in curves} for t in nonzero}
        f, height = interpolate(lists, r, w)
        stats['relations'] += 1
        for p in (left, right, [1, 4, 5], [0, 0, 0]):
            good = sum(poly(p, t) in ys for t, ys in lists.items()) > w
            if good:
                assert all(not evaluate(f, t, poly(p, t)) for t in field)
            failures = 0
            for anchor in nonzero:
                ans = lift(f, anchor, poly(p, anchor), r)
                failures += (ans != p[0]) if good else (ans == 1-p[0])
                stats['lifts'] += 1
                stats['abstentions'] += int(ans is None)
                stats['wrong_on_low_agreement'] += int(ans == 1-p[0] and not good)
                assert not good or ans in (None, p[0])
            assert failures <= height
            stats['high_agreement'] += int(good)
            stats['low_agreement'] += int(not good)

for signs in product((0, 1), repeat=7):
    vals = [sum((-1)**(signs[a-1] ^ (mul[a][y] & 1)) for a in nonzero)
            for y in field]
    assert sum(v*v for v in vals) == 8*7
    stats['form_square_sums'] += 1

for target in product((0, 1), repeat=2):
    for s, scale in product(nonzero, repeat=2):
        images = set()
        for z in product(field, repeat=2):
            image = tuple(mul[scale][a ^ mul[s][x ^ a]]
                          for a, x in zip(target, z, strict=True))
            assert tuple(a ^ mul[inv[s]][mul[inv[scale]][y] ^ a]
                         for a, y in zip(target, image, strict=True)) == z
            images.add(image)
        assert len(images) == 64
        stats['query_bijections'] += 1

# Small record graph: address is (x_0, y_1, x_2); split off the last bit.
records = []
for x in range(8):
    y = (5*x+3) % 8
    u, i = (x & 1) | (y & 2), x >> 2
    labels = [(v >> j) & 1 for v in (x, y, x, y) for j in range(3)]
    records.append((u, [i]+labels))


def graph(row, weights):
    return reduce(xor, (reduce(times, (weights[j][v] for j, v in enumerate(bits)), 1)
                        for u, bits in records if u == row), 0)


for row, i, literal, value in product(range(4), range(2), range(1, 13), range(2)):
    query = [(i ^ 1, i)] + [(1, 1)]*12
    query[literal] = (value ^ 1, value)
    parity = sum(u == row and bits[0] == i and bits[literal] == value
                 for u, bits in records) % 2
    assert graph(row, query) == parity
    stats['graph_parities'] += 1
for row, t, a in product(range(4), field, nonzero):
    z = [(j % 8, (j+3) % 8) for j in range(13)]
    z[0] = (t, t ^ 4)
    changed = [tuple(mul[a][k] for k in z[0])] + z[1:]
    assert graph(row, changed) == mul[a][graph(row, z)]
    stats['weight_scalings'] += 1
print(json.dumps(stats, indent=2, sort_keys=True))
