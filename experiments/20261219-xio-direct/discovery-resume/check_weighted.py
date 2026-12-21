"""Finite arithmetic, closure, and color-pair accounting checks for Q137."""

from collections import Counter
from itertools import permutations, product
from math import lcm, prod
import json


def moduli(b):
    a = 1
    result = []
    for i in range(2, 2*b + 5):
        if a % i:
            result = [p for p in result if i % p]
            result.append(i)
            a = lcm(a, i)
    assert prod(result) == a > 2**(b + 1)
    return result, a


def crt(out):
    for b in range(1, 15):
        mods, k = moduli(b)
        basis = [pow(k//p, -1, p) * (k//p) for p in mods]
        for s in range(-2**b + 1, 2**b):
            h = sum((s % p) * weight for p, weight in zip(mods, basis))
            assert 0 <= h < k*sum(mods)
            assert (h - s) % k == 0
            assert (0 < h % k < k//2) == (s > 0)
            out["centered_counts"] += 1
    for x, y in product(range(-16, 16), repeat=2):
        weights = (1, 2, 4, 8, -16)
        terms = [v*w for i, v in enumerate(weights) for j, w in enumerate(weights)
                 if (x >> i) & (y >> j) & 1]
        assert sum(terms) == x*y
        for p in moduli(10)[0]:
            # The signed product is supplied as separate positive cycle powers.
            shift = sum(c % p for c in terms) % p
            assert shift == x*y % p
            for t in range(1, p):
                assert ((p-t+shift) % p == 0) == (x*y % p == t)
                out["signed_residues"] += 1


def closure(out):
    for mask in range(1 << 12):
        neighborhoods = [(mask >> (3*i)) & 7 for i in range(4)]
        queue = [7]
        for y in queue:
            for z in neighborhoods:
                new = y & z
                if new and new not in queue:
                    queue.append(new)
        found = {y for y in queue if any(y & z == y for z in neighborhoods)}
        actual = set()
        for y in range(1, 8):
            x = [z for z in neighborhoods if y & z == y]
            if x and not any(all(z & (1 << j) for z in x)
                             for j in range(3) if not y & (1 << j)):
                actual.add(y)
        assert found == actual
        out["closure_graphs"] += 1


def colors(weights):
    result = []
    for h in sorted(set(weights.values())):
        batches = []
        incident = Counter()
        for x, y in sorted(e for e, v in weights.items() if v == h):
            incident[0, x] += 1
            incident[1, y] += 1
            for batch in batches:
                if all(x != a and y != b for a, b in batch):
                    break
            else:
                batch = []
                batches.append(batch)
            batch.append((x, y))
        assert len(batches) < 2 * max(incident.values())
        result.extend((h, batch) for batch in batches)
    return result


def candidates(out):
    # Asymmetric cut, Z=4,R=2,U=2,V=4. Candidate false pairs can share
    # sources and targets with other colors; true pairs cannot.
    for table in permutations(range(8)):
        graph = {((j//2, v//4), (j%2, v%4)) for j, v in enumerate(table)}
        left = {e: 1 << ((3*e[0] + e[1]) % 3) for e, f in graph}
        right = {f: 1 << ((f[0] + f[1]) % 3) for e, f in graph}
        lc, rc = colors(left), colors(right)
        seen = set()
        hits = set()
        price = 0
        for (h, xs), (k, ys) in product(lc, rc):
            pairs = set(product(xs, ys))
            assert len({(z, r) for (z, u), (r, w) in pairs}) == len(pairs)
            assert len({(u, w) for (z, u), (r, w) in pairs}) == len(pairs)
            assert not seen.intersection(pairs)
            seen.update(pairs)
            hits.update(graph.intersection(pairs))
            price += h*k*(len(xs)+len(ys))
        assert hits == graph
        assert seen == set(product(left, right))
        assert price == (sum(left.values()) * sum(k for k, _ in rc)
                         + sum(right.values()) * sum(h for h, _ in lc))
        out["asymmetric_permutations"] += 1
        out["false_candidates"] += len(seen - graph)


if __name__ == "__main__":
    counts = Counter()
    crt(counts)
    closure(counts)
    candidates(counts)
    print(json.dumps(counts, sort_keys=True, indent=2))
