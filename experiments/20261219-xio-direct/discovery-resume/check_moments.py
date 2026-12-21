"""Exact finite checks of path compression, pricing and the Q142 tie."""

import json
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product


def append(p, q):
    return tuple(q[y] for y in p)


def vec(q):
    return tuple(F(y == b) for y in q for b in range(len(q)))


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def outer(u):
    return tuple(a*b for a in u for b in u)


def average(w, cols):
    return tuple(dot(w, row) for row in zip(*cols))


def dependency(cols):
    basis = {}
    for i, col in enumerate(cols):
        coeff = [F(i == k) for k in range(len(cols))]
        col = list(col)
        while any(col):
            pivot = next(j for j, v in enumerate(col) if v)
            a = col[pivot]
            if pivot not in basis:
                basis[pivot] = ([x/a for x in col], [x/a for x in coeff])
                break
            u, v = basis[pivot]
            col = [x-a*y for x, y in zip(col, u)]
            coeff = [x-a*y for x, y in zip(coeff, v)]
        else:
            return coeff
    return None


def compress(paths):
    paths = dict(paths)
    while True:
        c = dependency([outer(vec(q)) for q in paths])
        if c is None:
            return paths
        scale = min(w/z for w, z in zip(paths.values(), c) if z > 0)
        paths = {q: w-scale*z for (q, w), z in zip(paths.items(), c) if w != scale*z}
        assert all(w > 0 for w in paths.values()) and sum(paths.values()) == 1


def solve(moment, target):
    m = len(target)
    rows = [list(moment[i*m:(i+1)*m]) + [target[i]] for i in range(m)]
    pivots = []
    for i in range(m):
        j = next((j for j in range(len(pivots), m) if rows[j][i]), None)
        if j is None:
            continue
        u = [x/rows[j][i] for x in rows[j]]
        k = len(pivots)
        rows[j] = rows[k]
        rows[k] = u
        for r in range(m):
            if r != k:
                rows[r] = [x-rows[r][i]*y for x, y in zip(rows[r], u)]
        pivots.append(i)
    z = [F(0)]*m
    for i, row in zip(pivots, rows):
        z[i] = row[-1]
    assert all(not any(row) for row in rows[len(pivots):])
    return z


def dictionary(out):
    perms = list(permutations(range(4)))
    # NOT and CNOT on two wires generate all 24 permutations.
    gates = [(1, 0, 3, 2), (2, 3, 0, 1), (0, 1, 3, 2), (0, 3, 2, 1)]
    seen = {perms[0]}
    for _ in range(24):
        seen |= {append(p, g) for p in seen for g in gates}
    assert seen == set(perms)
    w = {q: F(1, 24) for q in perms}
    moment = average(w.values(), [outer(vec(q)) for q in w])
    for step in (None, gates[2], gates[1]):
        if step is not None:
            lifted = Counter()
            for q, weight in w.items():
                lifted[q] += weight/3
                lifted[append(q, step)] += 2*weight/3
            w = lifted
        w = compress(w)
        vs = [vec(q) for q in w]
        assert average(w.values(), [outer(v) for v in vs]) == moment
        assert len(w) < len(perms)
        for p in perms:
            v = vec(p)
            z = solve(moment, v)
            assert dot(z, v) == 10
            a = [weight * dot(z, q) for weight, q in zip(w.values(), vs)]
            assert average(a, vs) == v and sum(map(abs, a))**2 <= 10
            if p not in w:
                assert min(a) < 0
                out["omitted_fits"] += 1
            out["all_fits"] += 1


def walsh(out):
    e = tuple(range(4))
    a, b = (0, 1, 3, 2), (0, 3, 2, 1)
    for gates in ([a]*6, [a, b]*3, [b, a, a, b, b, a]):
        length = len(gates)
        labels = list(product(range(2), repeat=length))
        def path(bits):
            p = e
            for bit, g in zip(bits, gates):
                if bit:
                    p = append(p, g)
            return vec(p)
        columns = list(map(path, labels))
        norm = {}
        for s in labels:
            signed = [F((-1)**dot(w, s), len(labels)) for w in labels]
            v = average(signed, columns)
            norm[s] = dot(v, v)
        assert sum(norm.values()) == len(e)
        out["active_coefficients"].append(sum(bool(v) for v in norm.values()))
        for d in range(length+1):
            for prefix in product(range(2), repeat=d):
                mass = {(i, i): F(1) for i in e}
                for j, g in enumerate(gates):
                    nxt = Counter()
                    for (x, y), w in mass.items():
                        if j < d:
                            sign = (-1)**prefix[j]
                            nxt[x, y] += w/4
                            nxt[g[x], y] += w*sign/4
                            nxt[x, g[y]] += w*sign/4
                            nxt[g[x], g[y]] += w/4
                        else:
                            nxt[x, y] += w/2
                            nxt[g[x], g[y]] += w/2
                    mass = nxt
                assert sum(mass[i, i] for i in e) == sum(
                    v for s, v in norm.items() if s[:d] == prefix)
                out["fourier_prefixes"] += 1


def threshold(out):
    w = 8
    k = 4096 * 9
    for true, plus, minus, countp, countm in (
            (True, 20, 12, 10, 6), (False, 17, 15, 9, 7)):
        p, u = F(plus+minus, 64), F(plus-minus, 64)
        f = F(countp+countm, 32)
        assert p/2 <= f <= 3*p/2
        for j in range(4):
            r = F(2**j, w)
            q, t = k/r, k*r*w*w
            assert q % 32 == t % 32 == 0 and q >= 32
            signed = (countp-countm)*t/32
            assert abs(signed/t-u) <= F(1, 4*w)
            if r <= f < 2*r:
                assert (2*w*signed > t) == true
                assert 2*w*signed >= t
            out["threshold_cases"] += 1


if __name__ == "__main__":
    data = Counter()
    data["active_coefficients"] = []
    dictionary(data)
    walsh(data)
    threshold(data)
    print(json.dumps(data, sort_keys=True, indent=2))
