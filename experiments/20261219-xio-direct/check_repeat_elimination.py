"""Deterministic Q123 Section 5: eliminate hidden values on formal pairs."""

from collections import Counter
from itertools import product
import json


def step(row, i, gate):
    j, k, shift = gate
    return row[i] ^ (row[j] & row[k]) ^ (row[(i+2) % n] if shift else 0)


def bits(x):
    return [(x >> i) & 1 for i in range(n)]


def degree(f):
    for i in range(2*n):
        bit = 1 << i
        for x in range(1 << (2*n)):
            if x & bit:
                f[x] ^= f[x ^ bit]
    return max((x.bit_count() for x, b in enumerate(f) if b), default=0)


n = 5
N = 1 << n
stats = Counter()
for mid in product((1, 2, 3), repeat=5):
    order = (0, *mid, 4)
    extra = len(order)-len(set(order))
    gates = [((i+1+j%2) % n, (i+3+j%2) % n, j % 3 == 2)
             for j, i in enumerate(order)]
    last = {i: j for j, i in enumerate(order)}
    checks = [[] for _ in range(n)]
    for x in range(N):
        out = bits(x)
        for i, gate in zip(order, gates):
            out[i] = step(out, i, gate)
        for y in range(N):
            row, target = bits(x), bits(y)
            ok = True
            for j, (i, gate) in enumerate(zip(order, gates)):
                value = step(row, i, gate)
                if j == last[i]:
                    checks[i].append(value ^ target[i])
                    ok &= value == target[i]
                    row[i] = target[i]
                else:
                    row[i] = value
            for i in range(n):
                if i not in last:
                    checks[i].append(row[i] ^ target[i])
                    ok &= row[i] == target[i]
            assert ok == (out == target)
            stats["formal_pairs"] += 1
    for f in checks:
        d = degree(f)
        assert d <= extra+2
        stats["above_quadratic"] += (d > 2)
        stats["equations"] += 1
    stats["schedules"] += 1

assert stats["above_quadratic"]
# 2 H_2(1/1000) < 1/32, by integer exponentiation.
assert 1000**(1000*64) < (1 << 1000)*999**(999*64)
stats["entropy_bound"] = True
print(json.dumps(stats, indent=2, sort_keys=True))
