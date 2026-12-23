"""Exact finite checks of probability identities. No asymptotic inference."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod
from collections import Counter
import json


def emit(kind, **fields):
    print(json.dumps({"check": kind, **fields}, sort_keys=True))


def char(i, j):
    return 1-2*((i & j).bit_count() & 1)


def law(bits, ps):
    return prod(p if b else 1-p for b, p in zip(bits, ps))


def fourier():
    cases = 0
    for m in range(3):
        N = 2**m
        for p0, p1 in product(map(Q, [0, Q(1, 4), Q(1, 2), 1]), repeat=2):
            success = 0
            squared = [Q(0)]*N
            for s in range(N):
                for a in range(2):
                    ps = [(p0, p1)[a ^ (char(r, s) < 0)] for r in range(N)]
                    for v in product(range(2), repeat=N):
                        score = sum(char(r, s)*(1-2*v[r]) for r in range(N))
                        success += Q(score**2, 2*N**3)*law(v, ps)
                        # Clean projection of a probabilistic predicate.
                        val = [Q(1, 4) if j else Q(-1, 2) for j in v]
                        amp = sum(char(r, s)*val[r] for r in range(N))/N
                        squared[s] += amp**2*law(v, ps)/2
            assert success == Q(1, N)+Q(N-1, N)*(p1-p0)**2
            assert min(squared) >= (Q(3, 8)*(p1-p0))**2
            for i, j in product(range(N), repeat=2):
                assert sum(char(i, r)*char(j, r) for r in range(N)) == N*(i == j)
            cases += 1
    emit("Fourier, randomized predicate and state orthogonality", cases=cases, m=[0, 1, 2])


def coefficients(x):
    # Constant and first derivative of a distribution over three bits.
    p0, p1 = Q(1, 4), Q(2, 3)
    p = (1-x)*p0+x*p1
    diff = []
    for v in product(range(2), repeat=3):
        # Eligible coordinates 0,1. The last has a fixed separate law.
        derivative = 0
        for j in [0, 1]:
            derivative += (2*v[j]-1)*(p1-p0)*law([v[1-j], v[2]], [p, Q(1, 3)])
        # Sharing a single record on an independent subset. Compute
        # the FULL polynomial in u by evaluating it at 0, 1/2, 1.
        values = []
        for u in [Q(0), Q(1, 2), Q(1)]:
            answer = 0
            for z in range(2):
                dz = (p1-p0)*(2*z-1)
                for S in product(range(2), repeat=2):
                    if any(S[i] and v[i] != z for i in [0, 1]):
                        continue
                    pr = prod(law([v[i]], [p]) for i in [0, 1] if not S[i])
                    answer += dz*law(S, [u, u])*pr*law([v[2]], [Q(1, 3)])
            values.append(answer)
        assert values[0] == 0
        linear = 4*values[1]-values[2]
        diff.append([derivative, linear, values[2]-linear])
    return diff


def interpolation():
    cases = curved = 0
    for t in (Q(0), Q(1, 5), Q(1, 2), Q(1)):
        rows = coefficients(t)
        for f in product(range(2), repeat=8):
            x, y, z = [sum(a*b for a, b in zip(f, col)) for col in zip(*rows)]
            assert x == y
            curved += z != 0
            cases += 1
    assert curved > 0
    emit("First-order replacement, one shared record", cases=cases, nonlinear=curved)


def oracle_checks():
    # A two-query phase circuit on eight addresses. Acceptance projects a
    # Walsh output after two phase queries with an intervening Walsh transform.
    # A global even-parity table is seven-wise independent.
    N = 8
    totals = [Counter() for _ in range(2)]
    for v in product([1, -1], repeat=N):
        for out in range(N):
            amp = sum(char(i, j)*char(j, out)*v[i]*v[j]
                      for i in range(N) for j in range(N))
            totals[int(prod(v) < 0)][out] += amp*amp
    assert totals[0] == totals[1]
    assert sum(totals[0].values()) == 128*N**3
    # Four bits with even parity are three-wise independent. The same
    # two-query circuit can have a different acceptance probability.
    N = 4
    gaps = []
    for perm in permutations(range(N)):
        prob = [0, 0]
        for v in product([1, -1], repeat=N):
            amp = sum(char(i, j)*v[i]*v[perm[j]] for i in range(N) for j in range(N))
            prob[int(prod(v) < 0)] += amp*amp
        gaps.append(Q(abs(prob[1]-prob[0]), 8*N**3))
    assert max(gaps) > 0
    emit("Degree four, two coherent queries", seven_wise=True, three_wise_gap=str(max(gaps)))


def polynomial_mask():
    # Two distinct masks Ar+u are independent even for identically zero tree.
    count = 0
    for i, j in combinations(range(4), 2):
        freq = Counter()
        for a, b, u in product(range(4), repeat=3):
            def val(r):
                return u ^ int(char(r, a) < 0) ^ (2*int(char(r, b) < 0))
            freq[val(i), val(j)] += 1
        assert len(freq) == 16 and set(freq.values()) == {4}
        count += 1
    emit("Pairwise independent two-bit affine offsets", pairs=count, offsets=64)


def tree_checks():
    # Arbitrary deterministic two-bit seed expansion, including the zero map.
    num = 0
    for double in ((0, 0, 0, 0), (12, 9, 7, 10), (6, 5, 6, 5)):
        def descend(k, r):
            for b in r:
                k = (double[k] >> (2*b)) & 3
            return k
        for k, s, a, r_star in product(range(4), range(8), range(2), range(8)):
            path = [(r_star >> j) & 1 for j in range(3)]
            siblings = [descend(k, path[:i]+[1-path[i]]) for i in range(3)]
            for r in range(8):
                r_bits = [(r >> j) & 1 for j in range(3)]
                original = descend(k, r_bits)
                if r != r_star:
                    i = next(i for i in range(3) if r_bits[i] != path[i])
                    assert descend(siblings[i], r_bits[i+1:]) == original
                arm = a ^ (char(r, s) < 0)
                left, right = (arm if r >= r_star else 0), (arm if r > r_star else 0)
                assert (left != right) == (r == r_star and arm)
                num += 1
    emit("Puncture and two consecutive threshold programs", addresses=num)


def preimage_checks():
    # Full deterministic input includes two-bit mode, seed, one normal coin,
    # and a two-bit arbitrary code field. Intentionally permit tag collisions.
    cases = alt = 0
    for tag in [(0, 0, 0, 0), (3, 2, 3, 2), (5, 12, 14, 8)]:
        def fun(mode, seed, coin, junk):
            return tag[seed], (junk if mode == 0 else (seed ^ coin))
        for mode, s, c, j in product(range(4), range(4), range(2), range(4)):
            y = fun(mode, s, c, j)
            for x in range(4):
                assert (fun(0, x, 0, y[1]) == y) == (tag[x] == tag[s])
                alt += int(x != s and tag[x] == tag[s])
                cases += 1
    emit("All preimages open a tag, every opening works", tests=cases, alternative=alt)


if __name__ == "__main__":
    fourier()
    interpolation()
    oracle_checks()
    polynomial_mask()
    tree_checks()
    preimage_checks()
