"""Q126-127: deterministic squarefree identities, cut labels and prices."""

from collections import Counter
from itertools import product
import json
from math import comb


def mul(f, g):
    terms = set()
    for a in f:
        for b in g:
            terms ^= {a | b}
    return terms


def value(f, x):
    return sum((x & a) == a for a in f) % 2


def gates(order):
    for j, i in enumerate(order):
        others = [(i + a) % n for a in range(1, n)]
        a = j % len(others)
        yield i, *(others[a:] + others[:a])


def apply(x, ops):
    for i, a, b, c, d in ops:
        x ^= ((((x >> a) & (x >> b)) ^ ((x >> c) & (x >> d))) & 1) << i
    return x


def rules(ops, split, h):
    # At every final write freeze a triangular change of mask basis.
    last = {gate[0]: j for j, gate in enumerate(ops)}
    current = [{1 << i} for i in range(n)]
    masks, times, equations = [], [], []
    t = 0
    for j, (i, a, b, c, d) in enumerate(ops):
        if j == split:
            at_cut = current.copy(), masks.copy()
        q = current[i] ^ mul(current[a], current[b]) ^ mul(current[c], current[d])
        if j != last[i]:
            current[i] = q
            t += 1
            continue
        k = len(masks)
        mask = 1 << i
        frozen = {1 << (n+k)}
        for r in range(k):
            if (r+i) % 3:
                mask ^= masks[r]
                q ^= {1 << (n+r)}
                frozen ^= {1 << (n+r)}
        assert all(m.bit_count() <= t+2 for m in q)
        stats["nonquadratic_rules"] += any(m.bit_count() > 2 for m in q)
        for r, old in enumerate(times):
            # All frozen labels treated as batch inputs, also covering
            # any sublist labeled as batches with the others singles.
            bound = 2+t-old
            for m in q:
                assert (m >> (n+r)).bit_count() <= bound
                stats["suffix_checks"] += 1
                stats["strict_improvements"] += m.bit_count() > bound
        masks.append(mask)
        equations.append(q)
        current[i] = frozen
        times.append(t)
    if split == len(ops):
        at_cut = current.copy(), masks.copy()
    assert t == h and len(masks) == n
    assert all(m.bit_count() <= h+1 for f in at_cut[0] for m in f)
    for x in range(1 << n):
        y = apply(x, ops)
        args = x
        for j, (q, mask) in enumerate(zip(equations, masks)):
            bit = value(q, args)
            assert bit == (y & mask).bit_count() % 2
            args |= bit << (n+j)
            stats["equation_values"] += 1
    return at_cut


def recover(cut, x, y):
    polynomials, masks = cut
    label = sum(((mask & y).bit_count() % 2) << j for j, mask in enumerate(masks))
    args = x | (label << n)
    return label, sum(value(f, args) << j for j, f in enumerate(polynomials))


n = 5
stats = Counter()
for mid in product(range(n), repeat=4):
    order = [0, *mid, 4]
    order += [i for i in range(n) if i not in order]
    h = len(order)-n
    ops = list(gates(order))
    split = next(j for j in range(len(order)+1) if len(set(order[:j])) == n//2)
    left = rules(ops, split, h)
    right = rules(ops[::-1], len(ops)-split, h)
    labels = Counter()
    for x in range(1 << n):
        y = apply(x, ops)
        a, lhs = recover(left, x, y)
        b, rhs = recover(right, y, x)
        assert lhs == rhs == apply(x, ops[:split])
        labels[a, b] += 1
        stats["cut_checks"] += 1
    extra = n-len(left[1])-len(right[1])
    assert 0 <= extra <= h and set(labels.values()) == {1 << extra}
    stats["schedules"] += 1
    stats["nontrivial_fibers"] += extra > 0
assert stats["strict_improvements"] and stats["nonquadratic_rules"]
assert stats["nontrivial_fibers"]

# Discount bounds in both price inductions, using integer powers only.
assert 33**16 < 2*32**16 and 31**16*2 > 32**16
for d in range(1, 21):
    assert 32*(1 << (45*d)) <= 1 << (1024*d//8-1)
    for gap in range(101):
        copies = sum(comb(gap, a) for a in range(d))
        assert copies**16 <= 1 << (80*d+gap)
        stats["price_checks"] += 1
assert 32*(1 << 90) <= 1 << (4096//8-1)
print(json.dumps(stats, indent=2, sort_keys=True))
