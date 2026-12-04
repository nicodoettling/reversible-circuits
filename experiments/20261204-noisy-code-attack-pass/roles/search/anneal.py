"""Secret Metropolis/annealing, with same-budget random-query comparison."""
import argparse
import json
import math
import random
import sys
import time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import core


def run(n,seed,samples,chains,steps):
    start=time.perf_counter()
    k=n//4
    cseed=10000+seed
    rng=random.Random(50000+seed)
    gates=core.circuit(n,cseed)
    secrets=[rng.randrange(1<<k) for _ in range(samples)]
    code=core.evaluate_many(gates,secrets,n)
    errors=[rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n) for _ in secrets]
    ys=[x^e for x,e in zip(code,errors)]+[rng.getrandbits(n) for _ in secrets]
    inverse=core.evaluate_many(gates,ys,n,True)
    starts=[[inverse[j]&((1<<k)-1)]+[rng.randrange(1<<k) for _ in range(chains-1)] for j in range(len(ys))]
    states=[x for group in starts for x in group]
    out=core.evaluate_many(gates,states,n)
    costs=[(v^ys[i//chains]).bit_count() for i,v in enumerate(out)]
    best=[(n+1,None) for _ in ys]
    visited=[set(group) for group in starts]
    acceptance=0
    for i,cost in enumerate(costs):
        j=i//chains
        if cost<best[j][0]: best[j]=(cost,states[i])
    for step in range(steps):
        proposal=[s^(1<<rng.randrange(k)) for s in states]
        out=core.evaluate_many(gates,proposal,n)
        beta=math.log(15)*(step%64)/63
        for i,v in enumerate(out):
            j=i//chains
            visited[j].add(proposal[i])
            cost=(v^ys[j]).bit_count()
            if cost<best[j][0]:best[j]=(cost,proposal[i])
            if cost<=costs[i] or rng.random()<math.exp(-beta*(cost-costs[i])):
                states[i],costs[i]=proposal[i],cost
                acceptance+=1
    values,groups=[],[]
    for j in range(len(ys)):
        chosen=set(starts[j])
        while len(chosen)<len(visited[j]):chosen.add(rng.randrange(1<<k))
        group=sorted(chosen)
        groups.append((j,len(values),group))
        values.extend(group)
    out=core.evaluate_many(gates,values,n)
    records=[]
    for j,offset,group in groups:
        rc=[(out[offset+i]^ys[j]).bit_count() for i in range(len(group))]
        at=rc.index(min(rc))
        records.append(dict(world='real' if j<samples else 'uniform',
                            error_weight=errors[j].bit_count() if j<samples else None,
                            best_cost=best[j][0],recovered=best[j][1]==secrets[j] if j<samples else None,
                            random_best_cost=rc[at],random_recovered=group[at]==secrets[j] if j<samples else None,
                            distinct_queries=len(group),coverage=len(group)/(1<<k),
                            inverse_seed=starts[j][0],inverse_recovered=starts[j][0]==secrets[j] if j<samples else None))
    print(json.dumps(dict(attack='anneal',n=n,k=k,circuit_seed=cseed,seed=50000+seed,
                          samples_per_world=samples,chains=chains,steps=steps,
                          beta_schedule='64-step repeated linear ramp 0 to log(15)',
                          initial_inverse_seed=True,acceptance=acceptance,
                          evaluations=samples+len(ys)+len(states)*(steps+1)+len(values),
                          seconds=time.perf_counter()-start,records=records,
                          fingerprint=core.fingerprint(gates)),sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--n',type=int,nargs='+',default=[48,64])
    p.add_argument('--seeds',type=int,nargs='+',default=[137,149])
    p.add_argument('--samples',type=int,default=32)
    p.add_argument('--chains',type=int,default=8)
    p.add_argument('--steps',type=int,default=256)
    a=p.parse_args()
    for n in a.n:
        for s in a.seeds:run(n,s,a.samples,a.chains,a.steps)
