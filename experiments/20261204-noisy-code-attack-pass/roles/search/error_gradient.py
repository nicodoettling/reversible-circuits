"""Check whether inverse-padding gradients identify actual error positions."""
import argparse
import json
import random
import sys
import time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import core

p=argparse.ArgumentParser()
p.add_argument('--n',type=int,nargs='+',default=[48,64])
p.add_argument('--seeds',type=int,nargs='+',default=[71,89,101])
p.add_argument('--samples',type=int,default=128)
a=p.parse_args()
for n in a.n:
    k=n//4
    for seed in a.seeds:
        start=time.perf_counter()
        rng=random.Random(30000+seed)
        gates=core.circuit(n,10000+seed)
        samples=a.samples
        secrets=[rng.randrange(1<<k) for _ in range(samples)]
        code=core.evaluate_many(gates,secrets,n)
        errors=[rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n) for _ in secrets]
        ys=[x^e for x,e in zip(code,errors)]
        values=[z for y in ys for z in [y]+[y^(1<<i) for i in range(n)]]
        inverse=core.evaluate_many(gates,values,n,True)
        records=[]
        for j,e in enumerate(errors):
            base=(inverse[j*(n+1)]>>k).bit_count()
            delta=[(inverse[j*(n+1)+i+1]>>k).bit_count()-base for i in range(n)]
            good=[d for i,d in enumerate(delta) if e>>i&1]
            bad=[d for i,d in enumerate(delta) if not(e>>i&1)]
            minimum=min(delta)
            selected=rng.choice([i for i,d in enumerate(delta) if d==minimum])
            records.append(dict(error_weight=e.bit_count(),base=base,
                                true_delta_mean=sum(good)/len(good) if good else None,
                                false_delta_mean=sum(bad)/len(bad) if bad else None,
                                chosen_is_actual_error=bool(e>>selected&1),
                                chance=e.bit_count()/n))
        print(json.dumps(dict(attack='error_gradient',n=n,circuit_seed=10000+seed,
                              seed=30000+seed,samples=samples,evaluations=len(values)+samples,
                              seconds=time.perf_counter()-start,records=records),sort_keys=True),flush=True)
