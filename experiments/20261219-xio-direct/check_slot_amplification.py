"""Finite checks for Q98. Only formal signed sums and forward integer identities."""

from itertools import product
import json
from math import prod


def expansion():
    # Signed mixture V = (3 P - Q)/2. Work in a common integer scale.
    mu, p, q = (2, 4, 2), (3, 3, 2), (4, 2, 2)
    # Keep denominator 2 since the mixture has half-integral masses.
    v2 = tuple(3 * a - b for a, b in zip(p, q))
    d = tuple(2 * x - y for x, y in zip(mu, v2))
    assert sum(d) == 0
    cases = 0
    for t in range(1, 7):
        weights = (2, -3, 1)
        laws = (mu, p, q)
        terms = [(choice, prod(weights[i] for i in choice))
                 for choice in product(range(3), repeat=t)]
        assert sum(abs(w) for choice, w in terms[1:]) == 6**t - 2**t
        for word in product(range(3), repeat=t):
            value = sum(w * prod(laws[i][x] for i, x in zip(choice, word))
                        for choice, w in terms)
            assert value == prod(d[x] for x in word)
            cases += 1
    return cases


def normalized():
    count = 0
    for length in range(1, 17):
        for bound in range(1, length + 1):
            for value in range(-bound, bound + 1):
                signs = sum(1 if value >= t else -1 for t in range(-bound + 1, bound + 1))
                assert signs == 2 * value
                count += 1
    return count


def reindex():
    # Scalar raw modulus and three independent mask fields.
    p = 256
    Q, M = p**4, p**3
    cases = positive = negative = inactive = multiple = 0
    for raw, a, error, bits, active in product(
            ((0, 0), (12, 31), (255, 8), (143, 254)), (0, 1, 11, 255),
            (-2, 0, 1), product((0, 1), repeat=2), range(8)):
        truth = [(raw[i] * a + (p // 2) * bits[i] + error) % p for i in range(2)]
        for target in range(2):
            # Two-coordinate tags and directions; all operations are explicit.
            s = [(Q - 13, Q // 5), (172, 91), (27, Q - 6)]
            z, u, noise, columns, residual = [], [], [], [], []
            for b in range(3):
                t = (b + 3) * 15713
                e = (b - 3, b + 1)
                u.append((t, -1))
                noise.append(e)
                rows = []
                for i in range(2):
                    x = 37 * (i + 1) + b
                    hit = int(i == target and (active >> b & 1))
                    rows.append((x, (x * t + e[i] - M * hit) % Q))
                    assert dot(rows[-1], u[b]) % Q == (M * hit - e[i]) % Q
                z.append(rows)
                h, carry = b - 1, 47 - b
                f = (b - 8, 0)
                col = [(s[b][j] * a + f[j] + u[b][j] * (h + p * carry)) % Q
                       for j in range(2)]
                columns.append(col)
                residual.append([(col[j] - s[b][j] * a) % Q for j in range(2)])
            row_err = (6, -7)
            rows = [(M * raw[i] + row_err[i] - sum(dot(z[b][i], s[b]) for b in range(3))) % Q
                    for i in range(2)]
            for i in range(2):
                out = (M * truth[i] - rows[i] * a - sum(dot(z[b][i], columns[b])
                                                        for b in range(3))) % Q
                expected = (Q // 2 * bits[i] + M * error - row_err[i] * a
                            - sum(dot(z[b][i], residual[b]) for b in range(3))) % Q
                assert out == expected
                assert (Q // 4 <= out < 3 * Q // 4) == bits[i]
            if not active:
                inactive += 1
            for b in range(3):
                if not (active >> b & 1):
                    continue
                x = raw[target]
                s_new = [(s[b][j] - u[b][j] * x) % Q for j in range(2)]
                for i in range(2):
                    fixed = sum(dot(z[v][i], s[v]) for v in range(3) if v != b)
                    redrawn = (M * (i != target) * raw[i] - fixed - dot(z[b][i], s_new)
                               + row_err[i] + noise[b][i] * x) % Q
                    assert redrawn == rows[i]
                common = truth[target] - p // 2 * bits[target]
                c, rem = divmod(common - x * a - error, p)
                assert rem == 0 and abs(c) <= p + 3
                positive += c > 0
                negative += c < 0
                shifted = common + (b - 1 - error) + p * (47 - b - c)
                for j, fj in enumerate((b - 8, 0)):
                    assert (s_new[j] * a + u[b][j] * shifted + fj) % Q == columns[b][j]
                cases += 1
                multiple += active.bit_count() > 1
    assert min(positive, negative, inactive, multiple) > 0
    return dict(reindexings=cases, multiple=multiple, positive_carries=positive,
                negative_carries=negative, no_usable_block=inactive)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


if __name__ == "__main__":
    print(json.dumps({"signed_terms": expansion(), "normalized_sums": normalized(),
                      "fields": reindex()}, indent=2, sort_keys=True))
