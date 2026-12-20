"""Q107: deterministic small-table checks of recovery, including both directions."""

from collections import Counter
from itertools import permutations, product
import json


def inverse(p):
    a = [0]*len(p)
    for i, j in enumerate(p):
        a[j] = i
    return tuple(a)


def compose(a, b):
    return tuple(a[i] for i in b)


def dependency(p, n):
    def changes(t, j):
        return any((p[x] ^ p[x ^ (1 << t)]) & (1 << j) for x in range(len(p)))
    return tuple(sum(1 << t for t in range(n) if changes(t, j)) for j in range(n))


def union(rows, mask):
    v = 0
    for j, r in enumerate(rows):
        if mask & (1 << j):
            v |= r
    return v


def mul(a, b):
    return tuple(union(b, row) for row in a)


def meet(*rels):
    return tuple(tuple(r[x] for r in rels) for x in range(len(rels[0])))


def same_on(rels, mask):
    return meet(*[r for j, r in enumerate(rels) if mask & (1 << j)])


def join(*rels):
    parent = list(range(len(rels[0])))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for r in rels:
        seen = {}
        for x, label in enumerate(r):
            parent[root(x)] = root(seen.setdefault(label, x))
    return tuple(root(x) for x in range(len(parent)))


def refines(a, b):
    known = {}
    return all(known.setdefault(x, y) == y for x, y in zip(a, b))


def masks(p, n):
    return tuple(tuple(x & (1 << j) for x in p) for j in range(n))


def recover(n, p, fwd, back):
    ident = tuple(range(1 << n))
    diag = tuple(1 << j for j in range(n))
    k = len(fwd)
    m = [diag] + [((1 << n)-1,)*n]*(k-1) + [diag]
    e = [masks(ident, n)] + [(ident,)*n]*(k-1) + [masks(p, n)]
    stages = []
    while True:
        stages.append((m, e))
        mm, ee = m[:], e[:]
        for i in range(1, k):
            l = mul(mul(fwd[i-1], m[i-1]), back[i-1])
            r = mul(mul(back[i], m[i+1]), fwd[i])
            mm[i] = tuple(x & y & z for x, y, z in zip(m[i], l, r))
            ee[i] = tuple(join(e[i][j], same_on(e[i-1], fwd[i-1][j]),
                               same_on(e[i+1], back[i][j])) for j in range(n))
        if m == mm:
            break
        m, e = mm, ee
    closures, names = [diag], [ident]
    for i in range(1, k):
        r = tuple(a | b for a, b in zip(diag, m[i]))
        while mul(r, r) != r:
            r = mul(r, r)
        a = [0]*len(p)
        for mask in sorted(set(r), key=lambda x: (x.bit_count(), x)):
            block = [t for t, row in enumerate(r) if row == mask]
            prior = mask ^ sum(1 << t for t in block)
            table = {}
            for x, label in enumerate(same_on(e[i], mask)):
                d = table.setdefault(a[x] & prior, {})
                value = d.setdefault(label, len(d))
                a[x] |= sum(((value >> t) & 1) << j for t, j in enumerate(block))
            assert all(len(d) == (1 << len(block)) for d in table.values())
        assert sorted(a) == list(ident)
        closures.append(r)
        names.append(tuple(a))
    return stages, closures+[diag], names+[p]


def check(layers, n, stats, bounds=None):
    prefixes = [tuple(range(1 << n))]
    for f in layers:
        prefixes.append(compose(f, prefixes[-1]))
    fwd = [dependency(f, n) for f in layers] if bounds is None else bounds
    back = [dependency(inverse(f), n) for f in layers] if bounds is None else bounds
    stages, closures, names = recover(n, prefixes[-1], fwd, back)
    for m, e in stages:
        for i, u in enumerate(prefixes):
            for j in range(n):
                assert refines([x & m[i][j] for x in u], e[i][j])
                assert refines(e[i][j], [x & (1 << j) for x in u])
                stats["sandwiches"] += 1
    state = prefixes[0]
    for i in range(len(names)):
        mask = compose(names[i], inverse(prefixes[i]))
        assert all(not a & ~b for a, b in zip(dependency(mask, n), closures[i]))
        if i:
            transition = compose(names[i], inverse(names[i-1]))
            cover = mul(mul(closures[i], fwd[i-1]), closures[i-1])
            assert all(not a & ~b for a, b in zip(dependency(transition, n), cover))
            state = compose(transition, state)
            stats["transitions"] += 1
    assert state == prefixes[-1]
    stats["schedules"] += 1
    stats["rounds"] += len(stages)
    return names


def bundle(n, i, j, code):
    return tuple((x & ~(1 << i) & ~(1 << j)) |
                 ((code[((x >> i) & 1) + 2*((x >> j) & 1)] & 1) << i) |
                 ((code[((x >> i) & 1) + 2*((x >> j) & 1)] >> 1) << j)
                 for x in range(1 << n))


if __name__ == "__main__":
    stats = Counter()
    seen = {}
    for pair in product(permutations(range(4)), repeat=2):
        names = check(pair, 2, stats, [(3, 3)]*2)
        stats["repeated_tables"] += int(names[-1] in seen)
        assert names == seen.setdefault(names[-1], names)
    gates = [tuple(x ^ ((1 << j) if (x & mask) == mask else 0) for x in range(8))
             for j in range(3) for mask in range(8) if not mask & (1 << j)]
    for layers in product(gates, repeat=3):
        check(layers, 3, stats)
    for t in range(8):
        layers, bounds = [], []
        for j, shift in enumerate((0, -1, -3)):
            f = tuple(range(256))
            b = [0]*8
            for i in range(4):
                k = 4+(i+shift) % 4
                b[i] = b[k] = (1 << i) | (1 << k)
                code = list(permutations(range(4)))[(t+5*i+3*j) % 24]
                f = compose(bundle(8, i, k, code), f)
            layers.append(f)
            bounds.append(b)
        check(layers, 8, stats, bounds)
    print(json.dumps(dict(stats), indent=2, sort_keys=True))
