"""Audit square-potential evidence and the intervening-gate obstruction."""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import hashlib
import importlib.util
import json
import platform
import subprocess

spec=importlib.util.spec_from_file_location('probe',
    'experiments/20261203-dense-threshold/square_probe.py')
probe=importlib.util.module_from_spec(spec);spec.loader.exec_module(probe)


def emit(**row):
    print(json.dumps(row,sort_keys=True),flush=True)


if __name__=='__main__':
    source=Path('experiments/20261203-dense-threshold/square-results.jsonl')
    emit(check='environment',python=platform.python_version(),seed=None,
         commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
         command='python3 -B experiments/20261203-232415-fast-slow-frontier/fast_probe.py',
         dependencies='standard library; imports preserved square_probe helpers',
         transition_source=str(source),source_sha256=hashlib.sha256(source.read_bytes()).hexdigest())
    rows=[json.loads(line) for line in source.read_text().splitlines()]
    for n in range(3,11):
        values=[]
        for r in rows:
            if r.get('N')!=n:continue
            ct=r['cycle_type'];v=F(n-len(ct))+F(ct.count(2),8)
            ev=F(0)
            for key,prob in r['transitions'].items():
                t=list(map(int,key.split(',')))
                ev+=F(prob)*(F(n-len(t))+F(t.count(2),8))
            values.append(((v-ev)*n*n/v,ct))
        least,ct=min(values)
        assert least>0
        emit(check='fresh_square_potential',N=n,types=len(values),
             minimum_scaled_relative_drift=str(least),minimizer=ct,
             status='exact finite evidence only')
    for n in range(5,21):
        e=tuple(range(n));q=probe.representative((3,)+(1,)*(n-3))
        a=(3,4);ts=list(combinations(range(n),2));ev=F(0)
        for qq,weight in probe.outcomes(e,q,a,ts).items():
            ct=probe.cycle_type(probe.swap(qq,a))
            ev+=weight*(F(n-len(ct))+F(ct.count(2),8))/(n*n)
        assert ev-2==F(3,4*n*n)
        emit(check='prescribed_gate_potential_increase',N=n,
             initial_relative_type=[3]+[1]*(n-3),gate=[4,5],
             exact_potential_increase=str(ev-2),passed=True,
             consequence='V is not a supermartingale across arbitrary intervening gates')
    for n,m in [(3,4),(4,4),(4,6)]:
        e=tuple(range(n));ts=list(combinations(range(n),2));d=len(ts)
        def endpoint(w):
            p=e
            for a in w:p=probe.swap(p,a)
            return p
        words=[w for w in product(ts,repeat=m) if endpoint(w)==e]
        for k in range(1,m//2+1):
            direct=sum(all(w[2*j]==w[2*j+1] for j in range(k)) for w in words)
            residual=sum(endpoint(w)==e for w in product(ts,repeat=m-2*k))
            assert direct==d**k*residual
            emit(check='compacted_square_count',N=n,m=m,K=k,
                 exact_event_mass=str(F(direct,len(words))),passed=True)
