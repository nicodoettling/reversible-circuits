#!/usr/bin/env python3
"""Select a parity after partially inverting the public circuit, then holdout."""
import argparse
import itertools
import json
import math
from pathlib import Path
import random
import sys
import time

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import core
from statistical_attacks import now, feature_test


def run(n,seed,count,mode):
    start=time.monotonic();started=now()
    gates=core.circuit(n,seed)
    seeds=[80000000+n*10000+seed*100+i for i in range(4)]
    rows=[core.challenge_rows(gates,n,count,s,real=(mode!='placebo' and j%2==0)) for j,s in enumerate(seeds)]
    remaining=sorted(set([0,1,n,4*n,n*n,n*n*4,len(gates)//4,len(gates)//2,3*len(gates)//4,len(gates)-4*n,len(gates)-n,len(gates)]),reverse=True)
    features=[(i,) for i in range(n)]+list(itertools.combinations(range(n),2))
    rng=random.Random(seed+992873)
    features+=sorted({tuple(sorted(rng.sample(range(n),3))) for _ in range(12000)})
    best=None;per_stage=[];old=len(gates)
    for left in remaining:
        if left<old:
            suffix=gates[left:old]
            rows=[core.evaluate_rows(suffix,r,count,reverse=True) for r in rows]
        result=feature_test(*rows,count,features)
        result['remaining_prefix_gates']=left
        per_stage.append(result)
        if best is None or abs(result['train_delta'])>abs(best['train_delta']):
            best=result
        old=left
    # The selection uses training only, across both stages and parities.
    return {'started_utc':started,'finished_utc':now(),'elapsed_seconds':time.monotonic()-start,
            'n':n,'k':n//4,'gate_count':n**3,'mode':mode,'count_each':count,
            'circuit_seed':seed,'sample_seeds':seeds,'circuit_sha256':core.fingerprint(gates),
            'feature_pool_count':len(features),'stages':per_stage,'selected_by_training':best}


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--ns',default='64,96,128')
    p.add_argument('--count',type=int,default=32768)
    p.add_argument('--seeds',default='173,947,2381')
    p.add_argument('--mode',choices=['target','placebo'],default='target')
    a=p.parse_args()
    for n in map(int,a.ns.split(',')):
        for seed in map(int,a.seeds.split(',')):
            print(json.dumps(run(n,seed,a.count,a.mode),sort_keys=True),flush=True)
