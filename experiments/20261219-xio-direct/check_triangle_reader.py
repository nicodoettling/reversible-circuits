"""Q74: exact binary cycle splits, triangle parity, and noisy signs."""
from collections import Counter
from itertools import product
import json


def triangle(width):
    counts = Counter((a & b) ^ (b & c) ^ (c & a)
                     for a, b, c in product(range(1 << width), repeat=3))
    assert len(counts) == 1 << width
    assert set(counts.values()) == {1 << (2 * width)}
    return sum(counts.values())


def cycle(v):
    mask = (1 << v) - 1
    offsets = [(e ^ (e >> 1) ^ ((e & 1) << (v-1))) & mask for e in range(1 << v)]
    for target in range(1 << v):
        law = Counter(target ^ off for off in offsets)
        assert len(law) == 1 << (v-1)
        assert all(y.bit_count() % 2 == target.bit_count() % 2 and n == 2
                   for y, n in law.items())
    return 1 << (2 * v)


def sign(x, m):
    return 1 - 2 * ((x >> m) & 1)


def correlations(v):
    # Table entries are twice the expected sign on the four two-bit columns.
    # Accumulate unnormalized moments of the XOR by integer convolution.
    checks = 0
    for table in product(range(-2, 3), repeat=4):
        mass = [1, 0, 0, 0]
        for _ in range(v):
            mass = [sum(mass[z ^ y] * table[y] for y in range(4)) for z in range(4)]
        for m in (0, 1):
            theta = sum(value * sign(y, m) for y, value in enumerate(table))
            for record in range(4):
                moment = sum(sign(c, m) * mass[record ^ c] for c in range(4))
                assert moment == sign(record, m) * theta ** v
                checks += 1
    return checks


def mul(a, b):
    return tuple(((b[0] if u & 1 else 0) ^ (b[1] if u & 2 else 0)) for u in a)


def tr(a):
    x, y = a
    return ((x & 1) | ((y & 1) << 1), ((x & 2) >> 1) | (y & 2))


def frames():
    # Exhaust the two-dimensional version, including non-permutation frames.
    unit, swap = (1, 2), (2, 1)
    pairs = [(tr(u), v) for u, v in product(product(range(4), repeat=2), repeat=2)
             if mul(tr(u), v) == unit]
    assert len(pairs) == 6 and all(mul(v, ut) == unit for ut, v in pairs)
    checks = 0
    for (u0, v0), (u1, v1) in product(pairs, repeat=2):
        for p, q in product((unit, swap), repeat=2):
            left = mul(u0, mul(p, v1))
            right = mul(u1, mul(q, v0))
            assert mul(left, right) == mul(u0, mul(mul(p, q), v0))
            checks += 1
    return checks


if __name__ == "__main__":
    print(json.dumps(dict(triangle_inputs=triangle(4),
                          cycle_splits=sum(map(cycle, (8, 9))),
                          corrected_signs=sum(map(correlations, (8, 9))),
                          frame_products=frames()), sort_keys=True, indent=2))
