"""Deterministic small checks for Q21. No primitive or security experiments."""

import json
from collections import Counter
from itertools import product


def span(basis):
    out = [0]
    for v in basis:
        out += [x ^ v for x in out]
    return out


def bases(n, d):
    if not d:
        yield ()
        return
    for shorter in bases(n, d - 1):
        inside = span(shorter)
        for v in range(1, 1 << n):
            if v not in inside:
                yield shorter + (v,)


def bit(f, x):
    return (f >> x) & 1


def parity(f, xs):
    y = 0
    for x in xs:
        y ^= bit(f, x)
    return y


def lifts():
    # Project four varying bits onto x and d. The last output additionally
    # has an arbitrary affine summand, which drops out of every pool.
    affine = 0
    for mask, bias, z in product(range(16), range(2), range(4)):
        assert sum(((mask & (z + 4*w)).bit_count() ^ bias) & 1
                   for w in range(4)) % 2 == 0
        affine += 1
    counts, parities = [], 0
    for u in (0, 1):
        nx = 2 + u
        target = (1 << (2-u)) - 1
        hist = Counter()
        for basis in bases(4, 4):
            flat = span(basis)
            if len({flat[4*w] >> nx for w in range(4)}) != target + 1:
                continue
            # One fixed section: smallest w, then the remaining kernel
            # direction when u=1. Try every selector bias.
            for bias in range(target + 1):
                ids = [tuple(flat[z+4*w] & ((1 << nx)-1) for w in range(4)
                             if (flat[z+4*w] >> nx) ^ bias == target)
                       for z in range(4)]
                assert all(len(group) == 1 << u for group in ids)
                assert len(set().union(*ids)) == 1 << nx
                matrix = tuple(ids[z][0] ^ ids[0][0] for z in (1, 2))
                if u:
                    matrix += (ids[0][1] ^ ids[0][0],)
                hist[matrix] += 1
        # The remaining x translation is uniform independently of the
        # displayed linear part. Check all resulting affine injections.
        assert set(hist) == set(bases(nx, nx))
        assert len(set(hist.values())) == 1
        counts.append([len(hist), hist.total(), next(iter(hist.values()))])
        for matrix in hist:
            image = span(matrix)
            for x0 in range(1 << nx):
                for f in range(1 << (1 << nx)):
                    for z in range(4):
                        values = [image[z+4*l] ^ x0 for l in range(1 << u)]
                        actual = 0
                        for w in range(4):
                            # x on selector solutions, plus a nonzero
                            # linear extension on the other coordinates.
                            x = values[w % (1 << u)] ^ (w >> u)
                            t = (z ^ w).bit_count() & 1
                            actual ^= t ^ (bit(f, x) if w >> u == 0 else 0)
                        assert actual == parity(f, values)
                        parities += 1
    return affine, counts, parities


def flags():
    spaces = [sorted({tuple(sorted(span(b))) for b in bases(3, d)})
              for d in range(4)]
    checks = restricted = 0
    for d, e in product(range(4), repeat=2):
        if d >= e:
            continue
        small, large = spaces[d], spaces[e]
        rows = [[i for i, sub in enumerate(small) if set(sub) <= set(big)]
                for big in large]
        # Verify the variance bound with integer arithmetic for all
        # indicator functions in the small Grassmannians.
        for source, target, edge in [
                (small, large, rows),
                (large, small, [[j for j, r in enumerate(rows) if i in r]
                                for i in range(len(small))])]:
            m, n, k = len(source), len(target), len(edge[0])
            assert all(len(row) == k for row in edge)
            for labels in range(1 << m):
                total = labels.bit_count()
                lhs = sum((m * sum(bit(labels, i) for i in row) - k * total)**2
                          for row in edge)
                assert (1 << (e-d)) * lhs <= n*k*k*total*(m-total)
                checks += 1
        for direction in small:
            cosets = {tuple(sorted(x ^ v for v in direction)) for x in range(8)}
            for bigger in large:
                if set(direction) <= set(bigger):
                    for f in range(256):
                        assert parity(f, bigger) == \
                            sum(parity(f, c) for c in cosets
                                if set(c) <= set(bigger)) % 2
                        restricted += 1
    return checks, restricted


def integrate():
    # One missing basis direction: two anchor values. No linearity
    # of the labels. Also use non-coordinate steps and nonzero origins.
    steps = (3, 5, 9)
    addresses = span(steps + (1,))
    assert len(set(addresses)) == 16
    checks = 0
    for f in range(1 << 16):
        for i, x in enumerate(addresses):
            current = 6 ^ (i >> 3)
            value = bit(f, current)
            for j, step in enumerate(steps):
                if i >> j & 1:
                    value ^= bit(f, current) ^ bit(f, current ^ step)
                    current ^= step
            assert current == 6 ^ x and value == bit(f, 6 ^ x)
            checks += 1
    return checks


def constants():
    for t in range(192, 1025):
        assert ((1 << 64)*(8*t+1)+2) <= (1 << (2*t-3*t//2))
        assert (9**2)**(8*t) * 2**(4*t) <= (2*8**2)**(8*t)
    return 1025-192


if __name__ == "__main__":
    affine, hist, queries = lifts()
    variance, nested = flags()
    print(json.dumps({"affine": affine, "hist": hist, "queries": queries,
                      "variance": variance, "nested": nested,
                      "integrated": integrate(), "constants": constants()}))
