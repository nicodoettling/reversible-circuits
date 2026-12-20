"""Q36 stopping inequalities and Q37 finite pattern bookkeeping."""

from collections import Counter
from itertools import combinations, product
from math import comb
import json


def stopping(counts):
    for a in range(2, 60):
        def v(d):
            return a*a - max(a-d, 0)**2
        for d in range(a):
            for target in range(3*a+1):
                assert v(target)-v(d) <= 2*(a-d)*(target-d) - (d != target)
                counts["tangent_bounds"] += 1
                if target > a:
                    counts["overshoots"] += 1


def cycles(counts):
    for n in range(3, 32):
        def distance(u, v):
            return min((u-v) % n, (v-u) % n)
        for x, y, z, b in product(range(n), repeat=4):
            if distance(x, z) != 1:
                continue
            d = distance(x, y)
            if distance(z, y) != d-1:
                continue
            assert distance(z, y)+distance(x, b) <= d+distance(z, b)
            counts["partner_swaps"] += 1


def patch(counts):
    # Three-letter cyclic group, all adjacent factorizations.
    for length in (2, 3, 4):
        def prefixes(w):
            out = [0]
            for a in w:
                out.append((out[-1]+a) % 3)
            return tuple(out[1:])
        for w in product(range(3), repeat=length):
            for i in range(length-1):
                for z in (1, 2):
                    other = list(w)
                    other[i] = (other[i]+z) % 3
                    other[i+1] = (other[i+1]-z) % 3
                    p, q = prefixes(w), prefixes(other)
                    assert [k for k in range(length) if p[k] != q[k]] == [i]
                    cost = 0
                    for j, new in product(range(length-1), range(3)):
                        a = p[:j]+(new,)+p[j+1:]
                        b = q[:j]+(new,)+q[j+1:]
                        cost += sum(x != y for x, y in zip(a, b))
                    assert cost == 3*(length-2)
                    counts["benchmark_edges"] += 1


def extensions(counts):
    # Keep r named coordinates. Ordered pair of unordered supports,
    # including empty, repeated and overlapping supports.
    for r in range(5):
        def types(h):
            sets = [v for k in range(3) for v in combinations(range(h), k)]
            out = Counter()
            for a, b in product(sets, repeat=2):
                new = sorted((set(a) | set(b)) - set(range(r)))
                names = {x: j+r for j, x in enumerate(new)}
                key = tuple(tuple(names.get(x, x) for x in t) for t in (a, b))
                out[(len(new), key)] += 1
            return out
        base = [types(r+u) for u in range(5)]
        for h in range(r+4, 17):
            seen = types(h)
            for u, typ in seen:
                assert seen[u, typ] == base[u][u, typ]*comb(h-r, u)
                counts["extension_classes"] += 1
            counts["labeled_extensions"] += sum(seen.values())


def main():
    counts = Counter()
    for test in (stopping, cycles, patch, extensions):
        test(counts)
    print(json.dumps(dict(sorted(counts.items())), indent=2))


if __name__ == "__main__":
    main()
