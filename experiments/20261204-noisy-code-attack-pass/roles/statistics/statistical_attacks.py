#!/usr/bin/env python3
"""Held-out Fourier and inverse-output attacks; Python standard library only."""
import argparse
import datetime
import itertools
import json
import math
from pathlib import Path
import random
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import core


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def parity(rows, indices):
    value = 0
    for i in indices:
        value ^= rows[i]
    return value


def feature_test(train_real, train_null, test_real, test_null, count, features):
    best = None
    for indices in features:
        # Mean (-1)^parity: 1 - 2*ones/count.
        delta = 2 * (parity(train_null, indices).bit_count()
                     - parity(train_real, indices).bit_count()) / count
        if best is None or abs(delta) > abs(best[0]):
            best = (delta, indices)
    delta, indices = best
    rm = 1 - 2 * parity(test_real, indices).bit_count() / count
    um = 1 - 2 * parity(test_null, indices).bit_count() / count
    signed_delta = (1 if delta >= 0 else -1) * (rm-um)
    se = math.sqrt(max(0, 2-rm*rm-um*um)/count)
    return {'selected': list(indices), 'train_delta': delta,
            'holdout_real_mean': rm, 'holdout_null_mean': um,
            'signed_holdout_delta': signed_delta,
            'z_approx': signed_delta/se if se else None,
            'hoeffding_two_sided_upper': min(1.0, 2*math.exp(-count*signed_delta**2/4))}


def inverse_summary(rows, n, k, count):
    suffix_rows = rows[k:]
    any_suffix = 0
    for r in suffix_rows:
        any_suffix |= r
    nonzero = any_suffix.bit_count()
    histogram = [0] * (n-k+1)
    values = core.unpack(suffix_rows, count)
    for value in values:
        histogram[value.bit_count()] += 1
    mean = sum(i*q for i,q in enumerate(histogram))/count
    variance = sum((i-mean)**2*q for i,q in enumerate(histogram))/count
    # Conditional coordinate biases omit the exact-membership spike.
    conditional_bias = []
    if nonzero:
        conditional_bias = [1-2*(r & any_suffix).bit_count()/nonzero for r in suffix_rows]
    return {'suffix_zero_count': count-nonzero,
            'suffix_weight_histogram': histogram, 'suffix_weight_mean': mean,
            'suffix_weight_variance': variance,
            'nonzero_suffix_max_abs_coordinate_bias': max(map(abs,conditional_bias),default=None),
            'suffix_weight_at_most_quarter': sum(histogram[:(n-k)//4+1])}


def run_case(n, count, circuit_seed, sample_seed, mode, triple_count):
    start = time.monotonic()
    started = now()
    length = 0 if mode == 'identity' else (4*n if mode == 'shallow' else n**3)
    gates = core.circuit(n, circuit_seed, length=length)
    generation_seconds = time.monotonic()-start
    noise = mode != 'noiseless'
    real = mode != 'placebo'
    sample_seeds = [sample_seed+i for i in range(4)]
    tr, tn, hr, hn = [core.challenge_rows(gates,n,count,s,real=r,noise=noise)
                      for s,r in zip(sample_seeds,[real,False,real,False])]
    sample_seconds = time.monotonic()-start-generation_seconds
    record = {'started_utc': started, 'n':n, 'k':n//4, 'count_each':count,
              'mode':mode, 'gate_count':length, 'circuit_seed':circuit_seed,
              'sample_seeds':sample_seeds,'circuit_sha256':core.fingerprint(gates),
              'noise_eta':0 if not noise else 1/16,
              'expected_zero_noise_mass':(15/16)**n if noise else 1,
              'generation_seconds':generation_seconds, 'sample_seconds':sample_seconds,
              'features':{}}
    feature_rng = random.Random(sample_seed+987654321)
    triple_all = math.comb(n,3)
    if triple_all <= triple_count:
        triples = list(itertools.combinations(range(n),3))
    else:
        selected = set()
        while len(selected)<triple_count:
            selected.add(tuple(sorted(feature_rng.sample(range(n),3))))
        triples = sorted(selected)
    for name,features in [('raw_degree1',[(i,) for i in range(n)]),
                          ('raw_degree2',list(itertools.combinations(range(n),2))),
                          ('raw_degree3',triples)]:
        out = feature_test(tr,tn,hr,hn,count,features)
        out['feature_count']=len(features)
        record['features'][name]=out
    inverse_started=time.monotonic()
    itr,itn,ihr,ihn=[core.evaluate_rows(gates,rows,count,reverse=True)
                     for rows in (tr,tn,hr,hn)]
    record['inverse_seconds']=time.monotonic()-inverse_started
    for name,features in [('inverse_degree1',[(i,) for i in range(n)]),
                          ('inverse_suffix_degree2',list(itertools.combinations(range(n//4,n),2)))]:
        out=feature_test(itr,itn,ihr,ihn,count,features)
        out['feature_count']=len(features)
        record['features'][name]=out
    record['inverse_holdout_real']=inverse_summary(ihr,n,n//4,count)
    record['inverse_holdout_null']=inverse_summary(ihn,n,n//4,count)
    record['finished_utc']=now()
    record['elapsed_seconds']=time.monotonic()-start
    return record


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--ns',default='24,32,48,64,96,128')
    p.add_argument('--count',type=int,default=8192)
    p.add_argument('--seeds',default='173,947,2381')
    p.add_argument('--mode',choices=['target','identity','shallow','noiseless','placebo'],default='target')
    p.add_argument('--triples',type=int,default=12000)
    a=p.parse_args()
    for n in map(int,a.ns.split(',')):
        for seed in map(int,a.seeds.split(',')):
            record=run_case(n,a.count,seed,10000000+n*10000+seed*100,a.mode,a.triples)
            print(json.dumps(record,sort_keys=True),flush=True)


if __name__=='__main__':
    main()
