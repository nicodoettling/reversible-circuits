"""Rare-cap boundary and stationary escape checks; no asymptotic inference."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import importlib.util
import json
import platform
import subprocess

spec = importlib.util.spec_from_file_location('inherited',
    'experiments/20261124-conductance-audit/check.py')
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)


def emit(**row):
    print(json.dumps(row, sort_keys=True), flush=True)


def exact_caps(n, m):
    edges, perms = old.setup(n)
    words = [w for w in product(range(len(edges)), repeat=m)
             if old.product(w, perms, n) == tuple(range(n))]
    sizes = {w: max((len(js)//2 for _, js in old.components(w, edges, n)), default=0)
             for w in words}
    boundaries = 0
    # Test arbitrary changed positions, not merely consecutive blocks.
    for b in range(1, min(m, 5)+1):
        for slots in combinations(range(m), b):
            exterior = [j for j in range(m) if j not in slots]
            fibers = defaultdict(list)
            for w in words:
                fibers[tuple(w[j] for j in exterior)].append(w)
            for cap in range(1, m//2):
                threshold = (F(cap)-F(b, 2))/(b+1)
                for fiber in fibers.values():
                    if any(sizes[w] > cap for w in fiber):
                        for w in fiber:
                            if sizes[w] <= cap:
                                assert sizes[w] > threshold
                                boundaries += 1
    records = []
    for name, lengths in [('pair',[2]), ('project',[r for r in (3,4,5) if r<=m])]:
        if not lengths:
            continue
        for cap in range(1,m//2):
            inside = {w for w in words if sizes[w]<=cap}
            if not inside or len(inside)==len(words):
                continue
            mass = F(len(inside),len(words))
            row_exit = {w:F(0) for w in inside}
            for r in lengths:
                for j in range(m-r+1):
                    fibers = defaultdict(list)
                    for w in words:
                        fibers[w[:j]+w[j+r:]].append(w)
                    for fiber in fibers.values():
                        out = sum(w not in inside for w in fiber)
                        for w in fiber:
                            if w in inside:
                                row_exit[w] += F(out,2*len(lengths)*(m-r+1)*len(fiber))
            escape = sum(row_exit.values())/len(inside)
            flow = mass*escape
            indicator_rayleigh = flow/(mass*(1-mass))
            assert indicator_rayleigh == escape/(1-mass)
            records.append(dict(kernel=name,cap=cap,mass=str(mass),
                conditional_escape=str(escape),flow=str(flow),
                indicator_rayleigh=str(indicator_rayleigh)))
    emit(check='exact_cap_boundary',N=n,m=m,states=len(words),
         arbitrary_slot_boundary_checks=boundaries,cuts=records,passed=True)


def multiply(row, matrix):
    return [sum(row[i]*matrix[i][j] for i in range(len(row)))
            for j in range(len(row))]


def stationary_escape():
    # Nonreversible clockwise flow with a rare two-state trap.
    pi = [F(1,200),F(1,200),F(99,100)]
    c=F(1,10000)
    p=[[F(int(i==j)) for j in range(3)] for i in range(3)]
    for i in range(3):
        p[i][i] -= c/pi[i]
        p[i][(i+1)%3] += c/pi[i]
    assert multiply(pi,p)==pi
    assert pi[0]*p[0][1] != pi[1]*p[1][0]
    mass=sum(pi[:2]);delta=c/mass
    law=[F(1,2),F(1,2),F(0)]
    survived=law[:]
    for t in range(31):
        tv=sum(abs(a-b) for a,b in zip(law,pi))/2
        assert tv >= 1-mass-t*delta
        assert 1-sum(survived) <= t*delta
        law=multiply(law,p)
        survived=multiply(survived,p);survived[2]=F(0)
    # Reversible two-state example: small mass does not remove a small gap.
    mass=F(1,100);delta=F(1,1000);beta=mass*delta/(1-mass)
    gap=delta+beta
    assert gap==delta/(1-mass)
    emit(check='rare_stationary_escape',nonreversible_times=31,
         reversible_mass=str(mass),reversible_gap=str(gap),passed=True)


if __name__=='__main__':
    emit(check='environment',python=platform.python_version(),seed=None,
         commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
         command='python3 -B experiments/20261203-232415-fast-slow-frontier/check.py',
         dependencies='standard library; imports preserved conductance checker')
    for n,m in [(3,4),(4,4),(4,6)]:
        exact_caps(n,m)
    stationary_escape()
    emit(check='scope',odd_identity='empty',m0='singleton',m2='outside asymptotic band',
         N2='singleton',near_minimal='no connected-fiber assertion',
         verdict='all finite checks passed; universal proof separate')
