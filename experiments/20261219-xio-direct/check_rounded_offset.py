"""Forward identities for Q92: shared pads, changes of variables, rounding."""

from itertools import product
import json


def key_translation():
    count = 0
    for q in (4, 8, 16, 32):
        for alpha in range(q):
            seen = set()
            for b, x in product(range(q), repeat=2):
                k = (alpha - x) % q
                b0, xp = (alpha + b) % q, (x + b) % q
                assert (b0 - xp) % q == k
                assert (xp - x) % q == b
                seen.add((b0, xp))
                count += 1
            assert len(seen) == q**2
    return count


def shared_blocks():
    q = 8
    rows = ((0, 3), (2, 5), (7, 0))
    tuples = list(product(range(q), repeat=2))
    total = 0
    for block, swap in product(range(len(rows)), (0, 1)):
        observed = set()
        for supplied in tuples:
            pad = tuple((supplied[t ^ swap] - rows[block][t]) % q for t in (0, 1))
            observed.add(pad)
            expanded = [tuple((a[t] + pad[t]) % q for t in (0, 1)) for a in rows]
            assert tuple(expanded[block][t ^ swap] for t in (0, 1)) == supplied
            for c, t, alpha, f, e in product(range(3), range(2), range(q), (0, 1), (-1, 0, 1)):
                raw = (rows[c][t] * alpha + f * (q // 2) + e) % q
                extra = (pad[t] * alpha - 1) % q
                v = (raw + extra) % q
                assert v == (expanded[c][t] * alpha + f * (q // 2) + e - 1) % q
                total += 1
        assert len(observed) == len(tuples)
    return total


def cut_boundaries():
    counts = [0, 0, 0]
    for ell in (3, 4, 5):
        q = 2**ell
        for high, a, alpha, f, e in product(
            range(1, ell), range(1, q, 2), range(q), (0, 1), (-1, 0, 1)
        ):
            g = 2**(ell - high)
            v = (a * alpha + f * (q // 2) + e) % q
            changes = 0
            flips = 0
            for b in range(q):
                b0 = (b + alpha) % q
                changed = (a * b0 - v + f * (q // 2)) % q
                assert changed == (a * b - e) % q
                changes += changed // g != (a * b % q) // g
                k = (alpha - b) % q
                phase = (v - a * k) % q
                assert phase == (a * b + f * (q // 2) + e) % q
                flips += (phase >= q // 2) != ((a * b % q >= q // 2) ^ f)
                counts[0] += 1
            assert changes == (q // g) * abs(e)
            assert flips == 2 * abs(e)
            counts[1] += changes
            counts[2] += flips
    return counts


def prices():
    # Bound exponent before poly(n) terms and address rounding, gamma=1/4.
    total = 0
    for h in range(8, 257):
        a, j = h // 2, (h + 1) // 2
        m = j // 2
        c = j - m
        assert 4 * (max(a + c, j) + 1) + 3 * m <= 4 * h - h // 4 + 8
        assert max(a + c, a + m, j) <= (3 * h + 3) // 4
        total += 1
    return total


if __name__ == "__main__":
    tested, cuts, flips = cut_boundaries()
    print(json.dumps({"key_reindexings": key_translation(),
                      "regenerated_readings": shared_blocks(), "boundary_tests": tested,
                      "changed_cuts": cuts, "changed_reading_bits": flips,
                      "price_cases": prices()}, sort_keys=True, indent=2))
