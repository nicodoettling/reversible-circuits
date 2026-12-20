"""Exact modular identities for Q11 on small fixed arrays."""

from itertools import product
from collections import Counter
import json


def dot(x, y, q):
    return sum(a * b for a, b in zip(x, y)) % q


def plus(x, y, c, q):
    return tuple((a + c * b) % q for a, b in zip(x, y))


def residual(x, b, bits, shares, offsets, q):
    for j, (flag, u, rho) in enumerate(zip(bits, shares, offsets)):
        b = (b - flag * (1 << j)) % q
        x = plus(x, plus(u, rho, flag, q), -1, q)
    return x, b


def check_counter(length):
    q = 256
    half = q // 2
    rows = [(0, 0), (1, 0), (0, 1), (7, 9)]
    offsets = [(9 + j, 3 * j**2 + 5) for j in range(length + 1)]
    keys = [(7 * j, 2 * j + 1) for j in range(length + 1)]
    small = [1, -2, 0, 1]
    result = Counter()
    x = (7, q - 1)
    for t, theta, b, sign in product(range(4), [(11, 18), (0, 0)], [0, 127, 255], (-1, 1)):
        z = [(dot(a, theta, q) + half * (i == t) + small[i]) % q
             for i, a in enumerate(rows)]
        new_x = plus(x, theta, -sign, q)
        new_b = (b + sign) % q
        shifts = [plus(rho, theta, 1 << j, q) for j, rho in enumerate(offsets)]
        targets = [t] + [0] * length
        reached = set()
        for value in range(1 << length):
            other = (value - (sign < 0)) % (1 << length)
            reached.add(other)
            first = [0] + [(value >> j) & 1 for j in range(length)]
            last = [1] + [(other >> j) & 1 for j in range(length)]
            changed = [plus(u, v, a - b1, q)
                       for u, v, a, b1 in zip(keys, shifts, first, last)]
            old_d = residual(x, b, first, keys, offsets, q)
            new_d = residual(new_x, new_b, last, changed, offsets, q)
            if value == 0 and sign == -1:
                assert old_d != new_d
                result["wraps"] += 1
            else:
                assert old_d == new_d
                result["matched_residuals"] += 1
            for i, a in enumerate(rows):
                totals = [dot(a, d[0], q) + z[i] * d[1] for d in (old_d, new_d)]
                errors = [0, 0]
                for j, v in enumerate(shifts):
                    s = 1 << j
                    noise = (i + 2 * j) % 7 - 3
                    w = (s * z[i] + dot(a, offsets[j], q) + noise + half * (j > 0 and i == 0)) % q
                    point = half * (i == targets[j])
                    assert w == (dot(a, v, q) + point + s * small[i] + noise) % q
                    before = dot(a, keys[j], q) + first[j] * (w + point)
                    after = dot(a, changed[j], q) + last[j] * (w + point)
                    assert (after - before) % q == ((last[j] - first[j]) * (s * small[i] + noise)) % q
                    totals[0] += before
                    totals[1] += after
                    errors[0] += first[j] * noise
                    errors[1] += last[j] * noise
                    result["layer_readings"] += 1
                assert (totals[0] - errors[0]) % q == (dot(a, x, q) + z[i] * b) % q
                assert (totals[1] - errors[1]) % q == (
                    dot(a, new_x, q) + z[i] * new_b + half * (i == t)) % q
                result["pairs_of_outputs"] += 1
        assert len(reached) == 1 << length
    return result


def check_box():
    cases = 0
    for width in (2, 4, 8, 16):
        box = set(range(-width // 2, width // 2))
        for shift in range(-20, 21):
            moved = {v + shift for v in box}
            assert len(box - moved) == min(width, abs(shift))
            cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({"counters": {j: check_counter(j) for j in range(1, 6)},
                      "box_shifts": check_box()}, indent=2))
