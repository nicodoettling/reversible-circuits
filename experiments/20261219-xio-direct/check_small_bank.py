"""Finite arithmetic for Q100-Q101, not tests of security or of assumptions."""

from collections import Counter
from itertools import product
import json


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def bits(x, n):
    return tuple((x >> i) & 1 for i in range(n))


def subset_and_constraint():
    # Two groups of two rows with first positions 0 and 2.
    # Check the free-box translation bound directly on these small sums.
    T = 4
    box = range(-T // 2, T // 2)
    vectors = list(product((0, 1), repeat=2))
    good = count = both = 0
    for A in product(vectors, repeat=4):
        count += 1
        columns = tuple(zip(*A))
        sums = [(c, tuple(dot(col, c) for col in columns))
                for c in product((0, 1), repeat=4)]
        vital = [i for i in range(4)
                 if {y for c, y in sums if not c[i]}.isdisjoint(
                     {y for c, y in sums if c[i]})]
        assert 2 ** len(vital) <= len({y for c, y in sums})
        overlaps = [A[i] == (0, 0) or A[i] == A[i + 1] for i in (0, 2)]
        if not any(overlaps):
            continue
        good += 1
        both += all(overlaps)
        laws = []
        for b in (0, 1):
            values = Counter()
            for u, v, w in product(box, repeat=3):
                weights = (u, v, b - u, w)
                assert weights[0] + weights[2] == b
                values[tuple(dot(col, weights) for col in columns)] += 1
            laws.append(values)
        missing = sum((laws[0] - laws[1]).values())
        assert missing * T <= 2 * T**3
    return dict(lists=count, overlap=good, both=both)


def two_scales():
    p = 1 << 14
    Q, M = p**4, p**3
    S = (Q // 7, Q // 5)
    H = (-3, 5, -2)
    z = (1, 0, 1)
    E = ((1, -3), (2, 1), (-1, 2))
    E1 = ((1, 2), (-2, -1))
    readings = switched = 0
    for scaled, active, a, x, f, A in product(
            (False, True), (0, 1), (0, 1), product((0, 1), repeat=2),
            product((0, 1), repeat=2), (0, 3, p - 1)):
        W = ((3, 1), (1, 0 if scaled else p), (2, 0))
        K = [dot(S, col) + h for col, h in zip(W, H)]
        L = [[-z[i] * S[j] + E[i][j] + M * (i == 0 and j == 1) * active
              for j in range(2)] for i in range(3)]
        R = [(int(a == 0), 2, -1), (int(a == 1), -1, 3)]
        zp = [dot(row, z) for row in R]
        Lp = [[dot(row, col) + E1[i][j] for j, col in enumerate(zip(*L))]
              for i, row in enumerate(R)]
        coeff = [h + scaled * p * t for h, t in zip((1, -2, 3), (-1, 2, 1))]
        mix = [dot(col, coeff) for col in zip(*W)]
        assert M * mix[1] % Q == M
        B, P, F = Q // 3, Q // 9, -5
        C = dot(K, coeff) + P * A + F
        V = (mix[0], mix[1] - B * A)
        P1 = P + S[1] * B
        assert C == dot(S, V) + P1 * A + dot(H, coeff) + F
        for i in range(2):
            ee = [dot(R[i], col) + E1[i][j] for j, col in enumerate(zip(*E))]
            assert Lp[i] == [-zp[i] * S[j] + ee[j] + M * active * (i == a and j == 1)
                             for j in range(2)]
            d0 = 2 - 3 * i
            row = M * x[i] + d0 + Lp[i][1] * B - zp[i] * P
            if active:
                assert row == (M * x[i] * (i != a) + d0 - zp[i] * P1
                               + (ee[1] + M * (i == a)) * (B + x[a]) - ee[1] * x[a])
                switched += 1
            err = 1 - 2 * i
            raw = (x[i] * A + p // 2 * f[i] + err) % p
            value = (M * raw - row * A - dot(Lp[i], V) - zp[i] * C) % Q
            resid = (M * err - d0 * A - dot(ee, mix) - M * active * (i == a) * mix[1]
                     - zp[i] * (dot(H, coeff) + F))
            assert value == (Q // 2 * f[i] + resid) % Q
            assert (Q // 4 <= value < 3 * Q // 4) == f[i]
            readings += 1
    return dict(readings=readings, switched=switched)


def direct():
    p = 1 << 14
    Q, M = p**4, p**3
    width = Q.bit_length() - 1
    powers = tuple(1 << j for j in range(width))
    t = Q // 7
    u = tuple(t * v for v in powers) + tuple(-v for v in powers)
    abscissa = (Q - 2, 5, 0, 9, Q // 3)
    eta = (1, 2, -2, -1, 0)
    xi = (2, -3, 1, 4)
    v = (1 + p * 3, -2 - p)
    H = [(i % 7 - 3, 1 - i % 3) for i in range(len(u))]
    L = [[a * b + h for b, h in zip(v, row)] for a, row in zip(u, H)]
    alpha = (-2, 1)
    F = [i % 3 - 1 for i in range(len(u))]
    P = [Q // (i + 2) for i in range(len(u))]
    count = pos = neg = 0
    for proof, c, a, x, truth, A in product(
            (0, 1), (0, 1), (0, 1), product((0, 1), repeat=2),
            product((0, 1), repeat=2), (0, 3, p - 1)):
        y = [(q * t + err - c * M * (i == 0)) % Q
             for i, (q, err) in enumerate(zip(abscissa, eta))]
        rows = []
        errors = []
        for i in range(1, 5):
            w = proof * (i % 2)
            ax = (abscissa[i] + w * abscissa[0]) % Q
            ay = (y[i] + w * y[0] + xi[i - 1]) % Q
            row = bits(ax, width) + bits(ay, width)
            rows.append(row)
            error = eta[i] + w * eta[0] + xi[i - 1]
            errors.append(error)
            assert (dot(row, u) - c * M * w + error) % Q == 0
        C = [dot(l, alpha) + s * A + f for l, s, f in zip(L, P, F)]
        for i in range(2):
            R = (2, -1, proof * (a == i) - 2, 1 - i)
            zp = [dot(R, col) for col in zip(*rows)]
            rho = dot(R, errors)
            hit = c * proof * (i == a)
            assert (dot(zp, u) - M * hit + rho) % Q == 0
            d0, err = 3 * i - 2, 1 - 2 * i
            raw = (x[i] * A + p // 2 * truth[i] + err) % p
            row = M * x[i] + d0 - dot(zp, P)
            value = (M * raw - row * A - dot(zp, C)) % Q
            residual = (M * err - d0 * A - (M * hit - rho) * dot(v, alpha)
                        - dot(zp, [dot(h, alpha) + f for h, f in zip(H, F)]))
            assert value == (Q // 2 * truth[i] + residual) % Q
            assert (Q // 4 <= value < 3 * Q // 4) == truth[i]
            count += 1
            if c * proof:
                P0 = [s - b * x[a] for s, b in zip(P, u)]
                assert (row - (M * x[i] * (i != a) + d0 + rho * x[a] - dot(zp, P0))) % Q == 0
                if i == a:
                    Y = raw - p // 2 * truth[i]
                    carry, rem = divmod(Y - x[i] * A - err, p)
                    assert rem == 0
                    pos += carry > 0
                    neg += carry < 0
                    new = dot(v, alpha) - err - p * carry
                    assert C == [b * (new + Y) + s * A + dot(h, alpha) + f
                                 for b, s, h, f in zip(u, P0, H, F)]
    assert min(pos, neg) > 0
    return dict(readings=count, positive=pos, negative=neg)


if __name__ == "__main__":
    print(json.dumps(dict(subset=subset_and_constraint(), scales=two_scales(),
                          direct=direct()), indent=2, sort_keys=True))
