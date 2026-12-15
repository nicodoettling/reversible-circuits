#!/usr/bin/env python3
"""Independent check from the literal DM.3 map, without relative-kernel formulas."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import platform
import subprocess


def mul(p,q):
    return tuple(p[q[i]] for i in range(len(p)))


def swap(n,i,j):
    a=list(range(n)); a[i],a[j]=a[j],a[i]; return tuple(a)


def F(p,i,j,eta):
    x=p.index(i)
    return mul(p, swap(len(p),x,j) if x!=j else eta)


def check(n):
    identity=tuple(range(n)); edges=list(combinations(range(n),2))
    gates=[swap(n,*e) for e in edges]; sup={a:set(e) for a,e in zip(gates,edges)}
    instructions=list(product(range(n),range(n),gates))
    rows=0; triples=0
    for a in gates:
        compatible=[s for s in instructions if F(identity,*s)==a]
        assert len(compatible)==n*n
        matrix=[]
        for r in gates:
            counts=Counter(mul(a,F(r,*s)) for s in compatible)
            assert set(counts)<=set(gates)
            expected=Counter()
            if r==a:
                expected.update({z:2 for z in gates}); expected[a]+=n
            elif sup[r].isdisjoint(sup[a]):
                expected[r]=n*n-2; expected[a]=2
            else:
                expected[r]=n*(n-1)//2
                expected[mul(a,mul(r,a))]=n*(n-1)//2+n-2
                expected[a]=2
            assert counts==expected
            matrix.append(counts); rows+=1; triples+=len(compatible)
        assert all(sum(row[s] for row in matrix)==n*n for s in gates)
    return dict(N=n, gate_count=len(gates), literal_compatible_instruction_applications=triples,
                exact_kernel_rows=rows, doubly_stochastic=True)

if __name__=='__main__':
    output=dict(command='python3 -B experiments/20261215-120622-gap-frontier/roles/dense_alternatives/audit_reset.py',
                python=platform.python_version(), dependencies='standard library only', randomness='none',
                commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
                script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                checks=[check(n) for n in range(3,9)], status='all assertions passed')
    Path(__file__).with_name('audit_reset_results.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))
