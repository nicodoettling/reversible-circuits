"""Q147: all-solutions search over GF(64) vs exhaustive sample interpolation."""
from collections import Counter
from itertools import combinations, product
import json


FIELD = range(64)


def mult(a, b):
    # Polynomial basis modulo X^6 + X + 1.
    s = 0
    while b:
        if b & 1:
            s ^= a
        a <<= 1
        if a & 64:
            a ^= 67
        b >>= 1
    return s


MUL = [[mult(a, b) for b in FIELD] for a in FIELD]
INV = [0] + [MUL[a].index(1) for a in range(1, 64)]


def power(x, n):
    z = 1
    for _ in range(n):
        z = MUL[z][x]
    return z


def at(poly, x):
    s = 0
    for c in reversed(poly):
        s = MUL[s][x] ^ c
    return s


def multiply(f, g, n):
    out = [0]*n
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            if i+j < n:
                out[i+j] ^= MUL[a][b]
    return out


def interpolate(xs, ys):
    # Used also in the independent all-subsets reference.
    answer = [0]*len(xs)
    for i, x in enumerate(xs):
        val, basis = ys[i], [1]
        for j, y in enumerate(xs):
            if i != j:
                val = MUL[val][INV[x ^ y]]
                basis = multiply(basis, [y, 1], len(basis)+1)
        for j, b in enumerate(basis):
            answer[j] ^= MUL[val][b]
    return tuple(answer)


def kernel(mat):
    a = [row[:] for row in mat]
    pivots = []
    for j in range(len(a[0])):
        i = len(pivots)
        lead = next((k for k in range(i, len(a)) if a[k][j]), None)
        if lead is None:
            continue
        a[i], a[lead] = a[lead], a[i]
        a[i] = [MUL[INV[a[i][j]]][v] for v in a[i]]
        for k in range(len(a)):
            if k != i and a[k][j]:
                a[k] = [u ^ MUL[a[k][j]][v] for u, v in zip(a[k], a[i])]
        pivots.append(j)
    free = next((j for j in range(len(a[0])) if j not in pivots), None)
    if free is None:
        return None
    sol = [0]*len(a[0])
    sol[free] = 1
    for j, row in zip(pivots, a):
        sol[j] = row[free]
    return sol


def eval_bi(poly, x, y, derivative=False):
    s = 0
    for a, b, c in poly:
        if derivative and b % 2 == 0:
            continue
        s ^= MUL[MUL[power(x, a)][power(y, b-int(derivative))]][c]
    return s


def lift(poly, t, y, d, deriv):
    g = [y] + [0]*d
    for i in range(1, d+1):
        err = 0
        for a, b, c in poly:
            f = [c]
            for _ in range(a):
                f = multiply(f, [t, 1], i+1)
            for _ in range(b):
                f = multiply(f, g, i+1)
            if i < len(f):
                err ^= f[i]
        g[i] = MUL[err][INV[deriv]]
    xs = tuple(range(d+1))
    return interpolate(xs, [at(g, x ^ t) for x in xs])


def scalar(sets, d, m, stats):
    pairs = [(x, y) for x, row in enumerate(sets) for y in sorted(row)]
    if not pairs:
        return set()
    for w in range(m):
        terms = [(a, b) for b in range(w//d+1) for a in range(w-b*d+1)]
        rows = [[MUL[power(x, a)][power(y, b)] for a, b in terms] for x, y in pairs]
        sol = kernel(rows)
        if sol is not None:
            break
    assert sol is not None
    poly = [(a, b, c) for (a, b), c in zip(terms, sol) if c]
    assert all(not eval_bi(poly, x, y) for x, y in pairs)
    answer = set()
    for t in range(w+1):
        for y in FIELD:
            if eval_bi(poly, t, y):
                continue
            der = eval_bi(poly, t, y, True)
            if not der:
                stats["singular_skips"] += 1
                continue
            g = lift(poly, t, y, d, der)
            stats["scalar_lifts"] += 1
            if sum(at(g, x) in row for x, row in enumerate(sets)) >= m:
                answer.add(g)
    return answer


def projection(z, y):
    return at(y, z)


def predict(g, x):
    return tuple(at(p, x) for p in g)


def vector_interp(xs, ys):
    return tuple(interpolate(xs, col) for col in zip(*ys))


def matches(g, rows):
    return sum(predict(g, x) in row for x, row in enumerate(rows))


def solve(rows, d, m, stats):
    h = len(rows)
    b = len(next(y for row in rows for y in row))
    v = max(map(len, rows))
    assert m*m > 2*d*h*v and len(FIELD) > h*v*b + m
    answers = set()
    for z in FIELD:
        groups = []
        for row in rows:
            bucket = {}
            for y in sorted(row):
                bucket.setdefault(projection(z, y), []).append(y)
            stats["colliding_rows"] += int(any(len(group) > 1 for group in bucket.values()))
            groups.append(bucket)
        projected = [set(bucket) for bucket in groups]
        candidates = scalar(projected, d, m, stats)
        stats["scalar_scans"] += 1
        for g in candidates:
            singles = []
            for x, bucket in enumerate(groups):
                group = bucket.get(at(g, x), [])
                if len(group) == 1:
                    singles.append((x, group[0]))
            if len(singles) <= d:
                stats["short_unique_sets"] += 1
                continue
            xs, ys = zip(*singles[:d+1])
            candidate = vector_interp(xs, ys)
            if matches(candidate, rows) >= m:
                answers.add(candidate)
    return answers


def exhaustive(rows, d, m, stats):
    out = set()
    for xs in combinations(range(len(rows)), d+1):
        for ys in product(*(rows[x] for x in xs)):
            stats["reference_interpolations"] += 1
            candidate = vector_interp(xs, ys)
            if matches(candidate, rows) >= m:
                out.add(candidate)
    return out


def main():
    stats = Counter()
    a = ((3, 5), (11, 6))
    b = ((3, 5), (2, 6))
    c = ((11, 5, 6), (0, 7, 9))
    cases = []
    for keep in (5, 6, 8):
        rows = [{predict(a, x), predict(b, x)} if x < keep
                else {(x, x ^ 1), (x, x ^ 8)} for x in range(8)]
        cases.append((rows, 1, 6, {a, b} if keep >= 6 else set()))
    for keep in (7, 8, 12):
        rows = [{predict(c, x)} if x < keep else {(x, x)} for x in range(12)]
        cases.append((rows, 2, 8, {c} if keep >= 8 else set()))
    cases.append(([set() if x < 2 else {predict(a, x)} for x in range(8)], 1, 6, {a}))
    counts = []
    for rows, d, m, expected in cases:
        truth = exhaustive(rows, d, m, stats)
        assert truth == expected
        result = solve(rows, d, m, stats)
        assert result == truth
        counts.append(len(result))
    assert stats["short_unique_sets"] > 0
    return dict(counts=counts, totals=stats)


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
