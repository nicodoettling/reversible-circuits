"""Finite Boolean, incidence and expectation identities for Q62-Q63."""

from collections import Counter
from itertools import product
import json
from math import prod


def transform(values):
    out = list(values)
    step = 1
    while step < len(out):
        for i in range(len(out)):
            if i & step:
                out[i] ^= out[i ^ step]
        step *= 2
    return out


def cubic():
    highest = 0
    count = 0
    for gate, a, b in product(range(16), range(2), range(2)):
        values = []
        for mask in range(128):
            u, v, w, left, right, x, y = [(mask >> k) & 1 for k in range(7)]
            index = 2 * (a ^ u) + (b ^ v)
            label = ((gate >> index) & 1) ^ w
            values.append((right if label else left) ^ x ^ y)
        coeffs = transform(values)
        degree = max(i.bit_count() for i, t in enumerate(coeffs) if t)
        assert degree <= 3 and transform(coeffs) == values
        highest = max(highest, degree)
        count += len(values)
    pairs = 0
    for d in range(4):
        for z, q, a, b, c in product(range(2), repeat=5):
            if d == 3 and not (z and q):
                continue
            inputs = [a, b, c]
            factors = [(x,) for x in inputs[:d]]
            for i in range(d, 3):
                x = inputs[i]
                factors.append((x, x ^ (z * q if i == d else 1)))
            got = sum(prod(t) for t in product(*factors)) % 2
            assert got == z * q * prod(inputs[:d])
            pairs += 1
    return dict(internal_payload_rows=count, max_degree=highest, twin_cases=pairs)


def incidence():
    counts = {}
    for p in (3, 4, 5, 6, 8):
        for closed in [True, False]:
            seen = Counter()
            for edges in product(range(2), repeat=p if closed else p - 1):
                padded = edges if closed else edges + (0,)
                key = tuple(padded[i] ^ padded[i - 1] for i in range(p))
                assert not sum(key) % 2
                seen[key] += 1
            assert len(seen) == 2 ** (p - 1)
            assert set(seen.values()) == {2 if closed else 1}
            counts[str(p) + ('_cycle' if closed else '_path')] = sum(seen.values())
    return counts


def sign(a, b):
    return 1 - 2 * ((a & b).bit_count() % 2)


def xor_convolve(a, b):
    return [sum(a[x] * b[x ^ z] for x in range(len(a))) for z in range(len(a))]


def moments():
    # Flatten a 2 by 2 table into a four-bit integer; all sums are exact.
    domain = range(16)
    masks = Counter()
    for x, y in product(range(4), repeat=2):
        masks[sum(y << (2 * i) for i in range(2) if (x >> i) & 1)] += 1
    single = [masks[z] for z in domain]
    ranks = Counter()
    for c in domain:
        r0, r1 = c & 3, c >> 2
        rank = len({0, r0, r1, r0 ^ r1}).bit_length() - 1
        assert sum(single[z] * sign(c, z) for z in domain) == 16 >> rank
        ranks[rank] += 1
    total = 0
    for k in [1, 2, 3]:
        bias = single
        for _ in range(2 * k - 1):
            bias = xor_convolve(bias, single)
        assert sum(bias) == 16 ** (2 * k)
        for word in (0x0001, 0x6014, 0x1010, 0x5555, 0x6969, 0xFFFF):
            f = [1 - 2 * ((word >> x) & 1) for x in domain]
            fourier = [sum(f[x] * sign(c, x) for x in domain) for c in domain]
            assert sum(t * t for t in fourier) == 16 ** 2
            split = f
            for p in range(2, 7):
                split = xor_convolve(split, f)
                blurred = xor_convolve(split, bias)
                for z in domain:
                    rhs = sum(fourier[c] ** p * sign(c, z)
                              * sum(bias[x] * sign(c, x) for x in domain)
                              for c in domain)
                    assert 16 * blurred[z] == rhs
                    main = fourier[0] ** p * sum(bias)
                    assert abs(rhs - main) * 2 ** (2 * k) <= 16 ** p * sum(bias)
                    total += 1
    return dict(rank_counts=dict(ranks), split_moments=total)


if __name__ == "__main__":
    print(json.dumps(dict(cubic=cubic(), incidence=incidence(), moments=moments()),
                     indent=2, sort_keys=True))
