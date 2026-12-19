"""Arithmetic tests for the Q7 proof: GF(4), no cryptographic primitives."""

import itertools
import json


F = range(4)


def mul(a, b):
    low = a & 1
    high = a >> 1
    w = (low * b) ^ (high * (b << 1))
    return w ^ 7 if w & 4 else w


def power(x, k):
    acc = 1
    for _ in range(k):
        acc = mul(acc, x)
    return acc


def value(p, x):
    acc = 0
    for c in reversed(p):
        acc = mul(acc, x) ^ c
    return acc


def check_spread():
    # Incidence counts c[x] = 4 p_x, total selected blocks g * 16.
    inc = [[4 * a + (y ^ mul(a, x)) for a in F] for x in F for y in F]
    checked = 0
    maximum = 0
    for good in range(1 << 16):
        total = good.bit_count()
        counts = [sum((good >> i) & 1 for i in row) for row in inc]
        assert sum(counts) == 4 * total
        variance = sum((4 * x - total) ** 2 for x in counts)
        assert 4 * variance <= 16 ** 3
        maximum = max(maximum, variance)
        checked += 1
    return dict(block_sets=checked, max_squared_numerator=maximum, denominator=16 ** 3)


def plus(p, q):
    return [a ^ b for a, b in itertools.zip_longest(p, q, fillvalue=0)]


def times(p, q, cap=None):
    size = len(p) + len(q) - 1
    if cap is not None:
        size = min(size, cap)
    out = [0] * size
    for j, a in enumerate(p):
        for k, b in enumerate(q[:max(0, size - j)]):
            out[j + k] ^= mul(a, b)
    return out


def translate(p, a):
    out = [0] * len(p)
    for i, c in enumerate(p):
        for j in range(i + 1):
            if (i & j) == j:
                out[j] ^= mul(c, power(a, i - j))
    return out


def hasse(q, k):
    return [p if (i & k) == k else [0] for i, p in enumerate(q) if i >= k]


def first_nonzero(p):
    return next((j for j, c in enumerate(p) if c), None)


def multiplicity(q, a, y):
    return first_nonzero(translate([value(p, a) for p in q], y))


def series(q, w, cap):
    out = [0]
    for p in reversed(q):
        out = plus(times(out, w, cap), p[:cap])
    return out


def divide(p, denominator, cap):
    # Scalar recurrence instead of parallel geometric-series inversion.
    assert denominator[0]
    out = []
    for i in range(cap):
        c = p[i] if i < len(p) else 0
        for j in range(1, min(i + 1, len(denominator))):
            c ^= mul(denominator[j], out[i - j])
        out.append(mul(c, power(denominator[0], 2)))
    return out


def reconstruct(q, a, y, degree):
    m = multiplicity(q, a, y)
    if not m:
        return None
    s = m & -m
    j = m // s
    assert j & 1
    parts = [q[r::s] for r in range(s)]
    ys = power(y, s)
    piece = next(p for p in parts if multiplicity(p, a, ys) == j)
    g = [translate(p, a) for p in hasse(piece, j - 1)]
    w = [ys]
    while len(w) <= s * degree:
        cap = len(w) * 2
        update = divide(series(g, w, cap), series(hasse(g, 1), w, cap), cap)
        w = plus(w, update)
        assert not any(series(g, w, cap))
    val = value(w, a)
    return next(b for b in F if power(b, s) == val)


def add_root(q, p):
    # Multiply the bivariate polynomial by Y + p(X).
    out = [[0] for _ in range(len(q) + 1)]
    for j, c in enumerate(q):
        out[j] = plus(out[j], times(c, p))
        out[j + 1] = plus(out[j + 1], c)
    return out


def check_roots():
    checked = even = exceptional = 0
    for p in itertools.product(F, repeat=3):
        q = [[1]]
        for m in range(1, 9):
            q = add_root(q, p)
            for cofactor in (None, [1, 1], [1, 2, 1]):
                if tuple(cofactor or []) == p:
                    continue
                q0 = q if cofactor is None else add_root(q, cofactor)
                for a in range(1, 4):
                    y = value(p, a)
                    if cofactor is not None and value(cofactor, a) == y:
                        exceptional += 1
                        assert multiplicity(q0, a, y) > m
                        continue
                    assert multiplicity(q0, a, y) == m
                    assert reconstruct(q0, a, y, 2) == p[0]
                    checked += 1
                    even += m % 2 == 0
    return dict(generic=checked, even=even, exceptional=exceptional)


def compose(a, b):
    return tuple(a[b[i]] for i in range(5))


def inverse(a):
    return tuple(a.index(i) for i in range(5))


def check_five():
    even = [p for p in itertools.permutations(range(5))
            if sum(p[i] > p[j] for i in range(5) for j in range(i + 1, 5)) % 2 == 0]
    unit = even[0]
    total = 0
    for a in even[1:]:
        cls = {compose(c, compose(a, inverse(c))) for c in even}
        generated = {unit}
        while True:
            bigger = generated | {compose(c, g) for c in cls for g in generated}
            if bigger == generated:
                break
            generated = bigger
        assert generated == set(even)
        for b in even[1:]:
            assert any(compose(b, c) != compose(c, b) for c in cls)
            total += 1
    return dict(pairs=total, generating_classes_checked=len(even) - 1)


if __name__ == "__main__":
    print(json.dumps(dict(spread=check_spread(), roots=check_roots(),
                          programs=check_five()), indent=2))
