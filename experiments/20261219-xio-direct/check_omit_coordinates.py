"""Q123: compute masks by products of columns and omit them at every position."""

from collections import Counter
import json


def dot(x, y):
    return (x & y).bit_count() & 1


def extend(basis, x):
    while x:
        j = x.bit_length()-1
        if j not in basis:
            basis[j] = x
            return True
        x ^= basis[j]
    return False


def independent(values):
    pivots = {}
    return all(extend(pivots, x) for x in values)


def read(x, masks):
    return sum(dot(x, v) << j for j, v in enumerate(masks))


def mul(x, y, mod):
    out = 0
    while y:
        if y & 1:
            out ^= x
        x <<= 1
        if x & (1 << (mod.bit_length()-1)):
            x ^= mod
        y >>= 1
    return out


def chart(mult, n, mod):
    cols = [mul(mult, 1 << i, mod) for i in range(n)]
    return [read(1 << i, cols) for i in range(n)]


def recover(table, n, layers, count):
    size = 1 << n
    cols = [sum(dot(x, 1 << j) << x for x in range(size)) for j in range(n)]
    outputs = [sum(dot(y, v) << x for x, y in enumerate(table)) for v in range(size)]
    cols += [(1 << size)-1]
    for _ in range(layers):
        products = {}
        for u in cols:
            for v in cols:
                extend(products, u & v)
        known = {}
        masks = []
        for mask, col in enumerate(outputs):
            if not extend(products.copy(), col) and extend(known, mask):
                masks.append(mask)
        cols = cols[:n+1] + [outputs[v] for v in masks]
    assert len(masks) >= count
    return masks[:count]


def completion(n, fixed, masks):
    basis = {}
    assert all(extend(basis, v) for v in fixed+masks)
    extra = [1 << i for i in range(n) if extend(basis, 1 << i)]
    assert len(extra)+len(fixed)+len(masks) == n
    return {read(x, fixed+extra+masks): x for x in range(1 << n)}


def sweep(x, n, mod):
    x = mul(x, 3, mod) ^ 13
    for i in range(n):
        a = (x >> ((i-1) % n)) & 1
        b = (x >> ((i+1) % n)) & 1
        x ^= (a & b) << i
        if 2 <= i < n-2:
            x ^= (dot(x, 3) & dot(x, 3 << (n-2))) << i
    return mul(x, 6, mod) ^ 18


def enter(x, y, ax, by):
    return read(x, ax) | (read(y, by) << len(ax))


def quantize(x, u, v, n):
    # A full set of free and prescribed values on the larger side;
    # only a partial set on the smaller side.
    return (x & ((1 << u)-1)) | ((v & ((1 << (n-u))-1)) << u)


stats = Counter()
for n, mod in ((6, 67), (7, 131), (8, 283)):
    size, m, c = 1 << n, n-1, 2
    table = [sweep(x, n, mod) for x in range(size)]
    assert len(set(table)) == size
    inverse = [table.index(x) for x in range(size)]
    forward, reverse = [recover(values, n, 2, c) for values in (table, inverse)]
    half = m//2
    choices = [chart(j, n, mod) for j in range(1, size)]
    assert all(independent(p) for p in choices)
    a = next(p for p in choices if independent(p[m-half:m]+reverse))
    b = next(p for p in choices if independent(p[:half]+forward))
    cases = [(a[:m], []), ([], b[:m])]+[
             (a[j+1:m], b[:j]) for j in range(m)]
    for ax, by in cases:
        backwards = len(ax) < len(by)
        if backwards:
            first, second, masks, mapping = by, ax, reverse, inverse
        else:
            first, second, masks, mapping = ax, by, forward, table
        one, two = completion(n, first, []), completion(n, second, masks)
        z = len(first)+len(second)
        expected = Counter()
        for x, y in enumerate(table):
            expected[enter(x, y, ax, by), x, y] += 1
        actual = Counter()
        rejected = 0
        for h in range(1 << z):
            ah = h & ((1 << len(ax))-1)
            bh = h >> len(ax)
            s, t = (bh, ah) if backwards else (ah, bh)
            for i in range(1 << (n-len(first))):
                p = one[quantize(s, len(first), i, n)]
                known = read(mapping[p], masks)
                for j in range(1 << (n-len(second)-c)):
                    q = two[quantize(t, len(second), j, n-c) | (known << (n-c))]
                    x, y = (q, p) if backwards else (p, q)
                    if y == table[x]:
                        actual[h, x, y] += 1
                    else:
                        rejected += 1
        assert actual == expected
        assert rejected+size == 1 << (2*n-c)
        stats["rejected"] += rejected
        stats["exact_records"] += size
        stats["reverse" if backwards else "forward"] += 1
        stats["empty_addresses"] += (1 << z)-len({h for h, x, y in actual})
        stats["address_checks"] += 1 << z

print(json.dumps(stats, indent=2, sort_keys=True))
