"""Exact local-method diagnostics; these are not global mixing estimates."""
from collections import Counter
from fractions import Fraction as F
import itertools
import json
import platform
import subprocess


def emit(**row):
    print(json.dumps(row, sort_keys=True), flush=True)


def mul(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def swap(p, a):
    q = list(p)
    i, j = a
    q[i], q[j] = q[j], q[i]
    return tuple(q)


def counts(n, max_r):
    e = tuple(range(n))
    edges = list(itertools.combinations(range(n), 2))
    rows = [Counter({e: 1})]
    for _ in range(max_r):
        row = Counter()
        for p, count in rows[-1].items():
            for a in edges:
                row[swap(p, a)] += count
        rows.append(row)
    return e, edges, rows


def marginal(rows, u, v, r, j):
    den = rows[r][mul(inv(u), v)]
    assert den
    out = {}
    for g, left in rows[j].items():
        z = mul(u, g)
        right = rows[r-j][mul(inv(z), v)]
        if right:
            out[z] = F(left*right, den)
    assert sum(out.values()) == 1
    return out


def tv(p, q):
    return sum(abs(p.get(x, 0)-q.get(x, 0)) for x in p.keys() | q.keys()) / 2


def prefix(word, e):
    out = [e]
    for a in word:
        out.append(mul(out[-1], a))
    return out


def influence():
    for n in range(3, 9):
        e, edges, rows = counts(n, 5)
        a, b = swap(e, (0, 1)), swap(e, (0, 2))
        m, k = 14, 7
        x, y = [a]*m, [a]*m
        y[k-1:k+1] = [b, b]
        px, py = prefix(x, e), prefix(y, e)
        assert px[-1] == py[-1] == e
        assert sum(u != v for u, v in zip(px, py)) == 1
        drifts = {}
        for r in range(2, 6):
            total = F(0)
            boundary_influence = []
            for start in range(m-r+1):
                outside = sum(px[j] != py[j] for j in range(1, m)
                              if not start < j < start+r)
                lower = F(outside)
                local = []
                for j in range(1, r):
                    value = tv(marginal(rows, px[start], px[start+r], r, j),
                               marginal(rows, py[start], py[start+r], r, j))
                    local.append(value)
                    lower += value
                total += lower - 1
                if start == k or start+r == k:
                    boundary_influence.append([str(z) for z in local])
            drift = total / (2*(m-r+1))
            drifts[r] = drift
            emit(check='prefix_hamming_window_lower_bound', N=n, m=m, r=r,
                 initial_distance=1, lazy_expected_drift_lower_bound=str(drift),
                 boundary_tv=boundary_influence,
                 interpretation='positive value rules out one-step contraction for same-window couplings in this metric')
        combined = sum(drifts[r] for r in (3, 4, 5)) / 3
        emit(check='K345_prefix_hamming_lower_bound', N=n, m=m,
             lazy_expected_drift_lower_bound=str(combined), positive=combined > 0)


def triple_fibers():
    n = 6
    e, edges, rows = counts(n, 3)
    ts = [swap(e, a) for a in edges]
    cases = Counter()
    for a, b, c in itertools.product(ts, repeat=3):
        support = lambda t: {i for i in range(n) if t[i] != i}
        if a == c or support(b) & (support(a) | support(c)):
            continue
        p = mul(mul(a, b), c)
        transformed = mul(mul(c, mul(mul(c, a), c)), b)
        assert p == transformed
        expected = 6 if support(a).isdisjoint(support(c)) else 9
        assert rows[3][p] == expected
        cases[expected] += 1
    emit(check='prefix_projection_minimal_triple_fibers', N=n,
         cases={str(k): v for k, v in sorted(cases.items())},
         status='exact finite verification; uniform combinatorial proof required separately')


if __name__ == '__main__':
    emit(check='environment', python=platform.python_version(),
         commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
         command='python3 -B experiments/20261214-135428-mixing-factor-n2/check.py',
         seed=None, dependencies='standard library only')
    influence()
    triple_fibers()
