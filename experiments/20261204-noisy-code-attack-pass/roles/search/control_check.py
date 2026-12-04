"""Independent explicit controls for the attack interface."""
import json
import random
import sys
import time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import core

for n in (24,32,48,64):
    for seed in (17,29,43):
        start=time.perf_counter()
        gates=core.circuit(n,10000+seed)
        rng=random.Random(60000+seed)
        secrets=[rng.randrange(1<<(n//4)) for _ in range(32)]
        encoded=core.evaluate_many(gates,secrets,n)
        inverse=core.evaluate_many(gates,encoded,n,True)
        assert inverse==secrets
        errors=[rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n) for _ in secrets]
        noisy=[x^e for x,e in zip(encoded,errors)]
        inverse_noisy=core.evaluate_many(gates,noisy,n,True)
        assert all((x==s)==(e==0) for x,s,e in zip(inverse_noisy,secrets,errors))
        print(json.dumps(dict(attack='inverse_control',n=n,circuit_seed=10000+seed,
                              seed=60000+seed,samples=32,noiseless_recovered=32,
                              noisy_exact_recovered=sum(x==s for x,s in zip(inverse_noisy,secrets)),
                              zero_error_count=sum(e==0 for e in errors),
                              evaluations=96,seconds=time.perf_counter()-start),sort_keys=True),flush=True)
