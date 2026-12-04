"""Error-space inverse-padding greedy search and matched-weight controls."""
import argparse
import itertools
import json
import math
import random
import sys
import time
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import core


def noise(rng,n):
    return rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n)


def masks(rng,n,w,count):
    total=math.comb(n,w)
    assert count<=total
    if count==total:
        return [sum(1<<j for j in c) for c in itertools.combinations(range(n),w)]
    out=set()
    while len(out)<count:
        out.add(sum(1<<j for j in rng.sample(range(n),w)))
    return sorted(out)


def run(n,cseed,seed,mode,samples=12,restarts=8,penalty=1,max_rounds=16):
    start=time.perf_counter()
    k=n//4
    rng=random.Random(seed)
    gates=core.circuit(n,cseed,n if mode=='shallow' else None) if mode!='identity' else []
    if mode=='linear': gates=[(t,c[:1]) for t,c in gates]
    secrets=[rng.randrange(1<<k) for _ in range(samples)]
    words=core.evaluate_many(gates,secrets,n)
    actual=[noise(rng,n) for _ in secrets]
    ys=[w^e for w,e in zip(words,actual)]+[rng.getrandbits(n) for _ in secrets]
    states=[[0]+[noise(rng,n) for _ in range(restarts-1)] for _ in ys]
    active=[[True]*restarts for _ in ys]
    queried=[set() for _ in ys]
    best=[(n+1,n+1,None,None) for _ in ys]
    hits=[{} for _ in ys]
    evaluations=samples
    for r in range(max_rounds):
        values,groups=[],[]
        for j in range(len(ys)):
            for q in range(restarts):
                if active[j][q]:
                    e=states[j][q]
                    candidates=[e]+[e^(1<<i) for i in range(n)]
                    groups.append((j,q,len(values),candidates))
                    values.extend(ys[j]^z for z in candidates)
                    queried[j].update(candidates)
        if not values: break
        out=core.evaluate_many(gates,values,n,True)
        evaluations+=len(values)
        for j,q,offset,group in groups:
            costs=[]
            for i,e in enumerate(group):
                x=out[offset+i]
                violation=(x>>k).bit_count()
                score=2*violation+penalty*e.bit_count()
                costs.append(score)
                candidate=(score,violation,e,x)
                if candidate[:2]<best[j][:2]: best[j]=candidate
                if violation==0: hits[j][e]=x
            choice=costs.index(min(costs))
            if choice==0: active[j][q]=False
            else: states[j][q]=group[choice]
    values,groups=[],[]
    histograms=[]
    for j in range(len(ys)):
        hist=Counter(e.bit_count() for e in queried[j])
        histograms.append(dict(hist))
        group=[]
        for w,count in sorted(hist.items()): group.extend(masks(rng,n,w,count))
        groups.append((j,len(values),group))
        values.extend(ys[j]^e for e in group)
    out=core.evaluate_many(gates,values,n,True)
    evaluations+=len(values)
    records=[]
    for j,offset,group in groups:
        random_hits={e:out[offset+i] for i,e in enumerate(group) if out[offset+i]>>k==0}
        selected=min(hits[j],key=lambda e:(e.bit_count(),e)) if hits[j] else None
        random_selected=min(random_hits,key=lambda e:(e.bit_count(),e)) if random_hits else None
        random_best=min((2*(out[offset+i]>>k).bit_count()+penalty*e.bit_count(),
                         (out[offset+i]>>k).bit_count()) for i,e in enumerate(group))
        records.append(dict(world='real' if j<samples else 'uniform',
                            actual_error_weight=actual[j].bit_count() if j<samples else None,
                            distinct_queries=len(queried[j]),query_weight_histogram=histograms[j],
                            min_score=best[j][0],min_violation=best[j][1],
                            min_error_weight_hit=min(map(int.bit_count,hits[j])) if hits[j] else None,
                            truth_found=actual[j] in hits[j] if j<samples else None,
                            recovered=actual[j]==selected if j<samples else None,
                            true_error_queried=actual[j] in queried[j] if j<samples else None,
                            random_truth_found=actual[j] in random_hits if j<samples else None,
                            random_recovered=actual[j]==random_selected if j<samples else None,
                            random_min_score=random_best[0],random_min_violation=random_best[1],
                            random_min_error_weight_hit=min(map(int.bit_count,random_hits)) if random_hits else None))
    print(json.dumps(dict(attack='error_greedy',n=n,k=k,circuit_seed=cseed,seed=seed,
                          mode=mode,samples_per_world=samples,restarts=restarts,penalty=penalty,
                          max_rounds=max_rounds,gate_count=len(gates),fingerprint=core.fingerprint(gates),
                          evaluations=evaluations,seconds=time.perf_counter()-start,records=records),
                     sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--n',type=int,nargs='+',default=[24,32,48,64])
    p.add_argument('--seeds',type=int,nargs='+',default=[17,29,43])
    p.add_argument('--samples',type=int,default=12)
    p.add_argument('--restarts',type=int,default=8)
    p.add_argument('--penalty',type=int,default=1)
    p.add_argument('--max-rounds',type=int,default=16)
    p.add_argument('--mode',choices=['deep','identity','shallow','linear'],default='deep')
    a=p.parse_args()
    for n in a.n:
        for s in a.seeds: run(n,10000+s,30000+s,a.mode,a.samples,a.restarts,a.penalty,a.max_rounds)
