"""Finite check of whole-path and conditional thinning with a fourth-moment objective."""

import json
from fractions import Fraction as Q
from itertools import combinations, product

from check_word_filter import score_direct, table
from check_word_refit import D, GATES, H
from word_filter import act
from word_quadrature import sparse_paths


def mask(path):
    value = 0
    for i in path:
        value ^= (0, 15, 10, 12, 8)[i]
    return value


def features(m):
    # All pair images are affine combinations of these ten indicators.
    bits = [(m >> i) & 1 for i in range(4)]
    return bits+[x*y for x, y in combinations(bits, 2)]


def check():
    suffix = [[1]+[0]*15]
    for _ in range(H):
        suffix.append([sum(suffix[-1][m ^ mask((i,))] for i in range(D))
                       for m in range(16)])
    paths = list(product(range(D), repeat=H))
    coords = list(map(features, range(16)))
    destinations = []
    for path in paths:
        dest = []
        for x in range(8):
            y = x
            for i in path:
                y = act(y, GATES[i])
            assert y == x ^ (4*((mask(path) >> (x & 3)) & 1))
            dest.append(y)
        destinations.append(dest)
    actions = [destinations[next(i for i, w in enumerate(paths) if mask(w) == m)]
               for m in range(16)]

    stats = []
    for posterior in (False, True):
        supports = []
        gains = []
        calls = 0
        for index in range(16):
            truth = table(index)
            sq = [Q(4-2*(m ^ index).bit_count(), 4)**2 for m in range(16)]
            density = [s if posterior else Q(1) for s in sq]

            def joints(prefix):
                nonlocal calls
                calls += 1
                shift = mask(prefix)
                counts = suffix[H-len(prefix)]
                w = [counts[shift ^ m]*density[m] for m in range(16)]
                return (sum(w), [sum(x*v for x, v in zip(w, col)) for col in zip(*coords)],
                        sum(x*s*s for x, s in zip(w, sq)))

            reduced = sparse_paths(H, D, joints)
            assert all(x > 0 and density[mask(w)] > 0 for w, x in reduced.items())
            supports.append(len(reduced))
            # Directly enumerate the original probability law for comparison.
            full = [Q(0)]*16
            small = [Q(0)]*16
            for w in paths:
                s = score_direct([GATES[i] for i in reversed(w)], truth)**2
                assert s == sq[mask(w)]
                full[mask(w)] += s if posterior else 1
            full = [Q(x, sum(full)) for x in full]
            for w, v in reduced.items():
                small[mask(w)] += v
            difference = [y-x for x, y in zip(full, small)]
            for a, b in product(range(8), repeat=2):
                counts = [0]*64
                for perm, v in zip(actions, difference):
                    counts[8*perm[a]+perm[b]] += v
                assert not any(counts)
            assert not sum(v*s for v, s in zip(difference, sq))
            gain = sum(v*s*s for v, s in zip(difference, sq))
            assert gain >= 0
            gains.append(gain)
        stats.append({"posterior": posterior, "supports": supports,
                      "prefix_calls": calls, "strict_fourth_gains": sum(g > 0 for g in gains),
                      "max_fourth_gain": str(max(gains))})
    return {"runs": stats, "pair_entries": 2*16*8**4,
            "direct_paths": 2*16*len(paths)}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))
