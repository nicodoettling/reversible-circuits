"""Exact marginal and Hurwitz-exposure bijection checks, including nonidentity."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
import json
import platform
import subprocess
from check import library, evaluate, compose, count_tables


def run(n, r):
    e, ts = library(n)
    counts = count_tables(n, r)
    fibers = defaultdict(list)
    for w in product(ts, repeat=r):
        fibers[evaluate(w, e)].append(w)
    b = ts[0]
    paths = 0
    for g, words in fibers.items():
        size = len(words)
        expected_one = F(counts[r-1][compose(b, g)], size)
        expected_two = F(counts[r-2][g], size)
        for j in range(r):
            source = [w for w in words if w[j] == b]
            assert F(len(source), size) == expected_one
            target = {w for w in words if w[0] == b}
            intermediate = [Counter() for _ in range(r)]
            outputs = set()
            for w in source:
                z = list(w)
                intermediate[0][tuple(z)] += 1
                for step in range(1, r):
                    if step <= j:
                        k = j-step
                        x, y = z[k:k+2]
                        z[k:k+2] = [y, compose(compose(y, x), y)]
                    assert evaluate(z, e) == g
                    intermediate[step][tuple(z)] += 1
                outputs.add(tuple(z))
                paths += 1
            assert outputs == target and len(outputs) == len(source)
            for c in intermediate:
                assert all(v == 1 for v in c.values())
            for i in range(j):
                assert F(sum(w[i] == b and w[j] == b for w in words), size) == expected_two
        # Joint conditioning (U,J) weights the initial word by its b count.
        successes = sum(w.count(b) for w in words)
        assert successes == r*size*expected_one
    print(json.dumps(dict(check='exposure_bijection_and_moments', N=n, r=r,
          endpoint_fibers=len(fibers), paths=paths, passed=True), sort_keys=True), flush=True)


if __name__ == '__main__':
    print(json.dumps(dict(check='environment', python=platform.python_version(), seed=None,
          commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
          command='python3 -B experiments/20261203-endpoint-buffer-routing/exposure_check.py',
          dependencies='standard library; local check.py helpers')), flush=True)
    for case in [(3,4), (4,4), (4,6), (3,5)]:
        run(*case)
