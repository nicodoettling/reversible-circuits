"""Small algebra checks for Q115; no source circuits or security tests."""

from collections import Counter
from functools import reduce
from itertools import permutations, product
from operator import xor
import json


def times(x, y, modulus):
    total = 0
    while y:
        if y & 1:
            total ^= x
        x <<= 1
        if x.bit_length() == modulus.bit_length():
            x ^= modulus
        y >>= 1
    return total


def dot(x, y):
    return reduce(xor, (mul[a][b] for a, b in zip(x, y, strict=True)), 0)


def determinant(a):
    # Tail series, as in Q115 Section 4, in characteristic two.
    m = len(a)
    out = [1] + [0]*m
    for i, row in enumerate(a):
        b = row[i+1:]
        c = [r[i] for r in a[i+1:]]
        w = [r[i+1:] for r in a[i+1:]]
        terms = [1, row[i]]
        for _ in range(m-1):
            terms.append(dot(b, c))
            c = [dot(r, c) for r in w]
        out = [dot(out[:j+1], terms[j::-1]) for j in range(m+1)]
    direct = 0
    for perm in permutations(range(m)):
        val = 1
        for row, j in zip(a, perm, strict=True):
            val = mul[val][row[j]]
        direct ^= val
    assert out[m] == direct
    return direct


def evaluate(coeff, x):
    result = 1
    for a in reversed(coeff):
        result = mul[result][x] ^ a
    return result


def multiply_y(coeff, vector):
    return [a ^ mul[vector[-1]][b]
            for a, b in zip([0] + vector[:-1], coeff, strict=True)]


def multiplication_matrix(coeff, v):
    rows = []
    for _ in coeff:
        rows.append(v)
        v = multiply_y(coeff, v)
    return rows  # Transpose does not change the determinant.


def check(coeff, n, stats):
    m = len(coeff)
    roots = [x for x in field if evaluate(coeff, x) == 0]
    stats['polynomials'] += 1
    stats['no_base_roots'] += int(not roots)
    derivative = list(coeff) + [1]
    derivative = [v if i % 2 else 0 for i, v in enumerate(derivative)][1:]
    def repeated(x):
        val = 0
        for a in reversed(derivative):
            val = mul[val][x] ^ a
        return val == 0
    stats['with_repeated_base_root'] += int(any(repeated(x) for x in roots))
    # Frobenius powers of Y in the quotient, checked against repeated shifts.
    powers = [[1]+[0]*(m-1)]
    for _ in range(len(field)):
        powers.append(multiply_y(coeff, powers[-1]))
    frob = [powers[1]]
    for i in range(1, n+1):
        sq = [mul[v][v] for v in frob[-1]]
        nxt = [dot(sq, [powers[2*j][k] for j in range(m)]) for k in range(m)]
        assert nxt == powers[1 << i]
        frob.append(nxt)
        stats['squarings'] += 1
    r = [a ^ b for a, b in zip(frob[n], powers[1], strict=True)]
    # B(Y)=Y^2 + c Y + a is an affine binary map. Include all offsets.
    for c, a in product((0, 1, 2), field):
        b = [v ^ mul[c][u] for v, u in zip(frob[1], frob[0], strict=True)]
        b[0] ^= a
        common = any(mul[x][x] ^ mul[c][x] ^ a == 0 for x in roots)
        dets = []
        for t in range(m+1):
            value = [u ^ mul[t][v] for u, v in zip(r, b, strict=True)]
            dets.append(determinant(multiplication_matrix(coeff, value)))
        assert (not any(dets)) == common
        stats['common_root_checks'] += 1
        stats['determinants'] += len(dets)
        stats['positive_tests'] += int(common)
        stats['last_scalar_needed'] += int(not any(dets[:-1]) and dets[-1] != 0)


stats = Counter()
for n, modulus in ((2, 0b111), (3, 0b1011)):
    field = range(1 << n)
    mul = [[times(x, y, modulus) for y in field] for x in field]
    for m in range(1, 4):
        for coeff in product(field, repeat=m):
            check(coeff, n, stats)
assert all(stats[k] for k in ('last_scalar_needed', 'positive_tests',
                              'with_repeated_base_root', 'no_base_roots'))
print(json.dumps(stats, indent=2, sort_keys=True))
