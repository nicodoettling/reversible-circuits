"""Q191. Local transform identities for the six-variable block example."""

import json
from fractions import Fraction as Q
from itertools import product
from math import prod

from check_word_frame import dot, energy, rotate, walsh


def small():
    def sign(x):
        bit = (x >> 6) ^ ((x & 7) == 0) ^ ((x & 56) == 0)
        return 1-2*bit

    c = walsh([sign(x) for x in range(128)])
    a, b, v = 1, 10, 10
    other = rotate(c, a, b, v)
    assert other == walsh([sign(x ^ (v if dot(a, x) and dot(b, x) else 0))
                           for x in range(128)])
    return str(Q(energy(other), energy(c)))


def prices():
    m = 64
    c = walsh([-1]+[1]*(m-1))
    assert c == [m-2]+[-2]*(m-1)
    j0, j1, sub = energy(c), 8*m*(m-2), 16*m
    assert 5*j1**2 < sub*(j0-j1)
    assert 5*j1 < j0-sub and j1 > 2*sub
    j = walsh([x**4 for x in c])
    pair = [walsh([(c[i]*c[i ^ d])**2 for i in range(m)]) for d in range(m)]
    signatures = set()
    for a, b in product(range(m), repeat=2):
        quad = walsh([c[i]*c[i ^ a]*c[i ^ b]*c[i ^ a ^ b] for i in range(m)])
        rank = len({0, a, b, a ^ b}).bit_length()-1
        raw = (j0, *(j1 if u else j0 for u in (a, b, a ^ b)), (j0, j1, -sub)[rank])
        for v in range(m):
            signs = (dot(v, a), dot(v, b), dot(v, a ^ b))
            twisted = (j[v], pair[a][v], pair[b][v], pair[a ^ b][v], quad[v])
            predicted = [x-sub*int(v != 0) for x in raw]
            if any(signs):
                predicted[4] = 0
                for i, bit in enumerate(signs, 1):
                    if bit:
                        predicted[i] = 0
            assert tuple(predicted) == twisted
            signatures.add((raw, twisted, signs, bool(v)))

    def score(data):
        j, a, b, c, t = data
        return -j+a+b+c-2*t

    tested = ties = 0
    for blocks in range(1, 4):
        for case in product(signatures, repeat=blocks):
            raw, twisted, flags, active = zip(*case)
            if any(sum(row) % 2 for row in zip(*flags)):
                continue
            if any(all(x == j0 for x in col) for col in list(zip(*raw))[1:4]):
                continue
            s = score([prod(col) for col in zip(*raw)])
            t = score([prod(col) for col in zip(*twisted)])
            assert s+t < 0 and s-t <= 0
            assert (s == t) == all(
                any(all(row[d] == j0 for i, row in enumerate(raw) if i != k)
                    for d in (1, 2, 3)) for k, on in enumerate(active) if on)
            tested += 1
            ties += s == t
    return {"two_cubic_gain_ratio": small(), "block_size": m,
            "local_cases": m**3, "local_signatures": len(signatures),
            "legal_signature_tuples_through_three": tested, "equalities": ties,
            "constants": {"J": j0, "I": j1, "D": sub}}


if __name__ == "__main__":
    print(json.dumps(prices(), indent=2, sort_keys=True))
