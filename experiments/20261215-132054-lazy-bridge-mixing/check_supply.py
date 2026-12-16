"""Finite falsification checks of the square and first-gate construction."""
import itertools as it
import json
from collections import Counter, defaultdict, deque
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import platform
import random


@lru_cache(None)
def edges(n):
    return tuple(it.combinations(range(n), 2))


def product(n, w):
    p = list(range(n))
    for a, b in w:
        p[a], p[b] = p[b], p[a]
    return tuple(p)


def conj(t, e):
    a, b = t
    return tuple(sorted(b if v == a else a if v == b else v for v in e))


def left(w, j, i):
    w = list(w)
    for h in range(j, i, -1):
        a, b = w[h-1:h+1]
        w[h-1:h+1] = b, conj(b, a)
    return tuple(w)


def right(w, i, j):
    w = list(w)
    for h in range(i, j):
        a, b = w[h:h+2]
        w[h:h+2] = conj(a, b), a
    return tuple(w)


def extract(w, ids):
    for i, j in enumerate(ids):
        w = left(w, j, i)
    return w


def undo(w, ids):
    for i, j in reversed(list(enumerate(ids))):
        w = right(w, i, j)
    return w


def connected_four(n):
    """Literal pair connectivity on the affected four-slot fibers."""
    pairs = defaultdict(list)
    for ab in it.product(edges(n), repeat=2):
        pairs[product(n, ab)].append(ab)
    groups = defaultdict(set)
    for w in it.product(edges(n), repeat=4):
        groups[product(n, w)].add(w)
    for states in groups.values():
        queue = deque([next(iter(states))])
        seen = set(queue)
        while queue:
            w = queue.popleft()
            for j in range(3):
                for ab in pairs[product(n, w[j:j+2])]:
                    z = w[:j]+ab+w[j+2:]
                    if z not in seen:
                        seen.add(z)
                        queue.append(z)
        assert seen == states
    return len(groups)


def cycle(w):
    return len(set(w)) == 4 and sorted(Counter(it.chain(*w)).values()) == [2]*4


@lru_cache(None)
def residuals(n, g):
    return [ab for ab in it.product(edges(n), repeat=2) if product(n, ab) == g]


def rewrites():
    stats = Counter()
    for n in range(4, 8):
        for w in it.permutations(edges(n), 4):
            if not cycle(w):
                continue
            g = product(n, w)
            support = {i for i in range(n) if g[i] != i}
            pairs = residuals(n, g)
            assert len(support) in (3, 4)
            assert len(pairs) == (3 if len(support) == 3 else 2)
            assert all(set(a+b) == support for a, b in pairs)
            if len(support) == 3:
                assert {next(iter(set(a) & set(b))) for a, b in pairs} == support
            stats[n, len(support)] += 1
    return {f'S{n}_support{s}': c for (n, s), c in stats.items()}


def trace_check():
    """All simple graphs on 5 vertices and all three-gate buffer histograms."""
    n = 5
    es = edges(n)
    trials = 0
    for b in it.combinations_with_replacement(es, 3):
        deg = Counter(it.chain(*b))
        h = [1+F(n*deg[i], len(b)) for i in range(n)]
        assert sum(h) == 3*n
        # Scale the adjacency matrix by clearing denominators of 1/h.
        from math import lcm
        den = lcm(*(x.numerator for x in h))
        inv = [int(den/x) for x in h]
        for bits in range(1 << len(es)):
            d = [e for i, e in enumerate(es) if bits >> i & 1]
            adj = [set() for _ in h]
            for u, v in d:
                adj[u].add(v)
                adj[v].add(u)
            # Ordered length-four walks, grouping by opposite vertices.
            tr = sum(inv[i]*inv[j]*sum(inv[u] for u in adj[i] & adj[j])**2
                     for i in range(n) for j in range(n))
            assert tr*(3*n)**4 >= (2*len(d)*den)**4
            if trials % 17 == 0:
                simple = sum(inv[i]*inv[j]*inv[u]*inv[v]
                             for i, j, u, v in it.permutations(range(n), 4)
                             if u in adj[i] & adj[j] and v in adj[i] & adj[j])
                assert 0 <= tr-simple <= 2*n**3*den**4
            trials += 1
    return trials


def reverse_ranks():
    # Worst incidences can be concentrated on a single label.
    trials = 0
    for n, k in [(3, 5), (4, 4)]:
        for out in it.product(edges(n), repeat=k+1):
            for v in range(n):
                rank = 0
                total = F()
                for j, t in enumerate(out):
                    if v not in t:
                        continue
                    b = right(out, j, k)[:k]
                    assert left(b+(t,), k, j) == out
                    degree = sum(v in a for a in b)
                    assert degree >= rank
                    total += (1 + F(n*degree, k))**-3
                    rank += 1
                assert total <= 1 + F(k, 2*n)
                trials += 1
    return trials


def tiny_columns():
    # Exact A rows, columns and stochastic symmetric completion. The toy
    # choice k=2, N=3, D=two equal gates tests a conditional subkernel.
    n, k = 3, 2
    es = edges(n)
    states = list(it.product(es, repeat=4))
    a = defaultdict(F)
    for w in states:
        r, d = w[:2], w[2:]
        for x in es:
            if x in r:
                a[w, left(w, r.index(x), 0)] += F(1, len(es))
            elif d[0] == d[1]:
                for j in range(k+1):
                    y = (x,)+right((x,)+r, 0, j)
                    assert y[1:].count(x) == 1
                    a[w, y] += F(1, len(es)*(k+1))
            else:
                a[w, w] += F(1, len(es))
    rows, cols = Counter(), Counter()
    p = defaultdict(F)
    for (w, y), prob in a.items():
        assert product(n, w) == product(n, y)
        rows[w] += prob
        cols[y] += prob
        p[w, y] += prob/5
        p[y, w] += prob/5
    assert set(rows.values()) == {1}
    for w in states:
        p[w, w] += 1-(1+cols[w])/5
        assert p[w, w] >= 0 and sum(p[w, y] for y in states) == 1
        assert all(p[w, y] == p[y, w] for y in states)
    return dict(words=len(states), max_column=str(max(cols.values())))


def supply(seed):
    rng = random.Random(seed)
    stats = Counter()
    for t in range(3500):
        n = rng.randrange(4, 10)
        k = rng.randrange(4, 17)
        es = edges(n)
        r, b, c, d = [tuple(rng.choices(es, k=k)) for _ in range(4)]
        x = rng.choice(es)
        ids = tuple(sorted(rng.sample(range(k), 2 if t % 3 == 0 else 4)))
        if len(ids) == 2:
            e = rng.choice(es)
            gates = e, e
        else:
            vs = rng.sample(range(n), 4)
            gates = [tuple(sorted(z)) for z in zip(vs, vs[1:]+vs[:1])]
            rng.shuffle(gates)
        d = list(d)
        for i, z in zip(ids, gates):
            d[i] = z
        d = tuple(d)
        w = r+b+c+d
        if x in r:
            y = left(w, w.index(x), 0)
            assert right(y, 0, w.index(x)) == w
            stats['present'] += 1
        else:
            f = extract(d, ids)
            assert f[:len(ids)] == tuple(gates)
            assert undo(f, ids) == d
            tail = f[len(ids):]
            j = rng.randrange(k+1)
            rout = (x,)+right((x,)+r, 0, j)
            assert rout[1:].count(x) == 1
            assert left(rout, j+1, 1)[2:] == r
            if len(ids) == 2:
                stats['duplicate'] += 1
                y = rout+b+c+tail
            else:
                g = product(n, gates)
                deg = Counter(it.chain(*b))
                res = residuals(n, g)
                beta, gamma = min(res, key=lambda p: sum(deg[u] for u in set(p[0]) & set(p[1])))
                common = set(beta) & set(gamma)
                if common:
                    v, = common
                    assert deg[v] == min(deg[i] for i in set(beta+gamma))
                    stats['triple'] += 1
                else:
                    stats['matching'] += 1
                i, l = rng.randrange(k+1), rng.randrange(k+1)
                z = left(b+c+(beta, gamma), 2*k, i)
                z = left(z, 2*k+1, k+1+l)
                assert z[i] == beta and z[k+1+l] == gamma
                assert right(right(z, k+1+l, 2*k+1), i, 2*k) == b+c+(beta, gamma)
                y = rout+z+tail
        assert y[0] == x and len(y) == len(w) and product(n, y) == product(n, w)
    return dict(seed=seed, **stats)


if __name__ == '__main__':
    data = dict(python=platform.python_version(), rewrites=rewrites(),
                connected={n: connected_four(n) for n in (3, 4, 5)},
                column_test=tiny_columns(), ranks=reverse_ranks(),
                weighted_graphs=trace_check(), routes=[supply(s) for s in (71, 991, 1543)])
    print(json.dumps(data, sort_keys=True))
    Path(__file__).with_name('supply.json').write_text(json.dumps(data, indent=2)+'\n')
