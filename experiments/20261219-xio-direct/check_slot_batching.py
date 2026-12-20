"""Q99 and binary-route/column-handoff: fixed small arithmetic, not security tests."""

from fractions import Fraction
from itertools import product
import json
from math import comb


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def attachment():
    # Keep one coordinate per selector, two coordinates on the W side.
    p = 256
    Q, M = p**4, p**3
    labels = ((1, 0), (0, 1), (1, 1))
    readings = reroutes = positive = negative = 0
    for target, marked, x, a, truth, q, z in product(
            (0, 1), range(4), ((0, 1), (1, 1)), (0, 13, 255),
            ((0, 0), (0, 1), (1, 0), (1, 1)), product((0, 1), repeat=2), labels):
        err = (1, -1)
        raw = [(x[i] * a + p // 2 * truth[i] + err[i]) % p for i in range(2)]
        rownoise = (7, -4)
        rows = [M * x[i] + rownoise[i] for i in range(2)]
        residual = [M * err[i] - rownoise[i] * a for i in range(2)]
        read = [M * t for t in raw]
        for b in range(2):
            t = 4 + b
            s = (17 + b, Q // 5 + b)
            B, P = Q // 3 - b, Q // 7 + b
            H = (2, -1)
            F = -6
            alpha = (-2 + b, 3)
            E = ((1, -2), (-2, 1))
            W = ((2, 2 * t + q[0]), (5, 5 * t + p * q[1]))
            v = (-t, 1)
            assert [dot(v, col) for col in W] == [q[0], p * q[1]]
            hit = [(marked >> b & 1) * (i == target) for i in range(2)]
            L = [tuple((-z[i] * s[h] + E[i][h] + M * hit[i] * v[h]) % Q
                       for h in range(2)) for i in range(2)]
            K = [(dot(s, col) + hj) % Q for col, hj in zip(W, H)]
            mix = [dot(r, alpha) for r in zip(*W)]
            V = (mix[0], mix[1] - B * a)
            C = (dot(K, alpha) + P * a + F) % Q
            for i in range(2):
                rows[i] += L[i][1] * B - z[i] * P
                read[i] -= dot(L[i], V) + z[i] * C
                residual[i] -= (dot(E[i], mix) + M * hit[i] * dot(v, mix)
                                + z[i] * (dot(H, alpha) + F))
            if marked >> b & 1:
                P1 = P + s[1] * B
                assert (dot(s, V) + P1 * a + dot(H, alpha) + F) % Q == C
                B0 = B + x[target]
                for i in range(2):
                    before = M * x[i] + rownoise[i] + L[i][1] * B - z[i] * P
                    after = (M * x[i] * (i != target) - z[i] * P1
                             + (E[i][1] + M * hit[i]) * B0
                             + rownoise[i] - E[i][1] * x[target])
                    assert (before - after) % Q == 0
                Y = raw[target] - p // 2 * truth[target]
                carry, rem = divmod(Y - x[target] * a - err[target], p)
                assert rem == 0
                positive += carry > 0
                negative += carry < 0
                shifted = mix[1] - err[target] - p * carry
                assert shifted - B0 * a + Y == V[1]
                reroutes += 1
        for i in range(2):
            value = (read[i] - rows[i] * a) % Q
            assert value == (Q // 2 * truth[i] + residual[i]) % Q
            assert (Q // 4 <= value < 3 * Q // 4) == truth[i]
            readings += 1
    assert min(positive, negative) > 0
    return dict(bits=readings, reindexings=reroutes, positive=positive, negative=negative)


def carry_layers():
    checked = 0
    for u in range(3, 5000):
        v = 2 * (u // 3) + u % 3
        assert 3 * (v - 2) <= 2 * (u - 2)
        checked += 1
    finite = []
    for n in (256, 511, 768, 769, 1024, 4095, 4096, 4097, 8192, 1 << 20):
        m = 1 << (n * n - 1).bit_length()
        a = (n + 4095) // 4096
        for h in ((n + 3) // 4, n - 3):
            assert (1 << ((h + 1) // 2)) % m == 0
            if 4 * 48 * a >= h:
                finite.append((n, h))
    assert finite == [(256, 64), (511, 128), (768, 192)]
    return dict(checked=checked, leading_exponent_exceptions=finite)


def means():
    # Exact upper tails for independent endpoint-valued variables of
    # mean <=1/8; compare to the looser rational bound 1/(1+m/32).
    count = 0
    for m in (1, 2, 4, 8, 16, 32, 64):
        for p in (Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(9, 16)):
            high = sum(comb(m, i) * p**i * (1 - p)**(m - i)
                       for i in range(m + 1) if 8 * (2 * i - m) > 3 * m)
            assert high <= Fraction(32, 32 + m)
            count += 1
    return count


if __name__ == "__main__":
    print(json.dumps({"attachment": attachment(), "carry_layers": carry_layers(),
                      "finite_sum_bounds": means()}, sort_keys=True, indent=2))
