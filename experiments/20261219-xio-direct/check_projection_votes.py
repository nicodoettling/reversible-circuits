"""Finite public arithmetic for Q87. No publisher or security experiment."""

import json
from itertools import combinations, permutations, product
from collections import Counter
from math import comb


def subset_moments():
    cases = 0
    for k in range(2, 8):
        for w in range(k + 1):
            subsets = list(combinations(range(k), w))
            for g in product((-1, 0, 1), repeat=k):
                total = sum(g)
                squares = sum(v * v for v in g)
                observed = sum(sum(g[i] for i in sub) ** 2 for sub in subsets)
                scaled = observed * k * (k - 1)
                exact = w * ((w - 1) * total**2 + (k - w) * squares)
                assert scaled == len(subsets) * exact
                assert k * k * observed <= len(subsets) * (
                    w * w * total**2 + k * w * squares
                )
                cases += 1
    return cases


def protected_subsets():
    cases = 0
    for m in range(2, 8):
        for a in range(1, m):
            # One representative for each orbit of a marked set under
            # independent permutations inside and outside the protected set.
            for w in range(a + 1):
                for v in range(m - a + 1):
                    counts = Counter()
                    for p in permutations(range(m)):
                        f = frozenset(p[:w])
                        k = f.union(p[a:a + v])
                        counts[k, f] += 1
                    assert len(counts) == comb(m, w + v) * comb(w + v, w)
                    assert len(set(counts.values())) == 1
                    cases += 1
    return cases


def root_distances():
    cases = 0
    for h in (1, 2, 4, 8, 16, 32):
        def root(i):
            return max(0, h - abs(i))

        domain = range(-h, h + 1)
        mass = sum(root(i) ** 2 for i in domain)
        assert 3 * mass == h * (2 * h**2 + 1)
        assert sum((root(i) - root(i - 1)) ** 2 for i in domain) == 2 * h
        overlaps = []
        for s in range(2 * h + 2):
            overlap = sum(root(i) * root(i - s) for i in domain)
            assert 2 * (mass - overlap) <= 2 * h * s**2
            overlaps.append(overlap)
        for x, y in product(overlaps, repeat=2):
            assert mass**2 - x * y <= mass * (2 * mass - x - y)
            cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({
        "subset_moments": subset_moments(),
        "protected_subsets": protected_subsets(),
        "root_distances": root_distances(),
    }, sort_keys=True))
