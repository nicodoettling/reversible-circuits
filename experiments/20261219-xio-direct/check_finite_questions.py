"""Deterministic small checks of the Q119 projection and literal counting identities."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, lcm, prod
import json


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def norm2(a):
    return sum(dot(y, y) for y in a)


def project(table, v):
    return [[x*dot(y, v)/dot(v, v) for x in v] for y in table]


def difference(a, b):
    return [[x-y for x, y in zip(v, w, strict=True)]
            for v, w in zip(a, b, strict=True)]


def check_energy(table, directions, stats):
    size = norm2(table)
    rank = len(directions)
    for i, v in enumerate(directions):
        assert all(not dot(v, w) for w in directions[:i])
    tau = sum(norm2(project(table, v)) for v in directions)/size
    if not tau:
        return
    residual = table
    captured = F(0)
    steps = 0
    while captured < tau*size/4:
        assert sum(norm2(project(residual, v)) for v in directions) >= tau*size/4
        gains = [norm2(project(residual, y)) if dot(y, y) else F(0)
                 for y in residual]
        gram = sum(dot(y, z)**2 for y in residual for z in residual)
        assert gram == sum(dot(y, y)*g for y, g in zip(residual, gains, strict=True))
        assert gram >= tau**2*size**2/(16*rank)
        best = max(gains)
        assert best >= tau**2*size/(16*rank)
        selected = residual[gains.index(best)]
        residual = difference(residual, project(residual, selected))
        captured += best
        assert norm2(residual) + captured == size
        stats['projection_updates'] += 1
        steps += 1
    stats['multistep'] += int(steps > 1)
    assert steps <= 4*rank/tau
    model = difference(table, residual)
    assert sum(dot(x, y) for x, y in zip(table, model, strict=True)) == captured
    rounded = [[F(round(t*4096), 4096) for t in row] for row in model]
    assert sum(dot(x, y) for x, y in zip(table, rounded, strict=True)) >= tau*size/8
    clipped = [[max(F(-1), min(F(1), v)) for v in row] for row in rounded]
    assert sum(dot(x, y) for x, y in zip(table, clipped, strict=True)) >= tau*size/8
    cuts = sorted({F(-1), F(1)} | {v for row in clipped for v in row})
    score = max(sum(s*(1 if u+v < 2*t else -1)
                    for x, y in zip(table, rounded, strict=True)
                    for s, t in zip(x, y, strict=True))
                for u, v in zip(cuts, cuts[1:]))
    assert score >= tau*size/8
    stats['positive_energy_cases'] += 1


stats = Counter()
for signs in product((-1, 1), repeat=9):
    table = [list(map(F, signs[j:j+3])) for j in (0, 3, 6)]
    for v in ((1, 1, 1), (2, 0, -1), (0, 1, 0)):
        check_energy(table, [list(map(F, v))], stats)
    stats['sign_tables'] += 1

for n in (8, 16):
    table = [[F((-1)**((i & j).bit_count())) for j in range(n)] for i in range(n)]
    check_energy(table, table, stats)
    check_energy(table, table[1:], stats)
assert stats['multistep'] == 4

for bound in range(3, 41):
    moduli = []
    for p in range(2, bound+1):
        if any(p % u == 0 for u in range(2, p)):
            continue
        power = p
        while power*p <= bound:
            power *= p
        moduli.append(power)
    modulus = prod(moduli)
    assert modulus == lcm(*range(1, bound+1))
    for j in range(bound+1):
        assert modulus % comb(bound, j) == 0
        stats['binomial_valuations'] += 1
    coefficients = [modulus//p * pow(modulus//p, -1, p) for p in moduli]
    for x in range(-100, 101):
        a = (x*37, -x-1, 99)
        b = (x-75, -32, x)
        value = dot(a, b)
        if 2*abs(value) >= modulus:
            continue
        residues = [dot([y % p for y in a], [z % p for z in b]) % p for p in moduli]
        expanded = dot(residues, coefficients)
        assert expanded < sum(moduli)*modulus
        lifted = (expanded + (modulus-1)//2) % modulus - (modulus-1)//2
        assert lifted == value
        stats['signed_reconstructions'] += 1
        stats['negative_values'] += int(value < 0)

for k, z in ((1, 3), (2, 4), (3, 5)):
    full = 0
    hits = Counter()
    for diagonals in range(1 << (z+k-1)):
        rows = [(diagonals >> i) & ((1 << z)-1) for i in range(k)]
        for x in range(1, 1 << z):
            image = sum(((x & m).bit_count() & 1) << j for j, m in enumerate(rows))
            hits[x, image] += 1
        full += int(len({sum(((x & m).bit_count() & 1) << j
                                 for j, m in enumerate(rows))
                         for x in range(1 << z)}) == 1 << k)
        stats['toeplitz_matrices'] += 1
    assert min(hits.values()) == max(hits.values()) == 1 << (z-1)
    assert full > (1 << (z+k-1))*(1-F(1, 1 << (z-k)))
    stats['full_rank'] += full

print(json.dumps(stats, indent=2, sort_keys=True))
