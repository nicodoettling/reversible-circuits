"""Small exact checks for Q171: mixed derivatives and prefix spans."""

import json
from fractions import Fraction as F
from itertools import product


def rank(rows):
    basis = {}
    for row in rows:
        a = list(map(F, row))
        for i in range(len(a)):
            t = a[i]
            if not t:
                continue
            if i not in basis:
                basis[i] = [v / t for v in a]
                break
            a = [v - t * w for v, w in zip(a, basis[i], strict=True)]
    return len(basis)


def indicators(value, size):
    return [int(i == value) for i in range(size)]


def example():
    left, right, keep = [], [], []
    mass = 0
    bias, r = F(1, 8), F(1, 32)
    for x, y, z in product(range(3), repeat=3):
        left.append(indicators(3*x+y, 9) + indicators(z, 3))
        right.append(indicators(x, 3) + indicators(3*y+z, 9))
        f, g = int(y == x == 0), int(y == 0 and z < 2)
        keep.append(f == g)
        for slope in (-r*f, r*g):
            mass += (1 + slope*slope - 2*bias*slope)/2
    both = [a+b for a, b in zip(left, right, strict=True)]
    null = []
    for rows in (left, right, both):
        protected = [a for a, flag in zip(rows, keep, strict=True) if flag]
        null.append(rank(rows) - rank(protected))
    assert null == [0, 0, 1]
    assert mass == 27 - 3*bias*r + F(9, 2)*r*r < 27
    return {"protected": sum(keep), "derivative_dimensions": null,
            "average_mass": str(mass)}


def prefix_spans():
    # The binary tensor has different ranks in different orders.
    orders = [(0, 1, 2, 3), (0, 2, 1, 3), (2, 0, 3, 1)]
    samples = list(product(range(2), repeat=2))
    ans = []
    for order in orders:
        table = []
        for u in samples:
            row = []
            for v in samples:
                t = dict(zip(order, u+v, strict=True))
                row.append(int(t[0] == t[1] and t[2] == t[3]))
            table.append(row)
        values = [[sum(a*(i**x)*(j**y) for a, (x, y) in zip(row, samples, strict=True))
                   for i, j in product((1, 3), repeat=2)] for row in table]
        assert rank(values) == rank(table)
        ans.append(rank(values))
    assert ans == [1, 4, 4]
    return ans


def cost_identity():
    count = 0
    for m in (1, 2, 4, 8):
        lam = F(1, 4*m)
        for a, b, u, v in product(range(-2, 3), repeat=4):
            g, h = lam*(a-u), lam*(b-v)
            actual = a*a + b*b + g*g + h*h - 2*lam*(a*g + b*h)
            predicted = (1-lam*lam)*(a*a + b*b) + lam*lam*(u*u + v*v)
            assert actual == predicted
            count += 1
    return count


if __name__ == "__main__":
    print(json.dumps({"two_layouts": example(), "prefix_ranks": prefix_spans(),
                      "motion_cost_identities": cost_identity()}, indent=2))
