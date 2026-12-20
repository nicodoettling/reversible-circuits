"""Arithmetic checks for Q30; no cryptographic operations."""

import json
from collections import Counter
from itertools import combinations, product


def maps():
    counts = Counter()
    a, b = 3, 4
    rows = range(1 << a)
    images = [[sum(((x & m).bit_count() & 1) << j
                   for j, m in enumerate(matrix))
               for x in rows]
              for matrix in product(rows, repeat=b)]
    for size in range(1, 4):
        for close in combinations(rows, size):
            hits = [0]*len(rows)
            for vector in images:
                marks = {vector[x] for x in close}
                for i in rows:
                    hits[i] += vector[i] in marks
            for i in rows:
                if i in close:
                    assert hits[i] == len(images)
                else:
                    assert hits[i]*(1 << b) <= size*len(images)
                    counts["outside"] += 1
                counts["bucket_events"] += len(images)
    return counts


def distance(z, p):
    return min(z % (p//2), -z % (p//2))


def shifts():
    counts = Counter()
    t, D, g = 16, 2, 4
    p = 64*t*D
    q = p*g
    close = [distance(x, q) <= 2*t*g for x in range(q)]
    for frac in range(g):
        band = sum(close[frac::g])
        assert band <= 2*(4*t+1)
        assert band*D*D <= D*p
    for x in range(q):
        for hits in ([t] if close[x] else range(t//8)):
            shifted = distance(x + 8*g*hits, q)
            if close[x]:
                assert shifted >= 6*t*g
                counts["near"] += 1
            else:
                assert shifted > t*g
                counts["far"] += 1
    return counts


def balanced():
    counts = Counter()
    p, R = 4, 8
    mask = (1 << R)-1
    complement = (1 << (3*R))-1

    def extend(z):
        return z | ((z ^ complement) << (3*R))

    for x, y in product(range(1 << R), repeat=2):
        X = extend(x | (x << R))
        Y = extend((mask ^ y) | (y << (2*R)))
        overlap = (x & y).bit_count()
        dist = (X ^ Y).bit_count()
        assert X.bit_count() == Y.bit_count() == 3*R
        assert dist == 2*R+4*overlap
        bit = int(dist % (4*p) >= 2*p)
        assert bit == int(overlap % p >= p//2)
        counts["balanced_pairs"] += 1
        counts["ones"] += bit
    return counts


if __name__ == "__main__":
    print(json.dumps(dict(sorted((maps()+shifts()+balanced()).items())), indent=2))
