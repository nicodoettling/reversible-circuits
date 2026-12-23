"""Exact finite comparisons for the affine masks and the two search reductions."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import json


def emit(kind, **fields):
    print(json.dumps({"check": kind, **fields}, sort_keys=True))


def ip(x, y):
    return (x & y).bit_count() & 1


def walsh(v):
    a = list(v)
    i = 1
    while i < len(a):
        for j in range(0, len(a), 2*i):
            for k in range(i):
                x, y = a[j+k], a[j+k+i]
                a[j+k], a[j+k+i] = x+y, x-y
        i *= 2
    return [Q(x, len(a)) for x in a]


def action(A, s, p, k):
    return sum(ip((A >> (k*i)) & ((1 << k)-1), s) << i for i in range(p))


def table_checks():
    # z and v are arbitrary public-channel values. Use a single fixed v and
    # densities on z, including zero support atoms, then check all f for the
    # smallest case and several genuinely dense tests at the larger sizes.
    cases = 0
    nonzero = 0
    for p, k in [(1, 1), (2, 1), (2, 2), (3, 2)]:
        N = 1 << (p*k+p)
        for t in (range(2**N) if N <= 4 else range(12)):
            if N <= 4:
                g = [(t >> z) & 1 for z in range(N)]
            else:
                g = [((z*z+z*(t+3)+t) % 17) < 7 for z in range(N)]
            G = walsh(g)
            for s in range(2**k):
                # Compute the expected square after fixing all but one row.
                by_restriction = Q(0)
                for i in range(p):
                    rowoff = k*i
                    rowmask = ((1 << k)-1) << rowoff
                    for rest in range(N):
                        if rest & rowmask:
                            continue
                        sub = [g[rest | (x << rowoff)] for x in range(2**k)]
                        by_restriction += walsh(sub)[s]**2 * Q(2**k, p*N)
                for d in range(3):
                    masses = [((j+j*j+d) % 5)+int(d == 0) for j in range(2**p)]
                    density = [Q(x*2**p, sum(masses)) for x in masses]
                    real_gap = sum(g[x]*(density[(x >> (p*k)) ^
                                      action(x, s, p, k)]-1) for x in range(N))/N
                    nonzero += real_gap != 0
                    for cap in [1, 2, 8]:
                        truncated = [x if x <= cap else 0 for x in density]
                        loss = 1-sum(truncated)/2**p
                        L = walsh(truncated)
                        dot = weight = Q(0)
                        for h in range(1, 1 << p):
                            index = sum(((h >> i) & 1)*s << (i*k) for i in range(p))
                            coeff = G[index | (h << (k*p))]
                            dot += coeff*L[h]
                            weight += coeff**2
                            assert all(((index >> (i*k)) & ((1 << k)-1)) == s
                                       for i in range(p) if (h >> i) & 1)
                        assert abs(real_gap-dot) <= 2*loss
                        assert weight*cap >= max(Q(0), abs(real_gap)-2*loss)**2
                        assert by_restriction*p >= weight
                        assert 4*weight <= 1
                        if cap == 8:
                            assert dot == real_gap
                        cases += 1
    emit("Exact Fourier extraction and row restrictions", tests=cases,
         dimensions=[[1, 1], [2, 1], [2, 2], [3, 2]], nonzero_gaps=nonzero)


def list_check():
    tests = 0
    for k in (1, 2, 3):
        for mask in range(1 << (1 << k)):
            v = [(mask >> j) & 1 for j in range(1 << k)]
            spectrum = walsh(v)
            for j in range(k+1):
                for a in range(1 << j):
                    expected = sum(z*z for i, z in enumerate(spectrum) if i % (1 << j) == a)
                    value = Q(0)
                    for suffix in range(1 << (k-j)):
                        s = sum((1-2*ip(x, a))*v[x | (suffix << j)] for x in range(1 << j))
                        value += Q(s*s, 1 << (k+j))
                    assert expected == value
                    tests += 1
    emit("Prefix weight identity on all three-bit functions and shorter", tests=tests)


def residues():
    count = 0
    for bits in range(2, 9):
        N = 1 << bits
        for c in range(1, N):
            sizes = Counter(z % c for z in range(N))
            mass = [Q(1, c*sizes[z % c]) for z in range(N)]
            assert sum(mass) == 1
            assert max(mass)*N <= Q(N, N-c)
            # A label-conditioned binary output, then refresh at fixed product.
            score = [Q(j+1, c+1) for j in range(c)]
            real = sum(mass[z]*score[z % c] for z in range(N))
            assert real == sum(score)/c == Q(1, 2)
            count += 1
    emit("Residue-class encodings, exact common marginal", classes=count, max_bits=8)


if __name__ == "__main__":
    table_checks()
    list_check()
    residues()
