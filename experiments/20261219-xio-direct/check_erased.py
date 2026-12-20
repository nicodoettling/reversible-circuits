"""Finite public-table identities for Q51. No cryptographic instances."""

import json
from itertools import product


def anchors():
    tables = list(product(range(2), repeat=4))
    total = 0
    for g, h, u in product(tables, repeat=3):
        for c, d in product(range(2), repeat=2):
            w = [a ^ b ^ ((c ^ d) & j) for a, b, j in zip(g, h, u)]
            for bit in (0, 1):
                if bit not in u:
                    continue
                j = u.index(bit)
                for i, t in enumerate(u):
                    if t == bit:
                        assert (g[i] ^ g[j] ^ h[i] ^ h[j]) == (w[i] ^ w[j])
                        a = g[j] ^ (c & bit)
                        assert a ^ h[i] ^ h[j] ^ w[i] ^ w[j] == g[i] ^ (c & bit)
            total += 1
    return total


def residual(row, basis, p):
    value = list(row)
    for pivot, other in basis:
        a = value[pivot]
        value = [(x - a * y) % p for x, y in zip(value, other)]
    return tuple(value)


def project(rows, positive, p, dimension):
    basis = []
    for mark, tests in zip(positive, rows):
        if not mark:
            continue
        for row in tests:
            v = residual(row, basis, p)
            if any(v):
                j = next(i for i, a in enumerate(v) if a)
                scale = pow(v[j], -1, p)
                basis.append((j, [(a * scale) % p for a in v]))

    pending = [residual(v, basis, p) for tests in rows for v in tests]
    pending = [v for v in pending if any(v)]
    maps = []
    while pending:
        values = [0] * len(pending)
        coefficients = []
        for j in range(dimension):
            def cost(c):
                return sum(1 if any(v[j + 1:]) else p * ((a + c * v[j]) % p == 0)
                           for v, a in zip(pending, values))
            c = min(range(p), key=cost)
            coefficients.append(c)
            values = [(a + c * v[j]) % p for v, a in zip(pending, values)]
        remaining = [v for v, a in zip(pending, values) if not a]
        assert p * len(remaining) <= len(pending)
        pending = remaining
        maps.append(coefficients)

    def dot(v, w):
        return sum(x * y for x, y in zip(v, w)) % p

    units = [residual([int(i == j) for i in range(dimension)], basis, p)
             for j in range(dimension)]
    images = [[dot(unit, w) for unit in units] for w in maps]
    assert [all(not dot(v, w) for v in tests for w in images)
            for tests in rows] == positive
    return len(maps)


def scores(edges, target, dimension, bound):
    # Integer units of 1/(2(r+1)); r=3 throughout.
    u = [0] * dimension
    width = 8 * bound
    for step in range(16 * dimension * bound**2 + 1):
        for edge, bit in zip(edges, target):
            sign = 2 * bit - 1
            if sign * sum(u[i] for i in edge) < 4:
                for i in edge:
                    u[i] = min(width, max(-width, u[i] + sign))
                break
        else:
            return step
    raise AssertionError("Exceeded the score bound")


def tables():
    dimension = 7
    full = [(0, a, b, c) for a, b, c in product((1, 2), (3, 4), (5, 6))]
    sublists = [[], full, full[::2] + [full[0]], full[1:6]]
    projections = updates = highest = longest = 0
    for edges in sublists:
        for labeling in product(range(2), repeat=6):
            def forms(edge, kind):
                if kind == "all_equal":
                    a, b, c = edge[1:]
                    return [[int(i in pair) for i in range(dimension)]
                            for pair in ((a, b), (a, c), (b, c))]
                if kind == "and":
                    return [[int(i == j or i == 0) for i in range(dimension)]
                            for j in edge[1:]]
                return [[(-1 if i == 0 else int(i in edge)) % 5
                         for i in range(dimension)]]

            weights = [sum(labeling[j-1] for j in e[1:]) for e in edges]
            for kind, p, desired in (("and", 2, (3,)), ("exactly_one", 5, (1,)),
                                      ("all_equal", 2, (0, 3))):
                rows = [forms(edge, kind) for edge in edges]
                bits = [x in desired for x in weights]
                highest = max(highest, project(rows, bits, p, dimension))
                projections += 1
            for cut in (1, 2, 3):
                bits = [int(x >= cut) for x in weights]
                longest = max(longest, scores(edges, bits, dimension,
                                              max(2, 2 * cut - 1)))
                updates += 1
    assert highest >= 2
    return dict(projections=projections, max_columns=highest,
                score_tables=updates, max_updates=longest)


if __name__ == "__main__":
    print(json.dumps(dict(anchor_cases=anchors(), **tables()), sort_keys=True, indent=2))
