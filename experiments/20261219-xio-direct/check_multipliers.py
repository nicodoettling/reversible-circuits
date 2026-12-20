"""Q121 Sections 5 and 6: dyadic translations, collisions and modal scores."""

from collections import Counter
from itertools import product
import json


def mul(x, y, modulus):
    top = 1 << (modulus.bit_length()-1)
    v = 0
    while y:
        if y & 1:
            v ^= x
        x <<= 1
        if x & top:
            x ^= modulus
        y >>= 1
    return v


def bits(x, n):
    return tuple((x >> j) & 1 for j in range(n))


def cost(data, b):
    # The per-cell expectation is the interval length. Include empty cells.
    n = len(data[0][0])
    size = 1 << n
    m = n-b
    tag_bits = b+(b+1)//2
    total = 0
    collisions = 0
    for j in range(m+1):
        by_level = [Counter() for _ in range(b+1)]
        grouped = Counter()
        for x, (a, v) in enumerate(data):
            tag = a[m:m+tag_bits//2]+v[m:m+tag_bits-tag_bits//2]
            for ell, counts in enumerate(by_level):
                counts[v[:j]+a[j:m]+tag[:ell]] += 1
            if j < m:
                grouped[v[:j]+a[j+1:m]+tag+bits(x, 2*b)] += 1
        for ell, counts in enumerate(by_level):
            length = 1 << (b-ell)
            total += sum(c*c for c in counts.values()) - length*size
        collisions += sum(c*(c-1) for c in grouped.values())
    return total, collisions


stats = Counter()
for n, b, mod in ((4, 1, 19), (5, 2, 37)):
    size = 1 << n
    m = n-b
    chart = [[bits(mul(x, a, mod), n) for x in range(size)]
             for a in range(size)]
    records = list(range(size))
    for j in range(n):
        records = [x ^ (1 << ((j+2) % n)) if x >> j & 1 and x >> ((j+1) % n) & 1
                   else x for x in records]
    assert len(set(records)) == size
    total_w = total_c = 0
    for a, v in product(range(1, size), repeat=2):
        data = [(chart[a][x], chart[v][y]) for x, y in enumerate(records)]
        score = cost(data, b)
        total_w += score[0]
        total_c += score[1]
        for offset in (1, size-1, size//2+2):
            shifted = [(tuple(u ^ z for u, z in zip(l, bits(offset, n))),
                        tuple(u ^ z for u, z in zip(r, bits(offset//2+1, n))))
                       for l, r in data]
            assert cost(shifted, b) == score
            stats["translations"] += 1
        stats["multiplier_pairs"] += 1
    assert total_w <= 4*(m+1)*(b+1)*size*(size-1)**2
    assert total_c*(1 << (2*b+(b+1)//2-1)) <= m*size*(size-1)**2
    stats["ordered_collisions"] += total_c

for values in product(range(4), repeat=6):
    anchor, row = values[:3], values[3:]
    modes = {}
    for label in sorted(set(anchor)):
        counts = Counter(y for a, y in zip(anchor, row) if a == label)
        modes[label] = max(range(4), key=counts.__getitem__)
    agreement = sum(modes[a] == y for a, y in zip(anchor, row))
    sign_sum = sum((-1)**(mul(z, modes[a] ^ y, 7) & 1)
                   for z in range(4) for a, y in zip(anchor, row))
    assert sign_sum == 4*agreement
    stats["modal_tables"] += 1
    stats["inexact"] += int(agreement < 3)
assert stats["ordered_collisions"] and stats["inexact"]
print(json.dumps(stats, indent=2, sort_keys=True))
