"""Finite checks for the translated-lookup issuer and its NCT application."""
from itertools import product
from math import prod
import json


def bits(x, size):
    return [(x >> i) & 1 for i in range(size)]


def lookup():
    # Mobius truncation, small-side separation, then exact point repair.
    checks = 0
    for t in (1, 2, 3):
        q = 1 << t
        cutoff = 2 * t // 3
        for table in range(1 << q):
            coeff = bits(table, q)
            for i in range(t):
                for j in range(q):
                    if j >> i & 1:
                        coeff[j] ^= coeff[j ^ (1 << i)]
            left = [0] * q
            right = [0] * q
            for mask, a in enumerate(coeff):
                if not a or mask.bit_count() > cutoff:
                    continue
                i = mask
                while True:
                    j = mask ^ i
                    if i.bit_count() <= t // 3:
                        left[i] ^= 1 << j
                    else:
                        assert j.bit_count() <= t // 3
                        right[j] ^= 1 << i
                    if i == 0:
                        break
                    i = (i - 1) & mask
            active = [sum(1 << i for i in range(q) if i & x == i) for x in range(q)]
            repairs = set()
            for x in range(q):
                got = sum((left[i] & active[0]).bit_count() for i in range(q) if i & x == i)
                got += (right[0] & active[x]).bit_count()
                if (got ^ (table >> x)) & 1:
                    assert x.bit_count() > cutoff
                    repairs.add(x)
            for w, v in product(range(q), repeat=2):
                out = sum((left[i] & active[v]).bit_count() for i in range(q) if i & w == i)
                out += sum((right[j] & active[w]).bit_count() for j in range(q) if j & v == j)
                assert ((out + int((w ^ v) in repairs)) & 1) == ((table >> (w ^ v)) & 1)
                checks += 1
    return checks


def derivative():
    # Arbitrary signs on three bits, every two-dimensional direction.
    checks = 0
    for normal in range(1, 8):
        space = [z for z in range(8) if (z & normal).bit_count() % 2 == 0]
        for signs in product((-1, 1), repeat=8):
            tot = sum(signs[x] * signs[x ^ u] for u in space for x in range(8))
            rhs = sum(sum(signs[x] for x in range(8)
                          if (x & normal).bit_count() % 2 == c) ** 2 for c in (0, 1))
            assert tot == rhs and 2 * tot >= sum(signs) ** 2
            checks += 1
    return checks


def communication():
    # Two groups with records 0,2 and 1,3. Group 1 receives p0 and
    # p0+p2; group 0 receives p1. Guess all three external projections.
    checks = 0
    for raw in product((0, 1), repeat=8):
        a, b, c, d, e, f, g, h = raw
        p0 = a & b
        p1 = (c ^ p0) & d
        p2 = (e ^ p1) & f
        p3 = (g ^ p0 ^ p2) & h
        expected = (-1)**(p0 ^ p1 ^ p2 ^ p3)
        signed = hits = 0
        for guess in product((0, 1), repeat=3):
            y, z, t = guess
            q0, q2 = a & b, (e ^ t) & f
            q1, q3 = (c ^ y) & d, (g ^ z) & h
            hits += int(guess == (q0, q0 ^ q2, q1))
            for w in product((0, 1), repeat=3):
                outer = prod((-1)**(i*j) for i, j in zip(w, guess))
                local0 = (-1)**(q0 + q2 + w[0]*q0 + w[1]*(q0 ^ q2))
                local1 = (-1)**(q1 + q3 + w[2]*q1)
                signed += outer * local0 * local1
        assert hits == 1 and signed == 8 * expected
        checks += 1
    return checks


if __name__ == "__main__":
    print(json.dumps(dict(translated_lookups=lookup(), coset_averages=derivative(),
                          external_transcripts=communication()), sort_keys=True, indent=2))
