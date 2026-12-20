"""Exact finite arithmetic for Q88-Q89. No cryptographic instances."""

from itertools import product
import json


def tag_couplings():
    cases = 0
    for p in (3, 5, 7):
        for t, u, v, r, delta in product(range(p), repeat=5):
            # One scalar coordinate with two tags and one spare slot.
            for hit in (0, 1):
                z = (u, t * u + hit)
                assert ((-t) * z[0] + z[1]) % p == hit
                old_key = (r * v + u, r * r + t)
                new_key = (r * (v - delta * t) + u + r * delta * t,
                           r * (r + delta) + t - r * delta)
                assert old_key == new_key
                spare = delta + v * z[0] + r * z[1]
                updated = (-v * u * z[0] - r * u * z[1] + u * spare) % p
                assert updated == u * delta % p
                assert (v * z[0] + r * z[1] + hit * delta) % p == (
                    (v - delta * t) * z[0] + (r + delta) * z[1]
                ) % p
                cases += 1
    return cases


def row_reindexings():
    cases = 0
    for p in (3, 5, 7, 11, 13):
        for t, b in product(range(p), repeat=2):
            images = set()
            for a, q in product(range(p), repeat=2):
                w = (a + t * q) % p
                source = (b * w + q) % p
                assert (source - b * w) % p == q
                assert (w - t * (source - b * w)) % p == a
                images.add((w, source))
                cases += 1
            assert len(images) == p**2
    return cases


def two_columns():
    cases = 0
    for p in (5, 7):
        for a, q, t, b, v in product(range(p), repeat=5):
            w = (a + t * q) % p
            for y, e, f0, f1 in product((0, 1), (-1, 0, 1), (-1, 1), (-1, 1)):
                target = y * (p // 2)
                c0, c1 = (a * v + f0) % p, (q * v + f1) % p
                ordinary = (b * w * v + target + e) % p
                assert (ordinary - b * c0 - t * b * c1) % p == (
                    target + e - b * f0 - t * b * f1
                ) % p
                active = (ordinary + q * v) % p
                qhat = (active - target - b * w * v) % p
                assert qhat == (q * v + e) % p
                assert (w * v - t * qhat + f0) % p == (c0 - t * e) % p
                assert (qhat + f1) % p == (c1 + e) % p
                cases += 1
    return cases


def rates():
    cases = 0
    for n in range(8, 201):
        # log2 of the chosen powers of two. Use J<=2^n.
        log_l, log_h, log_w, log_b = (a * n * n for a in (2, 6, 5, 2))
        assert n + 1 + log_l + log_b - log_h <= -n * n
        assert log_h + 2 * log_l + 2 < 11 * n * n
        assert log_h + log_w + 2 < 16 * n * n
        assert log_w - 2 * log_l == n * n
        cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({
        "tag_couplings": tag_couplings(),
        "row_reindexings": row_reindexings(),
        "two_columns": two_columns(),
        "rates": rates(),
    }, sort_keys=True))
