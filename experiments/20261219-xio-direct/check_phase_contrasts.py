"""Finite Boolean table and rounding checks for Q93-Q94. No security tests."""

from itertools import combinations, product
import json
from math import comb


def linear(rows, selector):
    x = 0
    for pos, value in enumerate(rows):
        if (selector >> pos) & 1:
            x ^= value
    return x


def basis(rows):
    pivots = {}
    for j, v in enumerate(rows):
        mask = 1 << j
        while v:
            bit = v.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = v, mask
                break
            row, coeff = pivots[bit]
            v ^= row
            mask ^= coeff
    return pivots


def coordinates(rows, target):
    pivots = basis(rows)
    mask = 0
    while target:
        bit = target.bit_length() - 1
        if bit not in pivots:
            return None
        row, coeff = pivots[bit]
        mask ^= coeff
        target ^= row
    return mask


def greedy(offsets, spaces):
    shared = ()
    added = 0
    for a, v in zip(offsets, spaces):
        if coordinates(shared + v, a) is None:
            shared += v + (a,)
            added += 1
    residual = []
    for a, v in zip(offsets, spaces):
        choice = coordinates(shared + v, a)
        u = a ^ linear(v, choice >> len(shared))
        assert u == linear(shared, choice)
        residual.append(u)
    return added, len(basis(shared)), residual


def affine_cases():
    count = strict = tight = 0
    for nrows, width, k in ((3, 2, 1), (2, 2, 2), (2, 3, 1)):
        alphabet = range(1 << width)
        for data in product(alphabet, repeat=(k + 1) * nrows):
            offsets = data[::k+1]
            spaces = [data[i+1:i+1+k] for i in range(0, len(data), k + 1)]
            cosets = [{a ^ linear(v, b) for b in range(1 << k)}
                      for a, v in zip(offsets, spaces)]
            r = min(len(basis(rows)) for rows in product(*cosets))
            g = max(len(basis([e for i in indices for e in spaces[i]]))
                    for indices in combinations(range(nrows), r))
            steps, dimension, rows = greedy(offsets, spaces)
            actual = len(basis(rows))
            assert all(x in coset for x, coset in zip(rows, cosets))
            assert steps <= r <= actual <= dimension <= r + g
            strict += actual > r
            tight += actual > r and actual == r + g
            count += 1
    return dict(cases=count, nonoptimal=strict, tight_nonoptimal=tight)


def grid_bits():
    count = 0
    for m in (2, 4, 8, 16):
        for z in product(range(m), repeat=3):
            for a in range(m):
                values = [((a + sum(c for j, c in enumerate(z) if x >> j & 1)) % m)
                          // (m // 2) for x in range(8)]
                for bit in (1, 2, 4):
                    for x in range(8):
                        if x & bit:
                            values[x] ^= values[x ^ bit]
                assert all(not c or x.bit_count() <= m // 2 for x, c in enumerate(values))
                count += 1
    return count


def transform_cases():
    count = wraps = 0
    q, length = 1 << 20, 8
    half = q // 2
    for kind in ("prefix", "mobius"):
        for truth, step in product(range(1 << length), (0, 1, -1, 174763, half)):
            def transform(values):
                if kind == "prefix":
                    return [values[0]] + [x-y for x, y in zip(values[1:], values)]
                return [sum((-1)**((i ^ j).bit_count()) * values[j]
                            for j in range(length) if i & j == j) for i in range(length)]

            def inverse(bits):
                if kind == "prefix":
                    return [sum(bits[:i+1]) % 2 for i in range(length)]
                return [v % 2 for v in transform(bits)]

            f = [(truth >> i) & 1 for i in range(length)]
            base = [step * i + (q // 8) * (i**3) for i in range(length)]
            errors = [(i+truth) % 3 - 1 for i in range(length)]
            observed = [(b + e + half*y) % q for b, e, y in zip(base, errors, f)]
            y = transform(observed)
            bound = 4 * length
            shift = next(l * half // bound for l in range(bound)
                         if all(min(z % half, (-z) % half) >= half // (4*bound)
                                for z in (v + l * half // bound for v in y)))
            predicted = [(v + shift) % q // half for v in y]
            correction = [(v + shift) % q // half for v in transform(base)]
            recovered = inverse([p ^ c for p, c in zip(predicted, correction)])
            assert recovered == f
            wraps += any(v < 0 or v >= q for v in y)
            count += 1
    return dict(cases=count, noncanonical_before_reduction=wraps)


def packing():
    cases = 0
    for a in (2, 3):
        size = 1 << a
        maps = [p for p in product(range(size), repeat=a) if len(basis(p)) == a]
        for t in range(1, a + 1):
            bound = 4 * 2**(a*a - t*t)
            family = []
            for p in maps:
                collisions = sum(len(basis([x ^ y for x, y in zip(p, v)])) <= a-t
                                 for v in maps)
                assert collisions <= bound
                row = [linear(p, i) for i in range(size)]
                if all(sum(x == y for x, y in zip(row, r)) < 2**t for r in family):
                    family.append(row)
            assert 16 * len(family) >= 2**(t*t)
            for pair in combinations(family, 2):
                for w in range(size):
                    quotient = [w] if w else []
                    total = sum(len(basis(quotient + [1 << x, 1 << y])) - len(quotient)
                                for x, y in zip(*pair))
                    assert total >= 2 * (size - len(quotient)) - comb(2, 2) * 2**t
                    cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps(dict(affine=affine_cases(), digit_cases=grid_bits(),
                          transforms=transform_cases(), quotient_checks=packing()),
                     sort_keys=True, indent=2))
