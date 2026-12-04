"""Exact endpoint-buffer counts and demand formulas; finite falsification only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import ceil, factorial, log
import json
import platform
import subprocess


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def library(n):
    e = tuple(range(n))
    ts = []
    for i, j in combinations(range(n), 2):
        a = list(e)
        a[i], a[j] = a[j], a[i]
        ts.append(tuple(a))
    return e, ts


def evaluate(word, e):
    p = e
    for a in word:
        p = compose(p, a)
    return p


def emit(**row):
    print(json.dumps(row, sort_keys=True), flush=True)


def count_tables(n, end):
    e, ts = library(n)
    counts = [Counter({e: 1})]
    for _ in range(end):
        nxt = Counter()
        for g, count in counts[-1].items():
            for a in ts:
                nxt[compose(g, a)] += count
        counts.append(nxt)
    return counts


def finite_route(n, m, r, endpoint_index):
    e, ts = library(n)
    fibers = defaultdict(list)
    for w in product(ts, repeat=m):
        fibers[evaluate(w, e)].append(w)
    G = sorted(fibers)[endpoint_index]
    words = fibers[G]
    Z, q = len(words), m-r
    buffers = defaultdict(list)
    for c in product(ts, repeat=r):
        buffers[evaluate(c, e)].append(c)
    counts = count_tables(n, m)
    stage_cases, edge_cases = 0, 0
    for k in range(1, q):
        pc = Counter(w[:k] for w in words)
        sc = Counter(w[k+r:] for w in words)
        mass = F(0)
        for p, np in pc.items():
            P = evaluate(p, e)
            for s, ns in sc.items():
                S = evaluate(s, e)
                h = compose(compose(inverse(P), G), inverse(S))
                assert buffers[h], (n, m, r, k, h)
                direct = F(np*ns, Z*Z*len(buffers[h]))
                predicted = F(counts[m-k][compose(inverse(P), G)] *
                              counts[k+r][compose(G, inverse(S))],
                              Z*counts[r][h])
                assert direct*Z == predicted
                for c in buffers[h]:
                    assert evaluate(p+c+s, e) == G
                    stage_cases += 1
                    mass += direct
        assert mass == 1
    # Internal adjacent stages: construct their actual demand by independently
    # drawing endpoint prefix/suffix and the two correction words.
    for k in range(1, q-1):
        pc = Counter(w[:k+1] for w in words)
        sc = Counter(w[k+r:] for w in words)
        mass = F(0)
        for pb, np in pc.items():
            p, b = pb[:-1], pb[-1]
            P = evaluate(p, e)
            for av, ns in sc.items():
                a, v = av[0], av[1:]
                V = evaluate(v, e)
                h = compose(compose(inverse(P), G), inverse(V))
                ha, bh = compose(h, a), compose(b, h)
                old, new = buffers[ha], buffers[bh]
                assert old and new
                direct = F(np*ns, Z*Z*len(old)*len(new))
                predicted = F(counts[r+1][h] *
                              counts[k+r][compose(compose(G, inverse(V)), a)] *
                              counts[m-k-1][compose(compose(b, inverse(P)), G)],
                              Z*counts[r][ha]*counts[r][bh])
                assert direct*Z*counts[r+1][h] == predicted
                for c in old:
                    for cc in new:
                        w, ww = p+c+(a,)+v, p+(b,)+cc+v
                        assert len(w) == len(ww) == m
                        assert evaluate(w, e) == evaluate(ww, e) == G
                        assert w[:k] == ww[:k] and w[k+r+1:] == ww[k+r+1:]
                        assert evaluate(c+(a,), e) == evaluate((b,)+cc, e)
                        mass += direct
                        edge_cases += 1
        assert mass == 1
    # Boundary edge laws, independently obtained from one endpoint word and
    # the single-gate marginal of the other endpoint.
    first = Counter(w[0] for w in words)
    last = Counter(w[-1] for w in words)
    boundary_cases = 0
    if q >= 2:
        for side in ('first', 'last'):
            mass = F(0)
            for w in words:
                if side == 'first':
                    block = w[:r+1]
                    h = evaluate(block, e)
                    for b, nb in first.items():
                        bh = compose(b, h)
                        for cc in buffers[bh]:
                            direct = F(nb, Z*Z*counts[r][bh])
                            ratio = F(counts[m-1][compose(b, G)]*counts[r+1][h],
                                      Z*counts[r][bh])
                            assert direct*Z*counts[r+1][h] == ratio
                            assert evaluate((b,)+cc+w[r+1:], e) == G
                            mass += direct
                            boundary_cases += 1
                else:
                    h = evaluate(w[-r-1:], e)
                    for a, na in last.items():
                        ha = compose(h, a)
                        for c in buffers[ha]:
                            direct = F(na, Z*Z*counts[r][ha])
                            ratio = F(counts[m-1][compose(G, a)]*counts[r+1][h],
                                      Z*counts[r][ha])
                            assert direct*Z*counts[r+1][h] == ratio
                            assert evaluate(w[:-r-1]+c+(a,), e) == G
                            mass += direct
                            boundary_cases += 1
            assert mass == 1
    emit(check='exact_sliding_route', N=n, m=m, r=r, endpoint=G,
         states=Z, stage_cases=stage_cases, internal_edge_cases=edge_cases,
         boundary_cases=boundary_cases, passed=True)


def smoothing(n):
    B = ceil(8*n*log(n+1))
    counts = count_tables(n, B+5)
    d, H = n*(n-1)//2, factorial(n)//2
    extrema = []
    for r in range(B, B+6):
        vals = [F(H*c, d**r) for c in counts[r].values()]
        assert len(vals) == H
        assert min(vals) >= F(15, 16) and max(vals) <= F(17, 16)
        extrema.append(dict(length=r, scaled_min_exact=str(min(vals)),
                            scaled_max_exact=str(max(vals))))
    emit(check='endpoint_pointwise_counts', N=n, B=B, extrema=extrema, passed=True)


def normalization():
    cases = 0
    for r in range(1, 21):
        for q in range(1, 31):
            m = r+q
            coverage = [sum(t <= j < t+r for t in range(q)) for j in range(m-1)]
            assert max(coverage) == min(r, q)
            # Local bond weight is 1/(2r); global bond weight 1/(2(m-1)).
            assert max(F(c, 2*r) / F(1, 2*(m-1)) for c in coverage) == F((m-1)*min(r,q), r)
            cases += 1
    emit(check='single_length_scan_normalization', cases=cases, passed=True)


if __name__ == '__main__':
    emit(check='environment', python=platform.python_version(), seed=None,
         commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
         command='python3 -B experiments/20261203-endpoint-buffer-routing/check.py',
         dependencies='standard library')
    for args in ((3,4,2,0), (4,4,2,0), (4,6,2,0), (3,5,2,0), (4,5,2,1), (3,6,3,1)):
        finite_route(*args)
    for n in range(3, 7):
        smoothing(n)
    normalization()
    emit(check='scope', odd_identity='empty', m0='singleton', m2='below buffer theorem',
         N2='singleton fibers', near_minimal='outside smoothing premise', q1='whole-word demand',
         status='all exact checks passed; no finite-to-asymptotic inference')
