"""End-to-end diagnostics. Seeded observations measure no asymptotic rate."""
import json
import random
from pathlib import Path
from sampler import Schedule, threshold, trial, bridge, extract, extract_with_sampler, race_coin
from check import literal

rows=[]
for seed in (71,991,1543):
    rng = random.Random(seed)
    for n in (3,4,8,16):
        s = Schedule.standard(n)
        e = tuple(range(n))
        g = e if seed != 991 else (1,0)+e[2:]
        m = threshold(n)+int(e != g)
        count = 0
        while True:
            count += 1
            w = trial(s,m,g,rng)
            if w is not None:
                break
        assert literal(n,w) == g and len(w) == m
        rows.append(dict(test='trial',seed=seed,n=n,m=m,endpoint=g,attempts=count))
    # Generate independent uniform hosts, discarding each on failure.
    n=3
    e=tuple(range(n))
    m=threshold(n)+10
    M=m+2*3*threshold(n)
    hosts=0
    while True:
        hosts += 1
        host = bridge(n,M,e,rng)
        assert literal(n,host)==e
        ids = extract(n,host,m,rng)
        if ids is not None:
            break
    assert len(ids)==m and tuple(sorted(set(ids)))==ids and ids[:10]==tuple(range(10))
    assert literal(n,tuple(host[i] for i in ids))==e
    rows.append(dict(test='literal_extraction',seed=seed,n=n,m=m,M=M,hosts=hosts,
                     kept_prefix=10,last_index=ids[-1]))
    # Exercise the large-degree ratio algorithm with synthetic rational coins,
    # including the worst admissible ratio. The proof uses the walk identity.
    for top,bottom in ((1,3),(2,2),(3,1)):
        hits=sum(race_coin(lambda:rng.randrange(4)<top,lambda:rng.randrange(4)<bottom,rng)
                 for _ in range(250))
        rows.append(dict(test='coin_smoke',seed=seed,top=top,bottom=bottom,
                         trials=250,hits=hits))
    m = 4
    M = 6*m+threshold(n)
    hits = 0
    while True:
        hits += 1
        host = bridge(n,M,e,rng)
        ids = extract_with_sampler(n,host,m,lambda:bridge(n,m,e,rng),rng)
        if ids is not None:
            break
    assert len(ids)==m and tuple(sorted(set(ids)))==ids
    assert literal(n,tuple(host[i] for i in ids))==e
    rows.append(dict(test='short_with_sampler',seed=seed,n=n,m=m,M=M,hosts=hits))
    print(seed, rows[-9:], flush=True)
Path('smoke.json').write_text(json.dumps(rows,indent=2)+'\n')
