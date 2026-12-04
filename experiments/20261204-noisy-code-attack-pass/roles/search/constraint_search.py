"""Finite factor-graph local search, not an external SAT solver.

Each gate gets a fresh target-bit variable and one exact truth constraint.
Input padding is pinned. Output mismatch is a soft violation. This explores
inconsistent intermediate assignments, unlike whole-secret gradient search.
"""
import argparse
import json
import random
import sys
import time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import core


def compile_graph(gates,n):
    current=list(range(n))
    constraints=[]
    for target,controls in gates:
        new=n+len(constraints)
        constraints.append((current[target],new)+tuple(current[c] for c in controls))
        current[target]=new
    adjacent=[[] for _ in range(n+len(gates))]
    for j,c in enumerate(constraints):
        for v in c: adjacent[v].append(j)
    for i,v in enumerate(current): adjacent[v].append(len(gates)+i)
    return constraints,current,adjacent


def attempt(gates,n,graph,y,seed,steps,randomness,initialization='forward',rounding=True):
    rng=random.Random(seed)
    k=n//4
    constraints,outputs,adjacent=graph
    L=len(gates)
    initial_input=core.evaluate(gates,y,True) if initialization=='reverse' else rng.randrange(1<<k)
    secret=initial_input&((1<<k)-1)
    values=[(initial_input>>i)&1 for i in range(n)]
    for old,new,*controls in constraints:
        values.append(values[old] ^ int(all(values[c] for c in controls)))
    for i in range(k,n): values[i]=0
    def violates(j):
        if j>=L:
            i=j-L
            return values[outputs[i]] ^ ((y>>i)&1)
        c=constraints[j]
        return values[c[0]] ^ values[c[1]] ^ int(all(values[v] for v in c[2:]))
    bad=[]
    positions={}
    for j in range(L+n):
        if violates(j): positions[j]=len(bad);bad.append(j)
    hard_bad=sum(j<L for j in bad)
    initial_cost=len(bad)
    best_cost=initial_cost
    best_feasible_cost=(core.evaluate(gates,secret)^y).bit_count()
    best_secret=secret
    feasible_visits=int(hard_bad==0)
    round_candidates={secret}
    round_period=max(1,steps//64)
    improvements=[]
    executed=0
    for step in range(steps):
        if not bad: break
        j=bad[rng.randrange(len(bad))]
        variables=constraints[j] if j<L else (outputs[j-L],)
        variables=[v for v in variables if v<k or v>=n]
        if not variables: continue
        if rng.random()<randomness:
            chosen=rng.choice(variables)
        else:
            deltas=[]
            for v in variables:
                before=sum(q in positions for q in adjacent[v])
                values[v]^=1
                after=sum(violates(q) for q in adjacent[v])
                values[v]^=1
                deltas.append(after-before)
            minimum=min(deltas)
            chosen=rng.choice([v for v,d in zip(variables,deltas) if d==minimum])
        values[chosen]^=1
        for q in adjacent[chosen]:
            old=q in positions
            new=bool(violates(q))
            if old==new: continue
            if q<L: hard_bad += 1 if new else -1
            if new:
                positions[q]=len(bad);bad.append(q)
            else:
                at=positions.pop(q)
                last=bad.pop()
                if at<len(bad): bad[at]=last;positions[last]=at
        executed+=1
        if step%round_period==0:
            round_candidates.add(sum(values[i]<<i for i in range(k)))
        if len(bad)<best_cost:
            best_cost=len(bad)
            improvements.append((step,best_cost,hard_bad))
        if hard_bad==0:
            feasible_visits+=1
            if len(bad)<best_feasible_cost:
                best_feasible_cost=len(bad)
                best_secret=sum(values[i]<<i for i in range(k))
    round_candidates.add(sum(values[i]<<i for i in range(k)))
    candidate_list=sorted(round_candidates)
    round_outputs=core.evaluate_many(gates,candidate_list,n)
    round_costs=[(x^y).bit_count() for x in round_outputs]
    at=round_costs.index(min(round_costs))
    if rounding and round_costs[at]<best_feasible_cost:
        best_feasible_cost=round_costs[at]
        best_secret=candidate_list[at]
    # Explicit independent certificate check; no inconsistent assignment counts.
    assert (core.evaluate(gates,best_secret)^y).bit_count()==best_feasible_cost
    assert hard_bad==sum(violates(j) for j in range(L))
    assert all(values[i]==0 for i in range(k,n))
    return dict(initial_cost=initial_cost,best_constraint_cost=best_cost,
                best_feasible_cost=best_feasible_cost,best_secret=best_secret,
                final_gate_violations=hard_bad,feasible_visits=feasible_visits,
                executed_flips=executed,improvements=improvements,
                rounding_candidates=len(candidate_list),initialization=initialization,
                rounding_enabled=rounding)


def run(n,cseed,seed,mode,samples,steps_factor,restarts,randomness,initialization,rounding):
    start=time.perf_counter()
    rng=random.Random(seed)
    gates=core.circuit(n,cseed,n if mode=='shallow' else None) if mode!='identity' else []
    graph=compile_graph(gates,n)
    secrets=[rng.randrange(1<<(n//4)) for _ in range(samples)]
    outputs=core.evaluate_many(gates,secrets,n)
    errors=[rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n) for _ in secrets]
    ys=[x^e for x,e in zip(outputs,errors)]+[rng.getrandbits(n) for _ in secrets]
    steps=max(1000,int(steps_factor*max(1,len(gates))))
    records=[]
    for j,y in enumerate(ys):
        results=[attempt(gates,n,graph,y,seed+100000*(j+1)+r,steps,randomness,initialization,rounding) for r in range(restarts)]
        selected=min(results,key=lambda x:(x['best_feasible_cost'],x['best_secret']))
        record=dict(world='real' if j<samples else 'uniform',
                    error_weight=errors[j].bit_count() if j<samples else None,
                    recovered=selected['best_secret']==secrets[j] if j<samples else None,
                    best_feasible_cost=selected['best_feasible_cost'],runs=results)
        records.append(record)
        print(json.dumps(dict(attack='constraint_search_progress',n=n,circuit_seed=cseed,
                              seed=seed,mode=mode,challenge=j,record=record,
                              elapsed=time.perf_counter()-start),sort_keys=True),flush=True)
    print(json.dumps(dict(attack='constraint_search',n=n,k=n//4,circuit_seed=cseed,
                          seed=seed,mode=mode,samples_per_world=samples,restarts=restarts,
                          steps_per_restart=steps,gate_count=len(gates),variables=n+len(gates),
                          randomness=randomness,fingerprint=core.fingerprint(gates),records=records,
                          initialization=initialization,
                          rounding_enabled=rounding,
                          seconds=time.perf_counter()-start),sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--n',type=int,nargs='+',default=[24,32,48,64])
    p.add_argument('--seeds',type=int,nargs='+',default=[17])
    p.add_argument('--samples',type=int,default=2)
    p.add_argument('--steps-factor',type=float,default=2)
    p.add_argument('--restarts',type=int,default=2)
    p.add_argument('--randomness',type=float,default=.3)
    p.add_argument('--mode',choices=['deep','identity','shallow'],default='deep')
    p.add_argument('--initialization',choices=['forward','reverse'],default='forward')
    p.add_argument('--no-rounding',action='store_true')
    a=p.parse_args()
    for n in a.n:
        for s in a.seeds:run(n,10000+s,40000+s,a.mode,a.samples,a.steps_factor,a.restarts,a.randomness,a.initialization,not a.no_rounding)
