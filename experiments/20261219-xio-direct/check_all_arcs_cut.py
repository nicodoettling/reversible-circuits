"""Q226. Exhaustive functional and combinatorial checks, no random draws."""

from collections import defaultdict
from itertools import permutations, product
import json


def family(p, d):
    a = [(0, 3+i) for i in range(p)]
    b = [(1, 0, 3+p+j) for j in range(p)]
    c = [(1, 3+i, 3+p+j) for i, j in product(range(p), repeat=2)]
    e = [(1, 3+2*p+i, 3+2*p+d+j) for i, j in product(range(d), repeat=2)]
    return a + b + a + b + c + e


def table(n, word):
    result = []
    for x in range(1 << n):
        y = x
        for target, *controls in reversed(word):
            if all(y >> c & 1 for c in controls):
                y ^= 1 << target
        result.append(y)
    return tuple(result)


def single(p, d):
    gates = family(p, d)
    n = 3 + 2*p + 2*d
    m = len(gates)
    # Pack the truth tables of each wire into an integer.
    wires = [sum(1 << x for x in range(1 << n) if x >> j & 1) for j in range(n)]
    masks = set()
    for mask in range(1 << m):
        w = wires.copy()
        for i in reversed(range(m)):
            if mask >> i & 1:
                gate = gates[i]
                control = w[gate[1]]
                if len(gate) == 3:
                    control &= w[gate[2]]
                w[gate[0]] ^= control
        if w == wires:
            masks.add(mask)
    full = (1 << (m-d*d)) - 1
    short = 1 | (1 << (2*p))
    assert {short, full} <= masks and len(masks) == 1 << (2*p)
    dist = min((full ^ u).bit_count() for u in masks if u != full)
    assert dist == p+2

    # Check the displayed transfer path on every input using ordinary tables.
    eye = tuple(range(1 << n))
    t = tuple((x & ~7) | (1, 0, 2, 4, 3, 5, 6, 7)[x & 7] for x in eye)
    mask = short
    steps = 0
    for i in range(m):
        if (short ^ full) >> i & 1:
            mask ^= 1 << i
            steps += 1
            g = [gate for j, gate in enumerate(gates) if mask >> j & 1]
            assert mul(t, table(n, g[::-1] + g)) == t
    assert mask == full and steps + 2 == m-d*d
    return dict(p=p, d=d, masks=1 << m, identities=len(masks),
                isolation=dist, path=steps+2)


def mul(a, b):
    return tuple(a[x] for x in b)


def inv(a):
    b = [0]*len(a)
    for i, x in enumerate(a):
        b[x] = i
    return tuple(b)


def small_line():
    t0 = (1, 0, 2, 4, 3, 5, 6, 7)
    G = {u + tuple(x+4 for x in u) for u in permutations(range(4))}
    assert G & {mul(t0, mul(g, t0)) for g in G} == {tuple(range(8))}
    gates = family(1, 1)
    n, m = 7, len(gates)
    eye = tuple(range(1 << n))
    t = tuple((x & ~7) | t0[x & 7] for x in eye)
    J = [table(n, [g for j, g in enumerate(gates) if mask >> j & 1])
         for mask in range(1 << m)]
    # Match the two halves by their literal products. Bits in a reversed
    # payload are indexed in the order of the forward copy.
    left = defaultdict(list)
    right = []
    for h, center in enumerate((eye, t)):
        for i, j in product(range(len(J)), repeat=2):
            half = mul(inv(J[i]), mul(center, J[j]))
            left[mul(inv(half), t)].append((h, i, j))
            right.append((half, h, i, j))
    counts = [0]*4
    pivots = (0, 1, 4, 5)
    free = [j for j in range(4*m) if j//m in (1, 2) or j % m not in pivots]
    lookup = {}
    for half, f, u, v in right:
        for e, i, j in left[half]:
            counts[2*e+f] += 1
            if (e, f) == (0, 1):
                line = i | (j << m) | (u << (2*m)) | (v << (3*m))
                key = line & sum(1 << x for x in free)
                assert key not in lookup
                lookup[key] = line
    assert counts == [0, 1 << len(free), 1 << len(free), 0]
    largest = 0
    for j in free:
        base = 3*m if j//m == 3 else 0
        pivot = (0, 1, 0, 1, 4, 5)[j % m]
        allowed = (1 << j) | (1 << (base+pivot))
        if pivot in (0, 1):
            allowed |= 1 << (base+4)
        for key, line in lookup.items():
            diff = line ^ lookup[key ^ (1 << j)]
            assert diff & ~allowed == 0
            largest = max(largest, diff.bit_count())
    assert largest == 3
    return dict(counts_00_01_10_11=counts, free=len(free),
                targeted_flips=len(free)*len(lookup), largest=largest)


if __name__ == "__main__":
    print(json.dumps({"single": [single(p, d) for p, d in ((1, 1), (1, 2), (2, 2))],
                      "line": small_line()}, indent=2))
