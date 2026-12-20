"""Endpoint-only block charts for the fixed affine middle layer, on tiny tables."""
from collections import Counter, defaultdict
from itertools import product
import json


def chart(f, size):
    # f[x] is one output block. Use only its table, never the witness.
    alphabet = range(size)
    tags, reps, shifts = [], [], []
    for i in range(2):
        domains = [set() for _ in alphabet]
        maps = {(u, v): {} for u in alphabet for v in alphabet}
        for x, y in f.items():
            u = x[i]
            domains[u].add(y)
            for v in alphabet:
                z = list(x)
                z[i] = v
                target = f[tuple(z)]
                assert maps[u, v].setdefault(y, target) == target
        groups = sorted(set(map(frozenset, domains)), key=min)
        assert sum(map(len, groups)) == size
        tag = [groups.index(d) for d in domains]
        tags.append(tag)
        reps.append([tag.index(t) for t in range(len(groups))])
        shifts.append(maps)

    def decode(y):
        labels = []
        for i in range(2):
            t, = (t for t, u in enumerate(reps[i]) if y in shifts[i][u, u])
            labels.append(t)
        return tuple(labels)

    ref = sorted(y for y in alphabet if decode(y) == (0, 0))
    coord = {ref[0]: 0}
    basis = []
    for i in range(2):
        for v in alphabet:
            if tags[i][v]:
                continue
            shift = shifts[i][reps[i][0], v]
            if shift[ref[0]] in coord:
                continue
            basis.append(shift)
            mask = len(coord)
            new = {shift[y]: z ^ mask for y, z in coord.items()}
            assert not new.keys() & coord.keys()
            coord.update(new)
    assert sorted(coord) == ref
    for shift in basis:
        assert all(coord[shift[y]] == coord[y] ^ coord[shift[ref[0]]] for y in ref)
    labels = {}
    for y in alphabet:
        tag = decode(y)
        y0 = y
        for i in (1, 0):
            y0 = shifts[i][reps[i][tag[i]], reps[i][0]][y0]
        labels[y] = tag, coord[y0]
    assert len(set(labels.values())) == size
    return tags, labels, len(basis)


def check(table, size):
    alphabet = range(size)
    cols = [chart({x: y[j] for x, y in table.items()}, size) for j in range(2)]
    width = sum(t[2] for t in cols)
    tags = [[tuple(t[i][u] for t, _, _ in cols) for u in alphabet] for i in range(2)]
    keys = [{v: k for k, v in chart.items()} for _, chart, _ in cols]
    z = {x: (cols[0][1][a][1] << cols[1][2]) | cols[1][1][b][1]
         for x, (a, b) in table.items()}
    offsets = [[z[u, 0] ^ z[0, 0] for u in alphabet],
               [z[0, u] ^ z[0, 0] for u in alphabet]]
    direct = {0}
    for i in range(2):
        parts = defaultdict(set)
        for tag, value in zip(tags[i], offsets[i]):
            parts[tag].add(value)
        assert sum(map(len, parts.values())) == size
        spaces = [{a ^ min(S) for a in S} for S in parts.values()]
        D = spaces[0]
        assert all(S == D for S in spaces) and all(a ^ b in D for a in D for b in D)
        assert len(D & direct) == 1
        direct = {a ^ b for a in D for b in direct}
    assert len(direct) == 1 << width
    for x, actual in table.items():
        w = z[0, 0] ^ offsets[0][x[0]] ^ offsets[1][x[1]]
        pieces = w >> cols[1][2], w & ((1 << cols[1][2]) - 1)
        got = tuple(keys[j][tuple(tags[i][x[i]][j] for i in range(2)), pieces[j]]
                    for j in range(2))
        assert got == actual
    return width


def bases(n, vectors=(), span=frozenset({0})):
    if len(vectors) == n:
        yield vectors
    else:
        for v in range(1, 1 << n):
            if v not in span:
                yield from bases(n, vectors + (v,), span | {x ^ v for x in span})


def cases(k):
    if k <= 2:
        yield from bases(2 * k)
    else:
        # Fixed nonlinear local relabelings below and reversible linear shears.
        for off, step, length in product(range(6), range(1, 6), range(20)):
            cols = [1 << i for i in range(6)]
            for j in range(length):
                u = (off + j) % 6
                cols[u] ^= cols[(u + step) % 6]
            yield tuple(cols)


def main():
    report = {}
    for k in (1, 2, 3):
        size = 1 << k
        symbols = range(size)
        def local(v, i):
            if k == 3 and v < 2:
                v ^= 1
            return ((2 * i + 1) * v + i) % size

        if k == 3:
            for index in (1, 2, 3, 5):
                assert any(local(x, index) ^ local(y, index) ^ local(0, index)
                           != local(x ^ y, index) for x, y in product(symbols, repeat=2))
        counts = Counter()
        for cols in cases(k):
            table = {}
            for x, y in product(symbols, repeat=2):
                v = local(x, 1) * size + local(y, 3)
                w = 3
                for bit, col in enumerate(cols):
                    if v >> bit & 1:
                        w ^= col
                table[x, y] = (local(w >> k, 2), local(w & (size - 1), 5))
            assert len(set(table.values())) == size * size
            counts[check(table, size)] += 1
        report[k] = dict(tables=sum(counts.values()), residual_width=dict(counts))
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
