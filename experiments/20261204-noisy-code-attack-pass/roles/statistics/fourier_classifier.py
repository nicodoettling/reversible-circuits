#!/usr/bin/env python3
"""Train a sparse degree<=3 Fourier score; evaluate separate holdout sets."""
import argparse
import bisect
import heapq
import itertools
import json
import math
from pathlib import Path
import random
import statistics
import sys
import time

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import core
from statistical_attacks import now, parity


def weighted_scores(rows, count, selected):
    # Bit-sliced exact accumulation, then unpack only the logarithmic score bits.
    mask=(1<<count)-1
    planes=[]
    total_weight=0
    for signed_weight, feature in selected:
        weight=abs(signed_weight)
        total_weight+=weight
        matches=parity(rows,feature)
        if signed_weight>0:
            matches ^= mask
        bit=0
        while weight:
            if weight&1:
                carry=matches
                j=bit
                while carry:
                    while len(planes)<j:
                        planes.append(0)
                    if j==len(planes):
                        planes.append(carry)
                        break
                    old=planes[j]
                    planes[j] ^= carry
                    carry &= old
                    j+=1
            weight >>= 1
            bit+=1
    return [2*x-total_weight for x in core.unpack(planes,count)]


def validate():
    rng=random.Random(582901)
    rows=[rng.getrandbits(31) for _ in range(7)]
    selected=[(rng.randrange(-50,51),tuple(rng.sample(range(7),rng.randrange(1,4)))) for _ in range(90)]
    fast=weighted_scores(rows,31,selected)
    slow=[sum(w*(1-2*((parity(rows,f)>>j)&1)) for w,f in selected) for j in range(31)]
    assert fast==slow
    return 31


def metrics(real,null):
    ordered=sorted(null)
    auc=sum(bisect.bisect_left(ordered,x)+0.5*(bisect.bisect_right(ordered,x)-bisect.bisect_left(ordered,x)) for x in real)/(len(real)*len(null))
    rm=statistics.fmean(real)
    um=statistics.fmean(null)
    se=math.sqrt(statistics.variance(real)/len(real)+statistics.variance(null)/len(null))
    pr=sum(x>0 for x in real)/len(real)
    pu=sum(x>0 for x in null)/len(null)
    bse=math.sqrt(pr*(1-pr)/len(real)+pu*(1-pu)/len(null))
    return {'mean_real':rm,'mean_null':um,'mean_z_approx':(rm-um)/se if se else None,
            'auc':auc,'threshold_zero_real_rate':pr,'threshold_zero_null_rate':pu,
            'threshold_zero_advantage':pr-pu,'threshold_zero_z_approx':(pr-pu)/bse if bse else None,
            'count_real':len(real),'count_null':len(null)}


def run(n,seed,count,mode,coordinate,feature_counts,train_count=None):
    train_count=train_count or count
    started=now(); clock=time.monotonic()
    gates=core.circuit(n,seed)
    seeds=[40000000+n*10000+seed*100+i for i in range(4)]
    sizes=[train_count,train_count,count,count]
    batches=[core.challenge_rows(gates,n,size,s,real=(mode!='placebo' and j%2==0)) for j,(s,size) in enumerate(zip(seeds,sizes))]
    if coordinate=='inverse':
        batches=[core.evaluate_rows(gates,r,size,reverse=True) for r,size in zip(batches,sizes)]
    tr,tn,hr,hn=batches
    tr_mask=(1<<train_count)-1
    tn_mask=tr_mask
    nr=nu=train_count
    if coordinate=='inverse':
        # Remove exact membership from train and holdout to test beyond noise=0.
        masks=[]
        for rows in batches:
            mask=0
            for r in rows[n//4:]: mask |= r
            masks.append(mask)
        tr_mask,tn_mask=masks[:2]
        nr=tr_mask.bit_count();nu=tn_mask.bit_count()
    features=itertools.chain.from_iterable(itertools.combinations(range(n),d) for d in (1,2,3))
    # Fixed quantization depends only on training, making exact score evaluation easy.
    weighted=((round(65536*((parity(tn,f)&tn_mask).bit_count()/nu-(parity(tr,f)&tr_mask).bit_count()/nr)),f) for f in features)
    selected=heapq.nlargest(max(feature_counts),weighted,key=lambda z:abs(z[0]))
    outputs=[]
    for number in feature_counts:
        chosen=selected[:number]
        real_scores=weighted_scores(hr,count,chosen)
        null_scores=weighted_scores(hn,count,chosen)
        if coordinate=='inverse':
            real_scores=[x for j,x in enumerate(real_scores) if (masks[2]>>j)&1]
            null_scores=[x for j,x in enumerate(null_scores) if (masks[3]>>j)&1]
        out=metrics(real_scores,null_scores)
        out['selected_count']=number
        out['largest_abs_weight']=abs(chosen[0][0])
        out['smallest_abs_weight']=abs(chosen[-1][0])
        out['l1_weight']=sum(abs(w) for w,f in chosen)
        outputs.append(out)
    return {'started_utc':started,'finished_utc':now(),'elapsed_seconds':time.monotonic()-clock,
            'n':n,'k':n//4,'gate_count':n**3,'circuit_seed':seed,'sample_seeds':seeds,
            'mode':mode,'coordinates':coordinate,'count_each':count,'train_count_each':train_count,
            'circuit_sha256':core.fingerprint(gates),'all_degree123_features':sum(math.comb(n,d) for d in (1,2,3)),
            'training_count_real':nr,'training_count_null':nu,'results':outputs,
            'score_validation_cases':validate()}


if __name__=='__main__':
    validate()
    p=argparse.ArgumentParser()
    p.add_argument('--ns',default='48,64,96,128')
    p.add_argument('--count',type=int,default=32768)
    p.add_argument('--train-count',type=int)
    p.add_argument('--seeds',default='173,947,2381')
    p.add_argument('--mode',choices=['target','placebo'],default='target')
    p.add_argument('--coordinates',choices=['raw','inverse'],default='raw')
    p.add_argument('--feature-counts',default='64,256,1024,4096')
    a=p.parse_args()
    for n in map(int,a.ns.split(',')):
        for seed in map(int,a.seeds.split(',')):
            print(json.dumps(run(n,seed,a.count,a.mode,a.coordinates,list(map(int,a.feature_counts.split(','))),a.train_count),sort_keys=True),flush=True)
