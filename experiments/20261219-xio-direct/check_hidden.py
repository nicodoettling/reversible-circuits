"""Exact finite checks of Q6's graph lemma and reversible field example."""

from itertools import combinations, product
import json


def basis(rows):
    by_pivot = {}
    for row in rows:
        while row:
            p = row.bit_length() - 1
            if p not in by_pivot:
                by_pivot[p] = row
                break
            row ^= by_pivot[p]
    return by_pivot


def dots(z, w):
    return (z & w).bit_count() & 1


def linear(rows, x):
    return sum(dots(row, x) << j for j, row in enumerate(rows))


def nullspace(rows, width):
    pivots = basis(rows)
    out = []
    for j in range(width):
        if j in pivots:
            continue
        x = 1 << j
        for p in sorted(pivots):
            x ^= dots(pivots[p], x) << p
        out.append(x)
    return out


def combine(vecs, mask):
    result = 0
    for j, v in enumerate(vecs):
        if (mask >> j) & 1:
            result ^= v
    return result


def recover(r, chart, hidden):
    # Work in arbitrary mixed ambient coordinates after removing translations.
    width = 2 * r
    pairs = list(combinations(range(width), 2))
    forms = [1 << i for i in range(width)]
    for j in range(width * 3):
        forms[(3 * j + 1) % width] ^= forms[(3 * j) % width]
    assert len(basis(forms)) == width
    data = [linear(forms, t | (chart[t] << r)) for t in range(1 << r)]
    assert len(basis(x ^ data[0] for x in data)) == width
    mat = [1 ^ (x << 1) ^ sum(
        (((x >> i) & (x >> j)) & 1) << (1 + width + k)
        for k, (i, j) in enumerate(pairs)
    ) for x in data]
    q = nullspace(mat, 1 + width + len(pairs))
    polars = []
    for row in q:
        bil = [0] * width
        for k, (i, j) in enumerate(pairs):
            if (row >> (1 + width + k)) & 1:
                bil[i] ^= 1 << j
                bil[j] ^= 1 << i
        polars.append(bil)

    def evaluate(v):
        return [linear(bil, v) for bil in polars]

    target = {linear(forms, a << r) for a in range(1 << r)}
    # Trace the existence proof's tuple in the known subspace. The
    # compiler instead tries every tuple of the allowed length.
    trace = []
    current = list(q)
    threshold = hidden
    while True:
        maximum, v = max((len(basis(evaluate(v))), v) for v in target)
        if maximum < threshold:
            break
        trace.append(maximum)
        images = evaluate(v)
        rows = [sum(((x >> i) & 1) << k for k, x in enumerate(images))
                for i in range(width)]
        change = nullspace(rows, len(polars))
        current = [combine(current, col) for col in change]
        polars = [[combine([bil[i] for bil in polars], col) for i in range(width)]
                  for col in change]
    candidates = {v for v in range(1 << width) if len(basis(evaluate(v))) < threshold}
    assert candidates == target
    proj = nullspace(candidates, width)
    param = {linear(proj, x): x for x in data}
    assert len(param) == 1 << r
    coeff = [param[i] for i in range(1 << r)]
    for j in range(r):
        for i in range(1 << r):
            if (i >> j) & 1:
                coeff[i] ^= coeff[i ^ (1 << j)]
    assert max(i.bit_count() for i, v in enumerate(coeff) if v) == 2
    return dict(width=width, equations=len(q), drops=trace,
                final=len(current), candidates=len(candidates))


def field(r, mod):
    size = 1 << r
    def mul(x, y):
        v = 0
        while y:
            if y & 1:
                v ^= x
            x <<= 1
            if x >= size:
                x ^= mod
            y >>= 1
        return v

    def power(x, k):
        a = 1
        while k:
            if k & 1:
                a = mul(a, x)
            x, k = mul(x, x), k >> 1
        return a

    assert all(power(x, size - 1) == 1 for x in range(1, size))
    f = [power(x, 3) for x in range(size)]
    inv = [power(x, (2 * size - 1) // 3) for x in range(size)]
    assert [inv[x] for x in f] == list(range(size))
    return size, mul, power, f, inv


def verify_word():
    r = 5
    size, mul, power, f, inv = field(r, 0b100101)
    residues = range(size)
    for s, u, v in product(range(1, size), residues, residues):
        def diag(x, y, scale):
            x, y = y, x
            x ^= mul(scale, y)
            y ^= mul(power(scale, size - 2), x)
            return x ^ mul(scale, y), y
        x, y = diag(u, v, power(s, size - 2))
        x = power(x, size // 2)
        x, y = diag(x, y, s)
        assert (power(x, 2), y) == (mul(u, s), v)

    def pair(a, b, inverse=False):
        def scale(x, y, k):
            return mul(x, power(y, k % (size - 1))) if y else x
        for w in [-1, pow(3, -1, size - 1) if inverse else 3]:
            a = scale(a, b, w)
            b = scale(b, a, -pow(w, -1, size - 1))
            a = scale(a, b, w)
        return a, b

    def axes(a, b):
        z = a ^ b
        if z:
            p = z & -z
            if b & p:
                b ^= z ^ p
            if not (b & ~p):
                b ^= p
            if b & p:
                b ^= z ^ p
        return z ^ b, b

    def v(a, b, inverse=False):
        a, b = pair(a, b ^ 1, inverse)
        return a, b ^ 1

    for a, b in product(residues, repeat=2):
        x, y = pair(a, b)
        x, y = axes(x, y)
        x, y = v(x, y, True)
        x, y = axes(x, y)
        x, y = v(x, y)
        assert (x, y) == (f[a], inv[b])
    return dict(scalings=size * size * (size - 1), pairs=size * size)


if __name__ == "__main__":
    chart = {}
    for r, mod in [(5, 0b100101), (7, 0b10000011)]:
        size, _, _, f, _ = field(r, mod)
        chart[str(r)] = recover(r, f, r - 1)
    f = field(3, 0b1011)[3]
    chart["3+3"] = recover(6, [f[t & 7] | (f[t >> 3] << 3) for t in range(64)], 2)
    print(json.dumps(dict(graphs=chart, word=verify_word()), indent=2))
