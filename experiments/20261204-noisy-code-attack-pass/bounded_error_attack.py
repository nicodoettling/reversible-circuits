"""Polynomial fixed-radius inverse-membership attack; explicit finite costs."""
import argparse
import itertools
import json
import math
import random
import time
from datetime import datetime, timezone
from pathlib import Path
from core import circuit, evaluate_many, evaluate_rows, fingerprint, pack


def masks(n, radius):
    out = [0]
    for r in range(1,radius+1):
        out.extend(sum(1 << j for j in c) for c in itertools.combinations(range(n),r))
    return out


def decode(gates, n, values, radius):
    errors = masks(n,radius)
    # Pack one block of all candidate repairs for each received word.
    rows = [0]*n
    stride = len(errors)
    error_rows = pack(errors,n)
    block_mask = (1 << stride)-1
    for j,value in enumerate(values):
        for i in range(n):
            block = error_rows[i] ^ (block_mask if value >> i & 1 else 0)
            rows[i] |= block << (j*stride)
    count = stride*len(values)
    rows = evaluate_rows(gates,rows,count,reverse=True)
    bad = 0
    for row in rows[n//4:]:
        bad |= row
    good = ((1 << count)-1) ^ bad
    accepted=[]
    for j in range(len(values)):
        block = (good >> (j*stride)) & block_mask
        accepted.append(bool(block))
    return accepted,stride


def run(n,seed,radius,queries):
    started=time.perf_counter()
    gates=circuit(n,seed)
    build=time.perf_counter()-started
    rng=random.Random(seed+119991)
    secrets=[rng.getrandbits(n//4) for _ in range(queries)]
    clean=evaluate_many(gates,secrets,n)
    errors=[sum((rng.randrange(16)==0) << j for j in range(n))
            for _ in range(queries)]
    real=[x^e for x,e in zip(clean,errors)]
    null=[rng.getrandbits(n) for _ in range(queries)]
    # Four known weights exercise the threshold independently of random tails.
    controls=[]
    control_weights=[]
    for weight in range(radius+2):
        e=sum(1 << j for j in rng.sample(range(n),weight))
        controls.append(clean[0]^e);control_weights.append(weight)
    before=time.perf_counter()
    decisions,stride=decode(gates,n,real+null+controls,radius)
    attack_seconds=time.perf_counter()-before
    real_d=decisions[:queries];null_d=decisions[queries:2*queries]
    control_d=decisions[2*queries:]
    assert all(v for v,w in zip(control_d,control_weights) if w<=radius)
    assert all(ok for ok,e in zip(real_d,errors) if e.bit_count()<=radius)
    return {'timestamp_utc':datetime.now(timezone.utc).isoformat(),'n':n,'k':n//4,
            'seed':seed,'gates':len(gates),'gate_sha256':fingerprint(gates),
            'radius':radius,'queries_per_world':queries,'candidate_errors_per_query':stride,
            'real_accepts':sum(real_d),'null_accepts':sum(null_d),
            'true_error_weights':[e.bit_count() for e in errors],
            'real_decisions':real_d,'null_decisions':null_d,
            'control_weights':control_weights,'control_decisions':control_d,
            'model_guaranteed_real_acceptance':sum(math.comb(n,j)*(1/16)**j*(15/16)**(n-j)
                                                   for j in range(radius+1)),
            'null_acceptance_union_bound':min(1.0,2.0**(n//4-n)*stride),
            'circuit_build_seconds':build,'attack_seconds':attack_seconds,
            'total_seconds':time.perf_counter()-started,
            'asymptotic_scope':'fixed radius polynomial; advantage bound decays exponentially in n'}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--n',type=int,nargs='+',required=True)
    p.add_argument('--seeds',type=int,nargs='+',required=True)
    p.add_argument('--radius',type=int,default=2);p.add_argument('--queries',type=int,default=16)
    p.add_argument('--output',required=True);a=p.parse_args()
    with Path(a.output).open('a') as f:
        for n in a.n:
            for seed in a.seeds:
                result=run(n,seed,a.radius,a.queries)
                f.write(json.dumps(result,sort_keys=True)+'\n');f.flush()
                print(json.dumps({k:result[k] for k in ['n','seed','radius','real_accepts',
                    'null_accepts','queries_per_world','attack_seconds']}),flush=True)
