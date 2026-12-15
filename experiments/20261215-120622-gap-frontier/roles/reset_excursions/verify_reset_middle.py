#!/usr/bin/env python3
"""Exact local checks for the reset middle-deck lemma; rightmost-first."""
import itertools
import json
import platform
import subprocess
from pathlib import Path


def mul(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def swap(n, i, j):
    p = list(range(n))
    p[i], p[j] = p[j], p[i]
    return tuple(p)


def inverse(p):
    q = [0] * len(p)
    for i, x in enumerate(p):
        q[x] = i
    return tuple(q)


def dist(p):
    seen = set()
    count = 0
    for i in range(len(p)):
        if i not in seen:
            count += 1
            while i not in seen:
                seen.add(i)
                i = p[i]
    return len(p) - count


def ordinary(q, a, label, target, eta):
    x = inverse(q)[label]
    return mul(mul(a, q), eta if x == target else swap(len(q), x, target))


def fallback(q, a, j):
    x = inverse(q)[j]
    return mul(mul(a, q), a if x == j else swap(len(q), x, j))


def run(n):
    edges = list(itertools.combinations(range(n), 2))
    trans = [swap(n, *edge) for edge in edges]
    support = dict(zip(trans, map(set, edges)))
    d = len(edges)
    index = {t: i for i, t in enumerate(trans)}
    kernel_checks = 0
    for a, (u, v) in zip(trans, edges):
        counts = [[0] * d for _ in trans]
        for k, r in enumerate(trans):
            for label, target in ((u, v), (v, u)):
                for eta in trans:
                    out = ordinary(r, a, label, target, eta)
                    assert dist(out) == 1
                    counts[k][index[out]] += 1
            for j in range(n):
                out = fallback(r, a, j)
                assert dist(out) == 1
                counts[k][index[out]] += 1
            assert sum(counts[k]) == n * n
        assert all(sum(counts[k][j] for k in range(d)) == n * n for j in range(d))
        for k, r in enumerate(trans):
            expected = [0] * d
            if r == a:
                for j in range(d):
                    expected[j] = 2
                expected[index[a]] += n
            elif support[r].isdisjoint(support[a]):
                expected[index[r]] = n * n - 2
                expected[index[a]] = 2
            else:
                # Avoid fractions by comparing twice the integer count.
                expected2 = [0] * d
                expected2[index[r]] = n * (n - 1)
                expected2[index[mul(mul(a, r), a)]] = n * (n - 1) + 2 * (n - 2)
                expected2[index[a]] = 4
                assert [2 * z for z in counts[k]] == expected2
                continue
            assert counts[k] == expected
        kernel_checks += d
    births = 0
    cut_checks = 0
    for r in trans:
        for eta in trans:
            q = mul(r, eta)
            if dist(q) != 2:
                continue
            assert dist(mul(r, q)) == 1
            moved = [j for j in range(n) if q[j] != j and j not in support[r]]
            assert moved
            for j in moved:
                cut = mul(q, swap(n, inverse(q)[j], j))
                assert cut == r
                cut_checks += 1
                for a in trans:
                    if len(support[a] & support[r]) == 1:
                        out = fallback(q, a, j)
                        assert dist(out) == 2
                        out_support = {i for i in range(n) if out[i] != i}
                        assert len(out_support) == 3
                        assert out_support == support[a] | support[r]
                        births += 1
    return dict(N=n, d=d, odd_kernel_rows_checked=kernel_checks,
                cut_identities_checked=cut_checks, triple_births_checked=births,
                doubly_stochastic=True, formulas_exact=True)


if __name__ == '__main__':
    output = dict(
        python=platform.python_version(),
        commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
        command='python3 experiments/20261215-120622-gap-frontier/roles/reset_excursions/verify_reset_middle.py',
        randomness='none: exhaustive exact checks',
        results=[run(n) for n in range(3, 9)],
    )
    path = Path(__file__).with_name('reset_middle_checks.json')
    path.write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps(output, indent=2))
