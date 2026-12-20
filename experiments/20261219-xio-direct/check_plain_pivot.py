"""Forward arithmetic checks for Q90, no cryptographic instances or tests."""

from itertools import product
import json


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def bits(row, width):
    return tuple((x >> j) & 1 for x in row for j in range(width))


def direction(values, width):
    return tuple((x << j) % (1 << width) for x in values for j in range(width))


def carries():
    cases = 0
    nonzero = 0
    for p in (4, 8, 16):
        for x, a, truth, err in product(range(p), range(p), (0, 1), (-1, 0, 1)):
            t = (x * a + truth * (p // 2) + err) % p
            center = t - truth * (p // 2)
            carry, remainder = divmod(center - x * a - err, p)
            assert not remainder and abs(carry) <= p + 3
            nonzero += carry != 0
            for h, layer in product((-2, 0, 1), repeat=2):
                assert center + h + p * layer == x * a + h + err + p * (layer + carry)
                cases += 1
    assert 0 < nonzero < cases // 9
    return cases, nonzero


def simultaneous():
    # Two activated rows, one unaffected. One input coordinate,
    # nontrivial high digits, deterministic signed boundary choices.
    p, width = 256, 32
    q = 1 << width
    scale = q // p
    sources = (0, 255, 131)
    bases = (q - 1, 0, 77991)
    secret = (q - 71, 281)
    directions = (direction((secret[0], -1, 0), width),
                  direction((secret[1], 0, -1), width))
    size = 3 * width
    seed = tuple((q - 4 - 97 * t) % q for t in range(size))
    cases = 0
    for e, h, layer in product((-1, 0, 1), (-2, 1), (-2, 0, 1)):
        noise = (e, -e)
        shifts = (h + p * layer, -h - p * layer)
        for i, a in enumerate(bases):
            ys = tuple((a * t + noise[b] - scale * (i == b)) % q
                       for b, t in enumerate(secret))
            z = bits((a, *ys), width)
            zu = tuple(scale * (i == b) - noise[b] for b in range(2))
            assert all((dot(z, u) - zu[b]) % q == 0 for b, u in enumerate(directions))
            x = sources[i]
            row_error = e * 509
            row = (scale * x - dot(z, seed) + row_error) % q
            for b, u in enumerate(directions):
                s0 = tuple((s - v * sources[b]) % q for s, v in zip(seed, u, strict=True))
                assert row == (scale * (i != b) * x - dot(z, s0)
                               + row_error + noise[b] * sources[b]) % q
            for a0, truth, err in product((0, 1, 137, 255), (0, 1), (-1, 0, 1)):
                t = (x * a0 + truth * (p // 2) + err) % p
                for count in range(3):
                    col = [(s * a0 + e * (j - 50) +
                            sum(shifts[b] * directions[b][j] for b in range(count))) % q
                           for j, s in enumerate(seed)]
                    answer = (scale * t - row * a0 - dot(z, col)) % q
                    lift = (scale * err - row_error * a0
                            - sum(e * (j - 50) * bit for j, bit in enumerate(z))
                            - dot(zu[:count], shifts[:count]))
                    assert answer == (truth * (q // 2) + lift) % q
                    assert (q // 4 <= answer < 3 * q // 4) == truth
                    cases += 1
    return cases


def margins():
    cases = 0
    for n in range(8, 32):
        ell = 2 * ((n**4 + 1) // 2)
        p, b = 1 << ell, 1 << (n**2)
        d, q, m = n**12, p**4, p**3
        i = 1 << ((n + 1) // 2)
        k = (d + i) * 4 * ell
        noise = m * b**2 + d * p**3 + k * m
        assert noise + m * b**4 + i * b * (b**4 + p**3) < q // 4
        assert i**2 * (d * b * p + d * p + 3) * b < p**2
        assert i**2 * b**3 < b**4
        cases += 1
    return cases


if __name__ == "__main__":
    count, wraps = carries()
    print(json.dumps({"carry_translations": count, "nonzero_carry_inputs": wraps,
                      "selected_and_other_readings": simultaneous(),
                      "finite_margin_checks": margins()}, indent=2, sort_keys=True))
