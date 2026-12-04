#!/usr/bin/env python3
"""Inverse-constraint weight over a Hamming-radius-one observed neighborhood."""
import argparse
import json
import math
from pathlib import Path
import random
import sys
import time

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import core
from statistical_attacks import now


def bit_weights(rows,count):
    planes=[]
    for r in rows:
        carry=r;j=0
        while carry:
            if j==len(planes):planes.append(carry);break
            old=planes[j];planes[j]^=carry;carry&=old;j+=1
    return core.unpack(planes,count)


def stats(gates,rows,n,count):
    mask=(1<<count)-1
    repeat=sum(1<<(j*count) for j in range(n+1))
    lifted=[r*repeat ^ (mask<<((i+1)*count)) for i,r in enumerate(rows)]
    inv=core.evaluate_rows(gates,lifted,count*(n+1),reverse=True)
    weights=bit_weights(inv[n//4:],count*(n+1))
    minima=[min(weights[j*count+i] for j in range(n+1)) for i in range(count)]
    hist=[0]*(n-n//4+1)
    for x in minima:hist[x]+=1
    return {'histogram':hist,'zero_count':hist[0],
            'mean':sum(minima)/count,'nonzero_count':count-hist[0],
            'nonzero_mean':sum(minima)/(count-hist[0])}


def validate():
    rng=random.Random(137713)
    cases=0
    for n in (3,5,8):
        gates=core.circuit(n,137713+n)
        values=[rng.getrandbits(n) for _ in range(19)]
        fast=stats(gates,core.pack(values,n),n,len(values))
        slow=[min((core.evaluate(gates,x^(0 if j==0 else 1<<(j-1)),reverse=True)>>(n//4)).bit_count() for j in range(n+1)) for x in values]
        hist=[slow.count(i) for i in range(n-n//4+1)]
        assert hist==fast['histogram']
        cases+=len(values)
    return cases


def run(n,seed,count):
    start=time.monotonic();started=now()
    gates=core.circuit(n,seed)
    seeds=[120000000+n*10000+seed*100+i for i in range(2)]
    worlds=[stats(gates,core.challenge_rows(gates,n,count,s,real=(j==0)),n,count) for j,s in enumerate(seeds)]
    cr=cu=ks=0
    for x,y in zip(worlds[0]['histogram'][1:],worlds[1]['histogram'][1:]):
        cr+=x/worlds[0]['nonzero_count'];cu+=y/worlds[1]['nonzero_count']
        ks=max(ks,abs(cr-cu))
    radius=sum(math.sqrt(math.log(4*1024/.05)/(2*w['nonzero_count'])) for w in worlds)
    return {'started_utc':started,'finished_utc':now(),'elapsed_seconds':time.monotonic()-start,
            'n':n,'k':n//4,'gate_count':n**3,'count_each':count,
            'circuit_seed':seed,'sample_seeds':seeds,'circuit_sha256':core.fingerprint(gates),
            'real':worlds[0],'null':worlds[1],
            'known_noise_weight_le_one_mass':(15/16)**n*(1+n/15),
            'conditional_nonzero_two_sample_ks':ks,
            'simultaneous_95_dkw_difference_radius':radius,
            'reject_equal_conditional_distributions':ks>radius}


if __name__=='__main__':
    validate()
    p=argparse.ArgumentParser();p.add_argument('--ns',default='64,96,128')
    p.add_argument('--count',type=int,default=2048);p.add_argument('--seeds',default='173,947,2381')
    a=p.parse_args()
    for n in map(int,a.ns.split(',')):
        for seed in map(int,a.seeds.split(',')):
            print(json.dumps(run(n,seed,a.count),sort_keys=True),flush=True)
