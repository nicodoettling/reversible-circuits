"""Finite Q124-125 checks. Small thresholds exercise both paths, not asymptotic costs."""

from collections import Counter
from itertools import combinations
from math import comb, factorial
from functools import reduce
from operator import xor
import json


def dot(x, y):
    return (x & y).bit_count() & 1


def read(x, masks):
    return sum(dot(x, v) << j for j, v in enumerate(masks))


def span(vectors):
    result = [0]
    for v in vectors:
        result += [x ^ v for x in result]
    return set(result)


def extend(pivots, x, label=0):
    while x:
        i = x.bit_length()-1
        if i not in pivots:
            pivots[i] = x, label
            return None
        row, code = pivots[i]
        x, label = x ^ row, label ^ code
    return label


def eligible(f, masks, degree):
    # Return one expression per nonzero coset, with no supplied basis.
    monomials, pivots, choices = [], {}, {}
    points = [x | (read(y, masks) << n) for x, y in enumerate(f)]
    for d in range(degree+1):
        for subset in combinations(range(n+len(masks)), d):
            term = sum(1 << v for v in subset)
            col = sum(int(t & term == term) << x for x, t in enumerate(points))
            extend(pivots, col, 1 << len(monomials))
            monomials.append(term)
    known = span(masks)
    for v in range(1, size):
        if v in known or min(v ^ w for w in known) != v:
            continue
        col = sum(dot(y, v) << x for x, y in enumerate(f))
        code = extend(pivots.copy(), col)
        if code is not None:
            choices[v] = [term for j, term in enumerate(monomials) if code >> j & 1]
    assert (len(choices)+1).bit_count() == 1
    return choices


def tree(f, degree, width, goal):
    def grow(seq, singles, batched):
        if singles >= (n+1)//2 or batched >= goal:
            yield seq
            return
        masks = [v for v, _, _ in seq]
        choices = eligible(f, masks, degree)
        assert choices
        if len(choices) >= (1 << width)-1:
            block = []
            for v, terms in choices.items():
                if v not in span(masks):
                    block.append((v, terms, True))
                    masks.append(v)
                    if len(block) == width:
                        break
            assert len(block) == width
            yield from grow(seq+block, singles, batched+width)
        else:
            for v, terms in choices.items():
                yield from grow(seq+[(v, terms, False)], singles+1, batched)
    return list(grow([], 0, 0))


def evaluate(x, terms):
    return sum(x & term == term for term in terms) % 2


def check_batch(seq, f, reverse_masks):
    z = [v for v, _, wide in seq if wide]
    v = [v for v, _, wide in seq if not wide]
    rows = z+v
    c = []
    for i in range(n):
        if 1 << i not in span(rows):
            rows.append(1 << i)
            c.append(1 << i)
    assert len(rows) == n
    # Greedy conditional expectations for each output row of T.
    pairs = [(f[x] ^ f[y]) for x in range(size) for y in range(x)
             if not (read(x ^ y, reverse_masks) or read(f[x] ^ f[y], v))]
    base = len(pairs)
    bad = [diff for diff in pairs if read(diff, z)]
    fixed = [diff for diff in pairs if not read(diff, z)]
    mixed = []
    for a in c:
        _, row = min((sum(not dot(diff, a ^ b) for diff in bad), a ^ b)
                     for b in sorted(span(z)))
        mixed.append(row)
        bad = [diff for diff in bad if not dot(diff, row)]
    assert len(bad)*(1 << len(c)) <= base
    assert all(read(diff, mixed) for diff in fixed)
    ordered = v+mixed+z
    inverse = {read(y, ordered): y for y in range(size)}
    assert len(inverse) == size
    for x, y0 in enumerate(f):
        for proposed in range(1 << (n-len(z))):
            a = x
            singles, known = 0, 0
            for j, (_, terms, wide) in enumerate(seq):
                if wide:
                    bit = evaluate(a, terms)
                    known |= bit << (j-singles)
                else:
                    bit = (proposed >> singles) & 1
                    singles += 1
                a |= bit << (n+j)
            y = inverse[proposed | (known << (n-len(z)))]
            assert (y == y0) == (read(y0, v+mixed) == proposed)
            stats["formal_rows"] += 1
    stats["batch_joins"] += 1
    stats["with_singles"] += bool(v)
    stats["complement_pairs"] += base


def greedy(f, degree):
    masks = []
    for _ in range(n):
        masks.append(next(iter(eligible(f, masks, degree))))
    return masks


def sweep(x, degree, variant, a, b):
    value = read(x, a) ^ 13
    for i in range(n):
        pos = [j for j in range(n) if i != j]
        flip = ((value >> pos[(i+variant) % (n-1)]) & 1)
        for t, subset in enumerate(combinations(pos, degree)):
            if (t*t+variant*(i+3)+t*(i+2)+1) % 7 < 3:
                term = sum(1 << j for j in subset)
                flip ^= int(value & term == term)
        value ^= flip << i
    return read(value ^ 19, b)


stats = Counter()
n = 6
size = 1 << n
a = [3, 5, 7, 11, 19, 47]
b = [1, 3, 6, 12, 24, 55]
assert len(span(a)) == len(span(b)) == size
inverse_b = [next(v for v in range(size)
                  if all(dot(read(t, b), v) == dot(t, 1 << i) for t in range(size)))
             for i in range(n)]

for degree, width, threshold in ((2, 4, 4), (2, 2, 4), (3, 2, 4), (3, 3, 3)):
    for variant in range(7):
        f = [sweep(x, degree, variant, a, b) for x in range(size)]
        assert len(set(f)) == size
        rev = [f.index(y) for y in range(size)]
        t1 = tree(f, degree, width, threshold)
        t2 = tree(rev, degree, width, threshold)
        stats["leaves"] += len(t1)+len(t2)
        stats["tree_pairs"] += 1
        wide = [s for s in t1 if sum(flag for _, _, flag in s) >= threshold]
        wide2 = [s for s in t2 if sum(flag for _, _, flag in s) >= threshold]
        if wide or wide2:
            seq, target, opposite = (wide[0], f, rev) if wide else (wide2[0], rev, f)
            check_batch(seq, target, greedy(opposite, degree)[:5])
            stats["multiple_batches"] += threshold > width
            continue
        # Hidden data only used for verification *after* growing the trees.
        for leaves, real in ((t1, inverse_b[:3]), (t2, a[3:])):
            assert any(set(real) <= span([v for v, _, _ in s]) for s in leaves)

        def separate(s, t):
            y_labels = [v for v, _, _ in s]
            x_labels = [v for v, _, _ in t]
            return len({(read(x, x_labels), read(y, y_labels))
                        for x, y in enumerate(f)}) == size

        assert any(separate(s, t) for s in t1 for t in t2)
        stats["two_list_joins"] += 1
assert all(stats[key] for key in ("two_list_joins", "with_singles", "multiple_batches"))

# Check the Horner tree, the exact number of leaf uses and the price majorant.
for degree in range(2, 7):
    m = 11
    terms = {subset: (sum(subset)+len(subset)+1) % 2
             for d in range(degree+1) for subset in combinations(range(m), d)}
    uses = Counter()

    def horner(x, subset=()):
        value = terms[subset]
        if len(subset) < degree:
            for i in range(subset[0] if subset else m):
                if x == 0:
                    uses[i] += 1
                value ^= ((x >> i) & 1) & horner(x, (i,)+subset)
        return value

    for x in range(0, 1 << m, 23):
        assert horner(x) == reduce(xor, (v for indices, v in terms.items()
                                         if all(x >> j & 1 for j in indices)), 0)
        stats["horner_evaluations"] += 1
    for i in range(m):
        assert uses[i] == sum(comb(m-i-1, a) for a in range(degree))
    c = degree*1024**(2*degree+2)
    k = 4
    while True:
        base = 2*c*k**degree*2**degree*factorial(degree-1)
        if base**4 <= 1 << k:
            break
        k *= 2
    costs = [1]
    for j in range(1, 32):
        costs.append(1+c*k**degree*sum(h**(degree-1)*costs[j-h] for h in range(1, j+1)))
        assert costs[-1] <= 2*base**j
        stats["price_steps"] += 1

print(json.dumps(stats, indent=2, sort_keys=True))
