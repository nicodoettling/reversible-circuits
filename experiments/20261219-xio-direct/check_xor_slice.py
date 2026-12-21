"""Exact finite counts for Q215, Sections 2-3, not a security test."""
import json
from fractions import Fraction
from itertools import product


def check(t):
    # Two high blocks, four low labels, two independent summands.
    perm = [5, 0, 2, 3, 7, 4, 1, 6]
    rivals = [(1, 2), (), (3,), (2,), (1,), (2, 3), (3,), ()]
    assert sum(map(len, rivals)) == 8
    # Uniform on the eight (address, nonzero output difference) pairs.
    # With p=1/2 each of the two acceptance tickets has mass 1/2.
    size = 1 << t
    matrices = list(product(range(size), repeat=3))
    linear = [[(a if y & 1 else 0) ^ (b if y & 2 else 0)
               ^ (c if y & 4 else 0) for y in range(8)]
              for a, b, c in matrices]
    entries = list(product(range(8), range(len(matrices))))

    # Cache the true summand and two projected acceptance tickets per row.
    by_row = {}
    for u, (shift, m) in product(range(2), entries):
        x = (u << 2) ^ shift
        a, b = (rivals[x] + (0, 0))[:2]
        by_row[u, shift, m] = linear[m][perm[x]], linear[m][a], linear[m][b]

    def error(u, left, right):
        # A fixed proposed label relative to the truth. It depends on both
        # matrices, both addresses and their order, but not the fair coins.
        value = (u + 7 * left[0] + left[1] + 3 * right[0] + right[1]) % 11
        return 0 if value < 7 else 1 + (value % (size - 1))

    hits = [0, 0, 0]
    kernel = cases = repeats = 0
    for u, left, right in product(range(2), entries, entries):
        cases += 1
        repeats += left[0] == right[0]
        _, a, b = by_row[u, *left]
        _, c, d = by_row[u, *right]
        err = error(u, left, right)
        hits[0] += 16 * (err == 0)
        hits[1] += 4 * (2 * (err == 0) + (err == a) + (err == b))
        for first in (a, b):
            for second in (c, d):
                flips = (0, first, second, first ^ second)
                bound = 4 // len(set(flips))
                kernel += bound
                actual = flips.count(err)
                assert actual <= bound
                hits[2] += actual

    # Recount by first fixing the live record. Supply c_i by its low
    # label, derive u from its high bits, and use only earlier switches.
    gains = [0, 0]
    tickets = [(x, diff) for x in range(8) for diff in rivals[x]]
    for (x, diff), high, m, other in product(
            tickets, range(2), range(len(matrices)), entries):
        live = (high << 2 | (x & 3), m)
        u = (x >> 2) ^ high
        z, a, b = by_row[u, *other]
        truth = by_row[u, *live][0] ^ z
        false = truth ^ linear[m][diff]
        for i, (left, right) in enumerate(((live, other), (other, live))):
            proposed = truth ^ error(u, left, right)
            for noise in ((0, 0, a, b) if i else (0,) * 4):
                gains[i] += (proposed == truth ^ noise) - (proposed == false ^ noise)

    hit = [Fraction(h, 16 * cases) for h in hits]
    gain = [Fraction(g, 4 * cases) for g in gains]
    for i in range(2):
        assert hit[i] - hit[i + 1] == gain[i] / 4
    expected = Fraction(1, size) + Fraction(size - 1, size) * Fraction(3, 4)**2
    assert hit[2] <= Fraction(kernel, 16 * cases) == expected
    return dict(t=t, cases=cases, repeated_addresses=repeats,
                hits=list(map(str, hit)), gains=list(map(str, gain)),
                mean_kernel_fraction=str(expected))


if __name__ == "__main__":
    print(json.dumps([check(1), check(2)], indent=2))
