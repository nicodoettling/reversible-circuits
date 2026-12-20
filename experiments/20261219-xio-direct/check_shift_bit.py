"""Deterministic arithmetic checks for Q29. No encryption or issuer."""

import json
from collections import Counter
from itertools import product


def high(x, q):
    return int(x % q >= q // 2)


def distance(x, q):
    return min(x % (q // 2), -x % (q // 2))


def grids():
    counts = Counter()
    # Stress the union bound closer to its actual limit than in Q29.
    r, p, g = 2, 64, 4
    q = p*g
    bad = [sum(1 << t for t in range(p)
               if distance(u + t*g, q) <= (r+2)*g)
           for u in range(q)]
    assert max(x.bit_count() for x in bad) == 2*(2*(r+2)+1)
    for u, v in product(range(q), repeat=2):
        good = ((1 << p)-1) ^ (bad[u] | bad[v])
        assert good and good.bit_count() >= p-4*(2*(r+2)+1)
        s = ((good & -good).bit_length()-1)*g
        assert min(distance(u+s, q), distance(v+s, q)) > (r+2)*g
        counts["two_row_grids"] += 1
        counts["positive_first_shift"] += s != 0
    return counts


def signs():
    counts = Counter()
    for r in (3, 7):
        p = 1 << (64*(r+2)-1).bit_length()
        g = 8
        q = p*g
        for u in range(q):
            # One row. Vary all remainders for a legal selected column.
            s = next(t for t in range(0, q, g)
                     if distance(u+t, q) > (r+2)*g)
            for bit, displacement in product((0, 1), range(1-g, g)):
                z = u - bit*(q//2) + displacement
                # Every possible loss on rounding r residues down,
                # subject to divisibility of the resulting representative.
                for loss in range(z % g, r*(g-1)+1, g):
                    rounded = (z+s-loss)//g
                    assert high(rounded, p) ^ high(u+s, q) == bit
                    assert distance(rounded, p) > 1
                    counts["rounding_checks"] += 1
                    counts["wraps"] += not (0 <= z+s-loss < q)
    return counts


def binary_weights():
    counts = Counter()
    r, width = 3, 4
    p = 1 << width
    for row in product(range(p), repeat=r):
        planes = [sum(((v >> t) & 1) << i for i, v in enumerate(row))
                  for t in range(width)]
        for x in range(1 << r):
            overlap = sum((x & m).bit_count() << t
                          for t, m in enumerate(planes))
            exact = sum(v for i, v in enumerate(row) if (x >> i) & 1)
            assert overlap == exact
            assert high(overlap, p) == high(exact, p)
            counts["overlap_checks"] += 1
    return counts


if __name__ == "__main__":
    print(json.dumps(dict(sorted((grids()+signs()+binary_weights()).items())),
                     indent=2))
