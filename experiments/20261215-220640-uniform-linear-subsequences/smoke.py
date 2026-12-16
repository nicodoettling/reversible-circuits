"""Finite efficiency diagnostics with independent seeds. No mixing estimate."""
from fractions import Fraction as F
import json
from pathlib import Path
import random
from positions import BridgeCounts, Certified, light_trial
from check import literal, witnesses, long_host

data=[]
for seed in [71,991,1543]:
    rng=random.Random(seed)
    for n in (4,6,8,12,16):
        m=n
        T=BridgeCounts(n,m)
        for power in (2,3):
            M=n**power*m
            H=long_host(n,M,rng)
            assert literal(n,H)==T.e
            zlist=[]
            mask_hits=0
            cap=3
            for _ in range(12):
                mask,z=light_trial(n,H,T.word(rng),cap,rng)
                if mask is not None:
                    assert len(mask)==m and tuple(sorted(set(mask)))==mask
                    assert literal(n,[H[i] for i in mask])==T.e
                    mask_hits+=1
                zlist.append(round(float(z),9))
            data.append(dict(test='light',n=n,m=m,M=M,seed=seed,cap=cap,
                             success=mask_hits,weights=zlist))
    for n,m,M,b in [(3,4,12,3),(4,4,18,3),(5,4,22,3),(6,6,18,4)]:
        H=BridgeCounts(n,M).word(rng)
        C=Certified(n,H,m,b)
        X=witnesses(n,H,m)
        Y=[C.trial(rng) for _ in range(120)]
        assert all(w is None or w in X for w in Y)
        assert C.sample(rng) in X
        data.append(dict(test='certified',seed=seed,n=n,m=m,M=M,b=b,witnesses=len(X),
                         trial_success=str(F(len(X),C.table.mass)/C.bound),
                         runs=len(Y),hits=sum(x is not None for x in Y)))
    print('done',seed,flush=True)
Path('smoke.json').write_text(json.dumps(data,indent=2)+'\n')
