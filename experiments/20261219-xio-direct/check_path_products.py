"""Q129/131: actual nested bank programs, path sums and exact price bounds."""

from collections import Counter, defaultdict
from itertools import combinations
import json
from math import comb


stats = Counter()


def supports(n, d):
    for j in range(min(n, d)+1):
        for subset in combinations(range(n), j):
            yield sum(1 << i for i in subset)


def make_rule(length, d, seed):
    return {s for s in supports(length, d)
            if ((19*s + 3*seed + (s ^ seed).bit_count()) % 7) < 3}


def test(rule, arg):
    return sum((s & arg) == s for s in rule) % 2


def terms(rule, split):
    groups = defaultdict(set)
    for s in sorted(rule):
        groups[s >> split].add(s & ((1 << split)-1))
    return groups.items()


def graph(ops, output, k):
    j0 = max(0, len(ops)-k)
    split = raw + j0
    vertices = 1
    layer = {}
    edges = []
    for support, coeff in terms(output, split):
        layer[support] = vertices
        edges.append((0, vertices, coeff))
        vertices += 1
    for j in reversed(range(j0, len(ops))):
        bit = 1 << (j-j0)
        following = {}
        for support, source in layer.items():
            branches = terms(ops[j], split) if support & bit else [(0, {0})]
            for b, coeff in branches:
                nxt = (support & ~bit) | b
                if nxt not in following:
                    following[nxt] = vertices
                    vertices += 1
                edges.append((source, following[nxt], coeff))
        layer = following
    assert set(layer) <= {0}
    sink = layer.get(0, vertices)
    assert sink < bank-2
    stats["path_graphs"] += 1
    return j0, sink, edges


def act(ops, output, k, x, rows, p, q):
    # Execute the product on all basis columns at once. A child may
    # temporarily use even the two coordinates reserved by its parent.
    if not ops:
        if test(output, x):
            rows[p] ^= rows[q]
        stats["raw_controls"] += 1
        return
    before = rows.copy()
    j0, sink, edges = graph(ops, output, k)
    names = [i for i in range(bank) if i not in (p, q)]
    for _ in range(2):
        rows[names[0]] ^= rows[q]
        for s, t, coeff in edges:
            act(ops[:j0], coeff, k, x, rows, names[t], names[s])
        rows[p] ^= rows[names[sink]]
        for s, t, coeff in reversed(edges):
            act(ops[:j0], coeff, k, x, rows, names[t], names[s])
    state = x
    for j, rule in enumerate(ops):
        state |= test(rule, state) << (raw+j)
    before[p] ^= before[q] * test(output, state)
    assert rows == before
    stats["nested_bank_actions"] += 1


raw = 3
bank = 24
for k in (2, 3):
    for d in (2, 3, 4):
        for seed in range(4):
            ops = [make_rule(raw+j, d, 17*j+seed) for j in range(k+2)]
            out = make_rule(raw+len(ops), d, 31*seed+9)
            for x in range(1 << raw):
                act(ops, out, k, x, [1 << i for i in range(bank)], seed, 7+x)
                stats["outer_actions"] += 1

# Group localization: the full transvection may move many pairs.
for size in range(3, 9):
    points = range(1 << size)
    triple = {1: 0, 0: 4, 4: 1}
    inv = {b: a for a, b in triple.items()}
    for bit in (0, 1):
        for i in points:
            j = inv.get(i, i)
            j ^= 2*(j & bit)
            j = triple.get(j, j)
            j ^= 2*(j & bit)
            assert j == ({1: 3, 3: 0, 0: 1}.get(i, i) if bit else i)
            stats["slot_checks"] += 1

# Q129: uniform rational layer bound at the quadratic and quartic roots.
for d, a, b in [(2, 62, 100), (4, 33, 40)]:
    assert a**(d-1)*(a+b) > b**d
    for k in range(1, 49):
        for j in range(k+1):
            count = sum(comb(k-j, i) for i in range(min(k-j, d+(d-1)*j)+1))
            assert count*a**d*b**k <= b**d*(a+b)**k
            stats["layer_bounds"] += 1
# Q131: verify both inequalities over the integers at the actual k.
k = 4096
assert 8*(k+2)*40**4*73**k*(k+1)**4*2**26*8**k < 33**4*40**k*15**k
assert 8*(k+2)*4**k*2**26*8**k < 15**k*2**(4*k-6)
assert 15**12 < 8**12*2**11
assert 48*256 + 11*1000*256 + 48*1000 < 15*1000*48*16
assert 33**16 < 2*32**16 and 4**16 > 2*3**16 and 4*8*4 < 3*15*3
stats["window_bounds"] = True
print(json.dumps(stats, indent=2, sort_keys=True))
