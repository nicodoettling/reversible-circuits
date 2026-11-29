#!/usr/bin/env python3
"""F1: explicit fixed-library completion candidate, rejected by cyclic repeats.
Matrices use rows of bit masks; A*B acts B first. Seeded RNG is checker-only.
"""
from __future__ import annotations
import random

class RandomnessExhausted(Exception):
    pass


def identity(d):
    return tuple(1 << i for i in range(d))


def parity(x):
    return x.bit_count() & 1


def apply(a, v):
    return sum(parity(row & v) << i for i, row in enumerate(a))


def multiply(a, b):
    out = []
    for row in a:
        z = 0
        for j in range(len(b)):
            if (row >> j) & 1:
                z ^= b[j]
        out.append(z)
    return tuple(out)


def inverse(a):
    d = len(a)
    rows = [a[i] | (1 << (d + i)) for i in range(d)]
    for j in range(d):
        pivot = next((i for i in range(j, d) if (rows[i] >> j) & 1), None)
        if pivot is None:
            raise ValueError('singular')
        rows[j], rows[pivot] = rows[pivot], rows[j]
        for i in range(d):
            if i != j and ((rows[i] >> j) & 1):
                rows[i] ^= rows[j]
    return tuple(row >> d for row in rows)


def rref(rows, d):
    rows = list(rows)
    pivots = []
    for j in range(d):
        pivot = next((i for i in range(len(pivots), len(rows)) if (rows[i] >> j) & 1), None)
        if pivot is None:
            continue
        k = len(pivots)
        rows[k], rows[pivot] = rows[pivot], rows[k]
        for i in range(len(rows)):
            if i != k and ((rows[i] >> j) & 1):
                rows[i] ^= rows[k]
        pivots.append(j)
    return rows, pivots


def nullspace(a, d):
    rows, pivots = rref(a, d)
    basis = []
    for j in range(d):
        if j not in pivots:
            v = 1 << j
            for k, p in enumerate(pivots):
                if (rows[k] >> j) & 1:
                    v |= 1 << p
            basis.append(v)
    return basis


def solve(equations, d):
    rows, pivots = rref([a | (b << d) for a, b in equations], d)
    if any((row & ((1 << d) - 1)) == 0 and (row >> d) for row in rows):
        raise ValueError('inconsistent')
    return sum(((rows[k] >> d) & 1) << p for k, p in enumerate(pivots))


def gate(label, d):
    u, c = label
    assert u and c and not parity(u & c)
    return tuple((1 << i) ^ (c if ((u >> i) & 1) else 0) for i in range(d))


def evaluate(word, d):
    a = identity(d)
    for label in word:
        a = multiply(a, gate(label, d))
    return a


def factor(a):
    """Exact rank(g-I)-length factorization; no group enumeration."""
    d = len(a)
    out = []
    while a != identity(d):
        fixed = nullspace([row ^ (1 << i) for i, row in enumerate(a)], d)
        v = next(1 << i for i in range(d) if apply(a, 1 << i) != 1 << i)
        av = apply(a, v)
        c = solve([(x, 0) for x in fixed] + [(v, 1), (av, 1)], d)
        label = (v ^ av, c)
        out.append(label)
        a = multiply(gate(label, d), a)
    return out


def randbelow(n, rng, cap=None):
    if n == 1:
        return 0
    i = 0
    while cap is None or i < cap:
        i += 1
        x = rng.getrandbits((n - 1).bit_length())
        if x < n:
            return x
    raise RandomnessExhausted


def symbol(d, rng, cap=None):
    u = 1 + randbelow((1 << d) - 1, rng, cap)
    pivot = (u & -u).bit_length() - 1
    z = 1 + randbelow((1 << (d - 1)) - 1, rng, cap)
    low = z & ((1 << pivot) - 1)
    c = low | ((z >> pivot) << (pivot + 1))
    c |= parity(c & u) << pivot
    return u, c


def random_gl(d, rng, cap=None):
    i = 0
    while cap is None or i < cap:
        i += 1
        a = tuple(rng.getrandbits(d) for _ in range(d))
        try:
            return a, inverse(a)
        except ValueError:
            pass
    raise RandomnessExhausted


def conjugate(label, h, hi):
    u, c = label
    return apply(h, u), multiply((c,), hi)[0]


def sample(d, m, rng=None, strict=False):
    """F1. rng=None uses SystemRandom. Unsupported lengths raise ValueError.
    Strict caps every rejection loop at d² attempts and returns a valid fallback.
    """
    if d < 2 or m < 0 or m % 2 or (m not in (0, 2) and m < 2*d + 6):
        raise ValueError('admit d>=2 and m=0,2 or even m>=2d+6')
    rng = rng or random.SystemRandom()
    cap = d*d if strict else None
    if m == 0:
        return []
    try:
        if m == 2:
            t = symbol(d, rng, cap)
            return [t, t]
        reserve = 2*d + 6
        word = [symbol(d, rng, cap) for _ in range(m-reserve)]
        completion = factor(inverse(evaluate(word, d)))
        word += completion
        missing = m - len(word)
        if missing % 2:
            if d == 2:
                raise AssertionError('GL2 sign forces even padding')
            # Three distinct commuting transvections with common image u=e1.
            word += [(1, 2), (1, 4), (1, 6)]
            missing -= 3
        assert missing >= 2 and missing % 2 == 0
        for _ in range(missing // 2):
            t = symbol(d, rng, cap)
            word += [t, t]
        h, hi = random_gl(d, rng, cap)
        word = [conjugate(t, h, hi) for t in word]
        shift = randbelow(m, rng, cap)
        return word[shift:] + word[:shift]
    except RandomnessExhausted:
        return [(1, 2)] * m


def cyclic_repeat(word):
    return bool(word) and any(word[i] == word[(i+1) % len(word)] for i in range(len(word)))
