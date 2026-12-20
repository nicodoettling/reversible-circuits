"""Small exact checks for Q52 on signed incomplete lists; no secret inputs."""

import json
from fractions import Fraction as F
from itertools import product


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def quadratic(a, v):
    return dot([dot(row, v) for row in a], v)


def psd(a):
    # Return either an exact sum of positive outer products or a negative witness.
    n = len(a)
    for i, row in enumerate(a):
        if row[i] < 0:
            return [], [F(i == j) for j in range(n)]
    pivot = next((i for i in range(n) if a[i][i]), None)
    if pivot is None:
        for i, row in enumerate(a):
            for j, entry in enumerate(row):
                if entry:
                    v = [F(0)] * n
                    v[i], v[j] = F(1), F(-1 if entry > 0 else 1)
                    return [], v
        return [], None
    d = a[pivot][pivot]
    w = [x / d for x in a[pivot]]
    rest = [[a[i][j] - d * x * y for j, y in enumerate(w)]
            for i, x in enumerate(w)]
    parts, v = psd(rest)
    if v is not None:
        v[pivot] -= dot(v, w)
        return [], v
    return [(d, w)] + parts, None


def matrix_check(width, observations):
    n = 2 * width
    # Public reference Gram for the full sign rows in these small examples.
    ref = [[F(int(i == j)) if i < width else F(0) for j in range(width)]
           for i in range(n)]
    for i, j, sign in observations:
        ref[j][i] = F(sign)
    witness = [[dot(u, v) for v in ref] for u in ref]
    grid = 128 * n * n * (width + 1)
    a = [[F(0)] * n for _ in range(n)]
    negative = 0

    def distance():
        return sum((x - y)**2 for row, w in zip(a, witness)
                   for x, y in zip(row, w))

    for step in range(8 * n * n * width * width + 1):
        h = [[F(0)] * n for _ in range(n)]
        pos = next((j for j in range(n) if a[j][j] > width + 1), None)
        fail = next(((i, j, t) for i, j, t in observations if t * a[i][j] < F(1, 2)), None)
        if pos is not None:
            h[pos][pos] = -1
        elif fail:
            i, j, t = fail
            h[i][j] = h[j][i] = F(t, 2)
        else:
            gram = [[x + int(i == j) for j, x in enumerate(row)] for i, row in enumerate(a)]
            parts, v = psd(gram)
            if v is None:
                assert all(sum(d * w[i] * w[j] for d, w in parts) == gram[i][j]
                           for i in range(n) for j in range(n))
                return step, negative
            assert quadratic(gram, v) < 0
            negative += 1
            size = dot(v, v)
            h = [[x * y / size for y in v] for x in v]
        old = distance()
        a = [[F(round(grid * (x + F(y, 2))), grid) for x, y in zip(row, hr)]
             for row, hr in zip(a, h)]
        assert old - distance() >= F(1, 8)
    raise AssertionError("Update limit exceeded")


def moments(n):
    columns = []
    limit = 1 << (2 * (n + 1)**3).bit_length()
    for _ in range(n):
        barred = {0}
        for _ in range(3):
            barred |= {v ^ u for v in barred for u in columns}
        columns.append(next(j for j in range(limit) if j not in barred))
    family = [[(-1)**((j & u).bit_count()) for u in columns] for j in range(limit)]
    vectors = list(product((-1, 0, 1), repeat=n))
    samples = [[dot(v, e) for e in family] for v in vectors]
    for v, xs in zip(vectors, samples):
        assert sum(xs) == 0
        assert sum(x**4 for x in xs) == limit * (3 * dot(v, v)**2 - 2 * sum(a**4 for a in v))
        for w, ys in zip(vectors, samples):
            assert dot(xs, ys) == limit * dot(v, w)
    return dict(vectors=len(vectors), moment_pairs=len(vectors)**2, sign_family=limit)


def main():
    outcomes = []
    for signs in product((-1, 0, 1), repeat=4):
        edges = [(i // 2, 2 + i % 2, t) for i, t in enumerate(signs) if t]
        outcomes.append(matrix_check(2, edges + edges[:1]))
    for signs in ((1,) * 9, (1, -1, 1) * 3, (1, 1, -1, -1, 1, 1, 1, 1, 1)):
        outcomes.append(matrix_check(3, [(i // 3, 3 + i % 3, t) for i, t in enumerate(signs)]))
    parts, v = psd([[F(0), F(2)], [F(2), F(0)]])
    assert not parts and v[0] * v[1] < 0
    assert sum(t[1] for t in outcomes) > 0
    print(json.dumps(dict(cases=len(outcomes), max_steps=max(t[0] for t in outcomes),
                          negative_steps=sum(t[1] for t in outcomes), **moments(4)),
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
