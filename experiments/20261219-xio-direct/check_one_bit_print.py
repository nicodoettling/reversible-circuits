"""Finite integer and rounding checks for Q103, not a security test."""

from itertools import product
import json


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def dist(x, mod):
    return min(x % mod, (-x) % mod)


def crossed():
    cases = changes = 0
    for p, width in ((2, 4), (4, 8), (16, 16)):
        q = p * width
        for y, e in product(range(q), range(-width, width + 1)):
            different = 0
            for u in range(width):
                old = (y + u) % q // width
                new = (y + e + u) % q // width
                assert dist(old * width - y, q) < width
                different += old != new
            assert different == abs(e)
            cases += 1
            changes += different
    return dict(cases=cases, changes=changes)


def products():
    # The first and third rows of A sum to the second; all four
    # row patterns below are fixed public test data.
    A = ((1, 0), (1, 1), (0, 1), (1, 0))
    left = (1, 0, 1, 0)
    right = (0, 1, 0, 0)
    rows = (left, (0, 0, 0, 0), (1, 1, 1, 1), (1, 1, 0, 0))
    m, b = len(A), 3
    P, L = 1 << 16, 16
    Q = P * L
    assert P >= 256 * len(rows) * (m + 1) * 2**b
    Z = tuple(tuple(dot(row, col) for col in zip(*A)) for row in rows)
    assert Z[0] == tuple(dot(right, col) for col in zip(*A))
    grid = P // 2**b
    nbits = matched = wraps = 0
    offsets = set()
    residues = (0, 1, L-1, L, Q//8-1, Q//8+2, Q//2, Q-1, 27 * L, Q//3)
    for x, u in product(product(residues, repeat=2), (0, 1, L//2, L-1)):
        ax = [dot(row, x) for row in A]
        exact = [dot(row, x) % Q for row in Z]
        refs = [(v + u) % Q // L for v in exact]
        d = next(a for a in range(P) if all(dist(v + a, grid) > 8*(m+1) for v in refs))
        offsets.add(d)
        bits = [0] * len(rows)
        for t in range(b):
            rounded = [((2**t * v + (u if i % 2 else L-1-u)) % Q) // L
                       for i, v in enumerate(ax)]
            for i, row in enumerate(rows):
                reading = (dot(row, rounded) + 2**t * d) % P
                assert dist(reading, P//2) >= 4*(m+1)
                bits[i] = 2*bits[i] + int(reading >= P//2)
                nbits += 1
                if i == 0:
                    alt = (dot(right, rounded) + 2**t * d) % P
                    assert dist(alt-reading, P) <= m
                    assert (alt >= P//2) == (reading >= P//2)
                    matched += 1
        for value, word in zip(exact, bits):
            wraps += value + L*d >= Q
            assert word == ((value + L*d) % Q) // (Q//2**b)
            assert dist(word * (Q//2**b) - L*d - value, Q) <= Q//2**b
    assert len(offsets) >= 2 and wraps > 0
    return dict(bits=nbits, paired=matched, shifts=len(offsets), wraps=wraps)


def attachment():
    p = 256
    Q, M = p**4, p**3
    A = ((1, 0), (0, 1))
    u = (M - 2, 3)
    errors = tuple(M*(i == 0) - dot(row, u) for i, row in enumerate(A))
    assert errors == (2, -3)
    translated = 0
    for X, a, truth, err in product((0, 1), (0, 1, 7, p-1), (0, 1), (-1, 0, 1)):
        raw = (X*a + p//2*truth + err) % p
        Y = raw - p//2*truth
        delta = Y - X*a
        assert (delta-err) % p == 0
        S = (Q//3, 10)
        x = (1, Q//7)
        S0 = tuple(s - v*X for s, v in zip(S, u))
        xp = tuple(y + v*delta for y, v in zip(x, u))
        assert tuple(s*a-y for s, y in zip(S, x)) == tuple(
            s*a+v*Y-y for s, v, y in zip(S0, u, xp))
        for i, row in enumerate(A):
            assert dist(dot(row, xp) - dot(row, x), Q) <= M + 3*abs(delta)
            assert (M*X*(i == 0) - dot(row, S)
                    == -dot(row, S0) + errors[i]*X)
            translated += 1
    return translated


if __name__ == "__main__":
    print(json.dumps(dict(rounding=crossed(), printer=products(),
                          attachment=attachment()), indent=2, sort_keys=True))
