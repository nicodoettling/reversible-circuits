"""Exact small checks for refreshed query encodings and fixed-record access."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import json


def emit(kind, **fields):
    print(json.dumps({"check": kind, **fields}, sort_keys=True))


def sign(x):
    return (-1) ** (x.bit_count() & 1)


def multiply(a, b, polynomial):
    x = 0
    while b:
        if b & 1:
            x ^= a
        a <<= 1
        if a.bit_length() == polynomial.bit_length():
            a ^= polynomial
        b >>= 1
    return x


def encode(z, u, v, h, length, polynomial):
    m, w = u, z
    for i in range(length):
        w ^= (((m & v).bit_count() & 1) << i)
        m = multiply(m, u, polynomial)
    return u | (v << h) | (w << (2*h))


def verify_characters(h, length, polynomial):
    seeds = list(product(range(1 << h), repeat=2))
    n, largest = 0, Q(0)
    for z in range(1 << length):
        encoded = [encode(z, *s, h, length, polynomial) for s in seeds]
        assert len(set(encoded)) == len(encoded)
        for word in encoded:
            mask = (1 << h) - 1
            u, v, x = word & mask, (word >> h) & mask, word >> (2*h)
            assert encode(x, u, v, h, length, polynomial) >> (2*h) == z
        for label in range(1, 1 << (length + 2*h)):
            mean = Q(sum(sign(label & e) for e in encoded), len(seeds))
            n += 1
            largest = max(largest, abs(mean))
            assert abs(mean) <= Q(length, 1 << h)
    emit("characters", h=h, bits=length, tests=n, max_abs=str(largest))


def verify_cross_terms():
    # Two addresses, two workspace basis states. Check every matrix unit.
    seeds = list(product(range(4), repeat=2))
    encodings = [[encode(z, *s, 2, 1, 7) for s in seeds] for z in (0, 1)]
    labels = [0, 1, 7, 16, 17, 18, 19, 24, 31]
    basis = list(product(range(2), labels, range(2)))
    terms = Counter()
    for (r, k, _), (t, l, _) in product(basis, repeat=2):
        actual = Q(sum(sign(k & encodings[r][seeds_idx[r]]) *
                       sign(l & encodings[t][seeds_idx[t]])
                       for seeds_idx in product(range(16), repeat=2)), 256)
        if k == l == 0:
            kept, removed, key = 1, 0, "zero"
        elif not (k and l):
            kept, key = 0, "one_zero"
            removed = Q(sum(sign((k or l) & w)
                            for w in encodings[r if k else t]), 16)
        elif r == t:
            key, removed = "same", 0
            kept = Q(sum(sign((k ^ l) & w) for w in encodings[r]), 16)
        else:
            kept, key = 0, "distinct"
            removed = Q(sum(sign(k & w) for w in encodings[r]) *
                        sum(sign(l & w) for w in encodings[t]), 256)
        assert actual == kept + removed
        terms[key] += 1
    emit("matrix_units", **terms)


def verify_cache():
    n = 0
    for theta in (Q(1), Q(1, 2), Q(1, 4), Q(0)):
        for s, a, r, r0, r1 in product(range(4), range(2), range(4),
                                        range(4), range(4)):
            def event(z, x):
                return (1 + sign(z ^ a) * sign(x & s) * theta) / 2

            real = Counter()
            ref = Counter()
            for u, v in product(range(2), repeat=2):
                t = (r0, r1)[u]
                if r == t and u != v:
                    continue
                estimate = u + 2*v
                real[estimate] += event(u, r) * (1 if t == r else event(v, t))
                ref[estimate] += Q(1, 2 if t == r else 4)
            assert sum(real.values()) == sum(ref.values()) == 1
            for valid in range(1, 16):
                if not (valid >> s & 1):
                    continue
                p = sum(real[i] for i in range(4) if valid >> i & 1)
                q = sum(ref[i] for i in range(4) if valid >> i & 1)
                assert p <= (1 + theta)**2 * q
                n += 1
    emit("adaptive_with_ties", tests=n)


def verify_affine():
    n = 0
    for s, q0, q1, theta in product(range(8), range(5), range(5),
                                    (Q(0), Q(1), Q(1, 4))):
        means = []
        for a in range(2):
            amplitude = 0
            for r in range(8):
                direct = (q0 if sign(r & s) == sign(a) else q1)
                p = theta*Q(direct, 4) + (1-theta)*Q(q0+q1, 8)
                amplitude += sign(r & s) * (1-2*p) / 8
            means.append(amplitude)
        bound = theta * Q(q0-q1, 4)
        assert (means[0] - means[1]) / 2 == -bound
        assert sum(a*a for a in means) / 2 >= bound**2
        n += 1
    emit("affine_amplitudes", tests=n)


if __name__ == "__main__":
    verify_characters(2, 1, 7)
    verify_characters(3, 3, 11)
    verify_cross_terms()
    verify_cache()
    verify_affine()
