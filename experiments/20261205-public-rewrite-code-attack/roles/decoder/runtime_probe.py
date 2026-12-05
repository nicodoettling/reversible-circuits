"""Separate variant probe: more local updates, same fixed odd-count attack."""
from collections import Counter
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import platform
import random
import subprocess
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
spec = importlib.util.spec_from_file_location('public_code_empirical', HERE.parent/'empirical/attack.py')
emp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(emp)


def interval(hits,total):
    z=1.959963984540054
    p=hits/total
    c=(p+z*z/(2*total))/(1+z*z/total)
    r=z*math.sqrt(p*(1-p)/total+z*z/(4*total*total))/(1+z*z/total)
    return [c-r,c+r]


def main():
    started=time.perf_counter()
    enc=emp.Encoder(5)
    records=[]
    summary=dict(commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
                 python=platform.python_version(),dependencies='standard library only',
                 command='python3 experiments/20261205-public-rewrite-code-attack/roles/decoder/runtime_probe.py',
                 threshold=16,attack='accept planted iff odd gate-multiplicity count <=16',
                 null_fpr=0.0353683167,scope='separate increased-T variant; not frozen assumption',variants=[])
    with (HERE/'runtime-probe-results.jsonl').open('w') as stream:
        for multiplier in (4,16):
            enc.T=multiplier*enc.m*enc.m
            enc.b=enc.n+(enc.T-1).bit_length()+(enc.d**5-1).bit_length()+40
            group=[]
            for seed_group in (17011,29021):
                for index in range(8):
                    seed=10**11+10**8*multiplier+seed_group+100003*index
                    rng=random.Random(seed)
                    program_seed=rng.getrandbits(128)
                    steps=enc.program(program_seed)
                    half=tuple(rng.randrange(enc.d) for _ in range(enc.m//2))
                    base=half+half[::-1]
                    clean=enc.apply(steps,base)
                    assert enc.core.evaluate(clean)==enc.core.identity
                    noisy=list(clean)
                    marked=rng.sample(range(enc.m),enc.t)
                    for i in marked:
                        noisy[i]=rng.randrange(enc.d)
                    clean_odd=sum(v%2 for v in Counter(clean).values())
                    odd=sum(v%2 for v in Counter(noisy).values())
                    r=dict(n=enc.n,d=enc.d,m=enc.m,T=enc.T,t=enc.t,b=enc.b,
                           multiplier=multiplier,seed_group=seed_group,seed=seed,program_seed=program_seed,
                           program_sha256=hashlib.sha256(json.dumps(steps,separators=(',',':')).encode()).hexdigest(),
                           C=list(half),clean=list(clean),Y=noisy,marked=marked,
                           actual_errors=sum(a!=b for a,b in zip(clean,noisy)),clean_odd=clean_odd,odd=odd,accept=int(odd<=16))
                    group.append(r)
                    records.append(r)
                    stream.write(json.dumps(r,separators=(',',':'))+'\n')
                    stream.flush()
                print(json.dumps(dict(multiplier=multiplier,seed_group=seed_group,completed=len(group),elapsed=time.perf_counter()-started)),flush=True)
            hits=sum(r['accept'] for r in group)
            summary['variants'].append(dict(multiplier=multiplier,T=enc.T,b=enc.b,hits=hits,total=len(group),
                                            tpr=hits/len(group),wilson95=interval(hits,len(group)),
                                            empirical_advantage=hits/len(group)-summary['null_fpr'],
                                            odd_counts=[r['odd'] for r in group],clean_odd_counts=[r['clean_odd'] for r in group]))
            print(json.dumps(summary['variants'][-1]),flush=True)
    summary['elapsed_seconds']=time.perf_counter()-started
    (HERE/'runtime-probe-summary.json').write_text(json.dumps(summary,indent=2)+'\n')


if __name__=='__main__':
    main()
