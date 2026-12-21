"""Q209 exact normal-form, checksum contraction and weighted decoding checks."""
from collections import Counter
from itertools import combinations, product
from json import dumps
from math import comb

from check_row_curves import FIELD, MUL, at, kernel, power


def library(n):
    yield None
    for target in range(n):
        for size in range(3):
            for controls in combinations([i for i in range(n) if i != target], size):
                yield target, controls


def apply(gate, x):
    if gate is None:
        return x
    t, controls = gate
    return x ^ (int(all((x >> a) & 1 for a in controls)) << t)


def fixed(n, source):
    gates, masks = [], [0]

    def tof(a, b, t):
        gates.append((t, tuple(sorted((a, b)))))
        masks.append(0)

    def toggle(d, enabled):
        masks[-1] ^= int(enabled) << d

    def cnot(a, t, d, enabled):
        for _ in range(2):
            tof(a, d, t)
            toggle(d, enabled)

    for wanted in source:
        for gate in library(n):
            if gate is None:
                continue
            t, controls = gate
            enabled = gate == wanted
            if not controls:
                toggle(t, enabled)
                continue
            d = next(i for i in range(n) if i != t and i not in controls)
            if len(controls) == 1:
                cnot(controls[0], t, d, enabled)
            else:
                a, b = controls
                for _ in range(2):
                    cnot(a, d, b, enabled)
                    tof(d, b, t)
    return gates, masks


def step(x, gate, uv):
    t, (a, b) = gate
    u, v = uv
    return apply(gate, x) ^ (((u & (x >> b)) ^ (v & (x >> a))) << t)


def recenter(gates, bits, d):
    changed = []
    for g, uv in zip(gates, bits):
        _, (a, b) = g
        changed.append((uv[0] ^ ((d >> a) & 1), uv[1] ^ ((d >> b) & 1)))
        d = step(d, g, uv)
    return changed, d


def normal_form():
    n = 4
    reference, _ = fixed(n, [None])
    tests = [[g] for g in library(n)]
    tests.append([(1, (0, 3)), (0, (1,)), None, (2, (0, 1)), (3, ())])
    checks = 0
    for source in tests:
        gates, masks = fixed(n, source)
        assert gates == reference * len(source)
        traces, values = {}, {}
        for x in range(1 << n):
            expected = x
            for g in source:
                expected = apply(g, expected)
            z = x ^ masks[0]
            uv, lift = [], [x ^ z]
            for g, shift in zip(gates, masks[1:]):
                _, (a, b) = g
                uv.append(((z >> a) & 1, (z >> b) & 1))
                old = apply(g, z)
                z = old ^ shift
                lift.append(old ^ z)
            assert lift == masks and z == expected
            traces[x], values[x] = uv, z
        for x, x2 in product(values, repeat=2):
            moved, out = recenter(gates, traces[x], x ^ x2)
            assert moved == traces[x2]
            assert values[x] ^ out == values[x2]
            checks += 1
    return dict(cases=len(tests), reference_pairs=checks, layers_per_slot=len(reference))


def act(gates, b, d):
    for i, g in enumerate(gates):
        d = step(d, g, b[2*i:2*i+2])
    return d


def histogram(gates, target, t):
    # Accumulate H, one simultaneous trajectory at a time, never reading b.
    bins = Counter()
    for x, y in enumerate(target):
        states = Counter({(x, 0): 1})
        for i, g in enumerate(gates):
            nxt = Counter()
            for (p, z), count in states.items():
                for uv in product((0, 1), repeat=2):
                    delta = uv[0] * power(t, 2*i) ^ uv[1] * power(t, 2*i+1)
                    nxt[step(p, g, uv), z ^ delta] += count
            states = nxt
        for (p, z), count in states.items():
            if p == y:
                bins[z] += count
    return bins


def hasse(i, j, a, b, x, z):
    if i < a or j < b or not (comb(i, a)*comb(j, b) % 2):
        return 0
    return MUL[power(x, i-a)][power(z, j-b)]


def interpolate(marks, length):
    cols = []
    constraints = sum(m*(m+1)//2 for _, _, m in marks)
    degree = 0
    while len(cols) <= constraints:
        cols.extend((degree-length*j, j) for j in range(degree//length + 1))
        degree += 1
    rows = [[hasse(i, j, a, b, x, z) for i, j in cols]
            for x, z, m in marks for a in range(m) for b in range(m-a)]
    ans = kernel(rows)
    assert ans is not None
    poly = {(i, j): c for (i, j), c in zip(cols, ans) if c}
    for row in rows:
        value = 0
        for c, a in zip(ans, row):
            value ^= MUL[c][a]
        assert value == 0
    return poly, degree - 1, constraints


def candidates(poly, length):
    if not length:
        return [()]
    lowest = min(i for i, j in poly)
    reduction = {j: c for (i, j), c in poly.items() if i == lowest}
    result = []
    for bit in (0, 1):
        a = 0
        for j, c in reduction.items():
            if bit or not j:
                a ^= c
        if a:
            continue
        child = Counter()
        for (i, j), c in poly.items():
            for r in range(j+1):
                if (bit or j == r) and comb(j, r) % 2:
                    child[i - lowest + r, r] ^= c
        child = {k: c for k, c in child.items() if c}
        assert child
        result.extend((bit, *v) for v in candidates(child, length-1))
    assert len(result) <= max(reduction)
    return result


def decode():
    gates = [(2, (0, 1)), (3, (1, 2)), (0, (2, 3))]
    length = 2*len(gates)
    truth = (1, 0, 0, 1, 0, 1)
    target = [act(gates, truth, d) for d in range(16)]
    records = {b: sum(act(gates, b, d) == y for d, y in enumerate(target))
               for b in product((0, 1), repeat=length)}
    assert [b for b, score in records.items() if score == 16] == [truth]
    marks = []
    for t in FIELD:
        bins = histogram(gates, target, t)
        expected = Counter()
        for b, value in records.items():
            expected[at(b, t)] += value
        assert bins == expected
        # A finite soft list: two units on a leading bin and one on the next.
        order = sorted(FIELD, key=lambda a: (-bins[a], a))
        marks.extend([(t, order[0], 2), (t, order[1], 1)])
    q, d, count = interpolate(marks, length)
    mass = sum(m for t, z, m in marks if at(truth, t) == z)
    assert d < mass
    valid = []
    for poly in (q, {(2*i, 2*j): MUL[c][c] for (i, j), c in q.items()}):
        found = candidates(poly, length)
        passing = [b for b in found if records[b] == 16]
        assert passing == [truth]
        valid.append(len(found))
    return dict(controls=length, paths=len(records), field=len(FIELD),
                bins=len(FIELD)**2, multiplicity=mass, degree=d,
                constraints=count, candidate_lists=valid)


if __name__ == "__main__":
    print(dumps(dict(normal=normal_form(), recovery=decode()), sort_keys=True, indent=2))
