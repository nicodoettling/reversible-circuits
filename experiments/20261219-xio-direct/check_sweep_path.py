"""Small Q123 Section 6 mixed-coordinate path checks, independent of the hidden order."""

from collections import Counter
from itertools import permutations
import json


def dot(x, y):
    return (x & y).bit_count() & 1


def solve(table, left, right, n):
    size = 1 << n
    cols = [[dot(x, l) for x in range(size)] for l in left]
    cols += [[dot(y, r) for y in table] for r in right]
    prev = {tuple(range(n)): ()}
    for _ in range(n):
        layer = {}
        for state, path in prev.items():
            for a in state:
                if a >= n:
                    continue
                common = tuple(t for t in state if t != a)
                address = [sum(cols[t][x] << j for j, t in enumerate(common))
                           for x in range(size)]
                for b in range(n, 2*n):
                    dest = tuple(sorted(common+(b,)))
                    if b in state or dest in layer:
                        continue
                    q = [None]*(size//2)
                    for x, v in enumerate(address):
                        bit = cols[a][x] ^ cols[b][x]
                        if q[v] is not None and q[v] != bit:
                            break
                        q[v] = bit
                    else:
                        assert None not in q
                        for j in range(n-1):
                            for v in range(size//2):
                                if v & (1 << j):
                                    q[v] ^= q[v ^ (1 << j)]
                        monomials = tuple(i for i, t in enumerate(q) if t)
                        if all(i.bit_count() <= 2 for i in monomials):
                            layer[dest] = path+((a, b, common, monomials),)
                        else:
                            stats["rejected_high_degree"] += 1
        prev = layer
    return prev.get(tuple(range(n, 2*n)))


def execute(x, path, left):
    labels = {j: dot(x, v) for j, v in enumerate(left)}
    for a, b, common, q in path:
        pos = sum(labels[j] << i for i, j in enumerate(common))
        labels[b] = labels.pop(a) ^ (sum((pos & v) == v for v in q) & 1)
    return tuple(labels[i] for i in sorted(labels))


def witness(x, order, left, right):
    value = sum(dot(x, v) << j for j, v in enumerate(left)) ^ 7
    for i in order:
        a, b, c = [j for j in range(len(order)) if j != i]
        value ^= ((dot(value, (1 << a) | (1 << c)) & dot(value, 1 << b)) << i)
    return sum(dot(value ^ 11, v) << j for j, v in enumerate(right))


stats = Counter()
for order in permutations(range(4)):
    for left, right in (([1, 2, 4, 8], [2, 8, 1, 4]), ([3, 5, 7, 11], [3, 2, 12, 8])):
        inv = [next(mask for mask in range(1, 16) if
                    all(dot(mask, sum(dot(x, v) << j for j, v in enumerate(right))) ==
                        dot(x, 1 << i) for x in range(16))) for i in range(4)]
        table = [witness(x, order, left, right) for x in range(16)]
        assert len(set(table)) == 16
        path = solve(table, sorted(left), sorted(inv), 4)
        assert path and len(path) == 4
        for x, y in enumerate(table):
            assert execute(x, path, sorted(left)) == tuple(dot(y, v) for v in sorted(inv))
            stats["point_checks"] += 1
        stats["paths"] += 1
# A cubic target flip on five wires is legal via a borrowed bit, but
# no one-pass quadratic path exists in these fixed coordinate bases.
basis = [1, 2, 4, 8, 16]
assert not solve([x ^ (x & 14 == 14) for x in range(32)], basis, basis, 5)
assert stats["rejected_high_degree"]
print(json.dumps(stats, indent=2, sort_keys=True))
