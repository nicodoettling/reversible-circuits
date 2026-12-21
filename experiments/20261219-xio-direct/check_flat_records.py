"""Finite forward calculations of Q233. A two-tile linear map."""

from itertools import combinations, product
from math import isqrt
import json


def primes(s):
    out = []
    p = 2
    while len(out) < s:
        if all(p % j for j in range(2, isqrt(p)+1)):
            out.append(p)
        p += 1
    return out


def buckets(l, n):
    ps = primes(4*n*n+1)
    stop = 0
    cols = [0]*l
    for p in ps:
        for i in range(l):
            cols[i] |= 1 << (stop+i % p)
        stop += p
    common = max((x & y).bit_count() for x, y in combinations(cols, 2))
    assert common <= n
    return cols, stop, common


def calc():
    n, l = 2, 8  # At most two common primes below 8, even with 8 labels.
    c, count, common = buckets(l, n)
    lookup = []
    for weight in range(2*n+1):
        for subset in combinations(range(l), weight):
            y = decoded = 0
            for i in subset:
                y ^= c[i]
            for i in range(l):
                if (y & c[i]).bit_count() > 2*n*n:
                    decoded |= 1 << i
            assert decoded == sum(1 << i for i in subset)
            lookup.append(y)

    # Full table has two 2x2 tiles, head = first three bits per tile.
    # pi bits at first and second tile use (P,Q)=(1,1),(1,0).
    # Common E sends the one header bit to (h,h).
    def pi(x):
        return ((x & 15).bit_count() & 1) | (((x >> 7) ^ (x >> 5)) & 1) << 1

    def lift(x):
        return (x & 1) << 3 | (x & 2) << 6

    def j0(w):
        a = (w & 7) | ((w & 56) << 1)
        return a ^ lift(pi(a) ^ (3*(w >> 6)))

    for w in range(128):
        assert pi(j0(w)) == (3*(w >> 6))
    # Every full cell occurs at exactly two active labels.
    x = [(1 << i) | (1 << ((i+1) % l)) for i in range(l)]
    a = [i % 2 for i in range(l)]
    y = [pi(t) ^ (3*h) for t, h in zip(x, a)]
    assert {v.bit_count() & 1 for v in y} == {0, 1}
    w = [(t & 7) | ((t & 112) >> 1) | (h << 6) for t, h in zip(x, a)]
    assert all(lift(v) ^ j0(r) == t for v, r, t in zip(y, w, x))
    # Pack each full bit plane across all buckets in one integer.
    base = [0]*8
    for i, t in enumerate(x):
        for b in range(8):
            if (t >> b) & 1:
                base[b] ^= c[i]

    def proj(planes, i, j):
        xi, xj = c[i] & ~c[j], c[j] & ~c[i]
        pi0, pj0 = xi & -xi, xj & -xj
        return [v ^ (c[i] if v & pi0 else 0) ^ (c[j] if v & pj0 else 0)
                for v in planes]

    tests = projected = 0
    i, j = 0, 6
    want = proj(base, i, j)
    for u, v in product(range(128), repeat=2):
        da, db = j0(u), j0(v)
        shifted = [t ^ (c[i] if da >> b & 1 else 0)
                   ^ (c[j] if db >> b & 1 else 0) for b, t in enumerate(base)]
        assert proj(shifted, i, j) == want
        for h in range(l):
            z = sum(int((t & c[h]).bit_count() > 2*n*n) << b
                    for b, t in enumerate(shifted))
            assert z == x[h] ^ (da if h == i else db if h == j else 0)
            assert (pi(z) ^ y[h]) in (0, 3)
            tests += 1
        projected += 1
    # Check the literal seven-bit records separately from the table votes.
    for i, j in combinations(range(l), 2):
        for bit in range(7):
            plane = 0
            for h in range(l):
                if w[h] >> bit & 1:
                    plane ^= c[h]
            for r, s in product((0, 1), repeat=2):
                new = plane ^ (r*c[i]) ^ (s*c[j])
                assert proj([plane], i, j) == proj([new], i, j)
    return dict(n=n, slots=l, buckets=count, max_shared=common,
                all_sparse=len(lookup), shift_pairs=projected,
                slot_reads=tests, record_checks=28*7*4)


if __name__ == "__main__":
    print(json.dumps(calc(), indent=2))
