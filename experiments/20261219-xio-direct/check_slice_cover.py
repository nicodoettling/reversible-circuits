"""Exact finite incidence, cover and projection checks for Q67-Q69."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json


def spaces(n):
    levels = [{frozenset([0])}]
    for _ in range(n):
        levels.append({u | frozenset(x ^ y for x in u)
                       for u in levels[-1] for y in range(1 << n) if y not in u})
    return levels


def incidence():
    pairs = 0
    for n in range(2, 6):
        levels = spaces(n)
        for r in range(1, n):
            lower, level, upper = levels[r - 1:r + 2]
            a, b = 2 ** (r + 1) - 1, 2 ** (n - r + 1) - 1
            for u in level:
                up = Counter(w for v in upper if u < v for w in level if w < v)
                down = Counter(w for v in lower if v < u for w in level if v < w)
                # Total two-step paths differ, although each off-diagonal
                # neighbor has exactly one path in either direction.
                assert sum(up.values()) == a * (b // 2)
                assert sum(down.values()) == b * (a // 2)
                for w in level:
                    if w == u:
                        assert (up[w], down[w]) == (b // 2, a // 2)
                    else:
                        assert up[w] == down[w] == int(len(u & w) == 2 ** (r - 1))
                    pairs += 1
    return pairs


def variance():
    checked = 0
    for n, z, ell in [(2, 1, 2), (3, 1, 2), (3, 2, 3)]:
        levels = spaces(n)
        flats = sorted({tuple(sorted(x ^ y for y in u))
                        for u in levels[z] for x in range(1 << n)})
        # Rows indexed by (x,S), columns by affine flats.
        rows = [[i for i, f in enumerate(flats)
                 if x in f and all(x ^ y in s for y in f)]
                for x in range(1 << n) for s in levels[ell]]
        assert len(set(map(len, rows))) == 1
        limit = len(flats) if n == 2 else 2
        for size in range(limit + 1):
            for hits in combinations(range(len(flats)), size):
                mu = Fraction(size, len(flats))
                values = [Fraction(sum(i in hits for i in row), len(row)) for row in rows]
                assert sum(values) == mu * len(rows)
                assert sum((v - mu) ** 2 for v in values) <= (
                    len(rows) * mu * (Fraction(1, 2 ** z) + Fraction(1, 2 ** (ell - z))))
                checked += 1
    return checked


def lifted_law():
    # Three data bits, two tag bits. The initial rank law comes from
    # a uniform two-dimensional direction in the entire space.
    x_space = frozenset(range(8))
    ambients = spaces(3)[2]
    all_dirs = spaces(5)[2]
    ranks = {u: 2 - (len(u & x_space).bit_length() - 1) for u in all_dirs}
    sizes = Counter(ranks.values())
    weights = Counter()
    for s in ambients:
        for rank, count in sizes.items():
            allowed = [u for u in all_dirs if ranks[u] == rank and u & x_space <= s]
            for u in allowed:
                weights[u] += Fraction(count, len(ambients) * len(allowed))
    assert set(weights) == all_dirs and set(weights.values()) == {1}
    return dict(sizes)


def projections():
    bad = Counter()
    for z in (1, 2, 3):
        for u in spaces(4)[z]:
            failures = 0
            for rows in product(range(16), repeat=3):
                if any(x and all((x & r).bit_count() % 2 == 0 for r in rows) for x in u):
                    failures += 1
            assert failures * 8 <= (len(u) - 1) * 4096
            bad[z, failures] += 1
    return sorted([*k, v] for k, v in bad.items())


def labels():
    queries = 0
    for length in range(4):
        for target in combinations(range(8), length):
            for repeats in product((1, 2), repeat=length):
                proposals = [x for x, r in zip(target, repeats) for _ in range(r)]

                def exists(mask, value):
                    nonlocal queries
                    queries += 1
                    flags = sum(1 << i for i, x in enumerate(proposals) if x & mask == value)
                    hits = sum((flags & subset).bit_count() % 2
                               for subset in range(1 << len(proposals)))
                    assert hits * 2 == bool(flags) * (1 << len(proposals))
                    return hits > 0

                found = set()
                for mask in range(7):
                    for value in range(8):
                        if value & ~mask or not exists(mask, value):
                            continue
                        label = value
                        for bit in (1, 2, 4):
                            if mask & bit:
                                continue
                            zero = exists(mask | bit, value)
                            one = exists(mask | bit, value | bit)
                            if zero == one:
                                break
                            if one:
                                label |= bit
                        else:
                            found.add(label)
                assert found == set(target)
    return queries


if __name__ == "__main__":
    print(json.dumps(dict(subspace_pairs=incidence(), relative_variances=variance(),
                          lifted_rank_counts=lifted_law(), projection_histogram=projections(),
                          presence_queries=labels()), indent=2, sort_keys=True))
