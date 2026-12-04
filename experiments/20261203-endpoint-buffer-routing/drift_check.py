"""Literal exact common-instruction drift check for the proposed cycle potential."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import importlib.util
import json
import platform
import subprocess

spec = importlib.util.spec_from_file_location('square_probe',
    'experiments/20261203-dense-threshold/square_probe.py')
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)


def apply(p, i, j, eta):
    pos = p.index(i)
    return probe.swap(p, (pos, j) if pos != j else eta)


def relative(p, q):
    inv = [0]*len(p)
    for j, i in enumerate(p):
        inv[i] = j
    return tuple(inv[i] for i in q)


def run(n, parts):
    e, q = tuple(range(n)), probe.representative(parts)
    ts = list(combinations(range(n), 2))
    b, c2 = n-len(parts), parts.count(2)
    v8 = 8*b+c2
    total, types = 0, Counter()
    for i in range(n):
        for j in range(n):
            for eta in ts:
                p1, q1 = apply(e,i,j,eta), apply(q,i,j,eta)
                ct = probe.cycle_type(relative(p1,q1))
                assert n-len(ct) <= b
                total += 8*(n-len(ct))+ct.count(2)
                types[ct] += 1
    expected = F(total, n*n*len(ts))
    assert expected <= (1-F(2,9*n*n))*v8
    # Independently verify the ordinary within-cycle and cross-cycle cases.
    cycles = {}
    for i in range(n):
        cyc, j = set(), i
        while j not in cyc:
            cyc.add(j)
            j = q[j]
        cycles[i] = cyc
    for i in range(n):
        for j in range(n):
            if i == j or q[j] == i:
                continue
            ct = probe.cycle_type(relative(apply(e,i,j,ts[0]), apply(q,i,j,ts[0])))
            ci, cj = cycles[i], cycles[j]
            if ci == cj and len(ci) >= 3:
                assert n-len(ct) == b-2
                assert ct.count(2)-c2 <= 2
            elif ci != cj and len(ci)>1 and len(cj)>1:
                assert n-len(ct) == b
                assert ct.count(2) == c2-int(len(ci)==2)-int(len(cj)==2)
    print(json.dumps(dict(check='unconditioned_cycle_potential',N=n,cycle_type=parts,
         potential=str(F(v8,8)), expected_potential=str(expected/8),
         scaled_relative_drift=str((v8-expected)*n*n/v8), passed=True),sort_keys=True),flush=True)


def monochromatic(n):
    e, a = tuple(range(n)), (0,1)
    ts = list(combinations(range(n), 2))
    base = list(e)
    base[2], base[3], base[4] = 3, 4, 2
    cases = 0
    for phase in (0,1):
        p = probe.swap(e,a) if phase else e
        q = probe.swap(tuple(base),a) if phase else tuple(base)
        original = relative(p,q)
        compatible, hits = 0, 0
        for i in range(n):
            for j in range(n):
                for eta in ts:
                    pp = apply(p,i,j,eta)
                    if pp != probe.swap(p,a):
                        continue
                    compatible += 1
                    qq = apply(q,i,j,eta)
                    hit = i in (2,3,4) and p.index(i) == j
                    hits += int(hit)
                    if not hit:
                        assert relative(pp,qq) == original
                    cases += 1
        assert compatible == n*n and hits == 3
    print(json.dumps(dict(check='prescribed_single_swap_word',N=n,
          compatible_cases=cases, first_possible_change_probability=str(F(3,n*n)),
          passed=True),sort_keys=True),flush=True)


if __name__ == '__main__':
    print(json.dumps(dict(check='environment',python=platform.python_version(),seed=None,
          commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
          command='python3 -B experiments/20261203-endpoint-buffer-routing/drift_check.py',
          dependencies='standard library; imports preserved square_probe helpers')),flush=True)
    for n in range(3,11):
        for parts in probe.partition(n):
            if (n-len(parts)) % 2 == 0 and n-len(parts)>0:
                run(n,parts)
    for n in range(5,11):
        monochromatic(n)
