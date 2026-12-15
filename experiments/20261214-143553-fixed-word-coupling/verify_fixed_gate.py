"""Exhaustive checks of the fixed-buffer transition claims, not a proof by size."""
from collections import Counter
from fractions import Fraction as F
import importlib.util
import itertools
import json
from pathlib import Path
import platform
import subprocess

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('probe', ROOT/'experiments/20261203-dense-threshold/square_probe.py')
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)


def data(q):
    seen, cycles = set(), []
    for i in range(len(q)):
        if i not in seen:
            c, j = [], i
            while j not in seen:
                seen.add(j)
                c.append(j)
                j = q[j]
            cycles.append(c)
    b = len(q)-len(cycles)
    s = sum(len(c) for c in cycles if len(c)>1)
    if q[0] == 0 and q[1] == 1:
        cls = 'G'
    elif (q[0] == 0) != (q[1] == 1):
        cls = 'F'
    else:
        c = next(c for c in cycles if 0 in c)
        cls = 'E' if 1 not in c else 'A' if len(c)==2 else 'B'
    return b, s, cls


def run(n):
    e = tuple(range(n))
    edges = list(itertools.combinations(range(n),2))
    cases = Counter()
    for q in itertools.permutations(range(n)):
        b,s,cls = data(q)
        if b == 0 or b%2:
            continue
        assert s >= b+1
        out = Counter()
        for r,count in probe.outcomes(e,q,(0,1),edges).items():
            relative = tuple(1 if x==0 else 0 if x==1 else x for x in r)
            b1,s1,c1 = data(relative)
            assert b1 <= b and (b-b1)%2 == 0
            out['drop' if b1 < b else c1] += count
        assert sum(out.values()) == n*n
        if cls == 'G':
            assert out == Counter(G=n*n-s,A=s)
        elif cls == 'F':
            assert set(out) <= {'F','A','B'}
            assert out['F'] == n*n-s
            assert out['A'] <= 2 and out['B'] >= s/2
        elif cls == 'E':
            assert set(out) <= {'E','F','B'}
            assert out['F'] == n*(n-1)
            assert out['B'] == s
        elif cls == 'B':
            assert out['drop'] >= n*(n-1)//2
        else:
            assert set(out) <= {'A','G','F','drop'}
            assert out['F'] == 4*(n-2)
        cases[b,cls] += 1
    print(json.dumps(dict(check='fixed_gate_transition_claims',N=n,
                         even_nonidentity_permutations=sum(cases.values()),
                         classes={f'{b}:{c}':v for (b,c),v in sorted(cases.items())},
                         status='all exact multiplicities passed'),sort_keys=True),flush=True)


if __name__ == '__main__':
    print(json.dumps(dict(check='environment',python=platform.python_version(),
                         commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
                         command='python3 -B experiments/20261214-143553-fixed-word-coupling/verify_fixed_gate.py',
                         seed=None,dependencies='standard library only')),flush=True)
    for n in range(3,9):
        run(n)
