"""Learn GF(2) quadratic code constraints; independent held-out falsification."""
import argparse
import json
import random
import time
from datetime import datetime, timezone
from pathlib import Path
from core import circuit, challenge_values, fingerprint


def features(value,n):
    out = 1 | (value << 1)
    pos = n+1
    for i in range(n):
        for j in range(i+1,n):
            if (value >> i & 1) and (value >> j & 1):
                out |= 1 << pos
            pos += 1
    return out


def null_vectors(vectors, dimension, limit=16):
    basis={}
    for row in vectors:
        while row:
            pivot=row.bit_length()-1
            if pivot in basis:row ^= basis[pivot]
            else:
                basis[pivot]=row
                break
    selected=[]
    for free in range(dimension):
        if free in basis:continue
        v=1 << free
        for pivot in sorted(basis):
            if (v & basis[pivot]).bit_count()%2:
                v ^= 1 << pivot
        assert all((v & row).bit_count()%2==0 for row in basis.values())
        selected.append(v)
        if len(selected)==limit:break
    return len(basis),selected


def run(n,seed,model):
    start=time.perf_counter()
    gates=circuit(n,seed)
    if model=='identity':gates=[]
    elif model=='linear':
        rng=random.Random(seed)
        gates=[]
        for _ in range(n**3):
            a,b=rng.sample(range(n),2);gates.append((a,(b,)))
    dimension=1+n+n*(n-1)//2
    train_count=dimension+128
    train=challenge_values(gates,n,train_count,seed+341901,noise=False)
    before=time.perf_counter()
    rank,vectors=null_vectors((features(v,n) for v in train),dimension)
    elimination=time.perf_counter()-before
    result={'utc':datetime.now(timezone.utc).isoformat(),'n':n,'k':n//4,
            'seed':seed,'model':model,'gates':len(gates),'gate_sha256':fingerprint(gates),
            'training_count':train_count,'training_distinct_codewords':len(set(train)),
            'quadratic_dimension':dimension,'training_rank':rank,
            'training_nullity':dimension-rank,'selected_constraints':len(vectors),
            'elimination_seconds':elimination}
    if vectors:
        clean=challenge_values(gates,n,2048,seed+654301,noise=False)
        real=challenge_values(gates,n,4096,seed+832701)
        null=challenge_values(gates,n,4096,seed+982371,real=False)
        cleanf=[features(v,n) for v in clean]
        realf=[features(v,n) for v in real]
        nullf=[features(v,n) for v in null]
        result['heldout']=[{'polynomial_hex':hex(v),
            'clean_violations':sum((v&x).bit_count()%2 for x in cleanf),
            'real_zero_count':sum((v&x).bit_count()%2==0 for x in realf),
            'null_zero_count':sum((v&x).bit_count()%2==0 for x in nullf)} for v in vectors]
        result['clean_test_count']=len(clean);result['test_count_per_world']=len(real)
    result['seconds']=time.perf_counter()-start
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--n',type=int,nargs='+',required=True)
    p.add_argument('--seeds',type=int,nargs='+',required=True)
    p.add_argument('--model',choices=['target','linear','identity'],default='target')
    p.add_argument('--output',required=True);a=p.parse_args()
    with Path(a.output).open('a') as f:
        for n in a.n:
            for seed in a.seeds:
                v=run(n,seed,a.model);f.write(json.dumps(v,sort_keys=True)+'\n');f.flush()
                print(json.dumps({k:v[k] for k in ['n','seed','model','training_rank',
                    'quadratic_dimension','selected_constraints','seconds']}),flush=True)
