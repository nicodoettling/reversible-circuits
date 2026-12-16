"""Verify continuation counts by enumerating every labeled identity prefix."""
from collections import Counter
import json
from pathlib import Path
import random

from positions import ShortSource,BridgeCounts,exact,typical,support_ceiling
from check import literal,words,long_host

rows=[]
for n,m in [(2,2),(3,4),(4,4),(4,6),(5,6)]:
    ref=words(n,m)
    by_size=Counter(len(set(x for e in w for x in e)) for w in ref)
    source=ShortSource(n,m)
    for v in source.vs:
        from math import comb
        assert by_size[v]==comb(n,v)*source.full_count(tuple(range(v)),v,m)
        assert by_size[v]<=support_ceiling(n,m,v)
    full=[w for w in ref if len(set(x for e in w for x in e))==n]
    counts=Counter(w[:i] for w in full for i in range(m+1))
    seen=0
    for w,c in counts.items():
        p=literal(n,w)
        unused=n-len(set(x for e in w for x in e))
        assert source.full_count(p,unused,m-len(w))==c
        if len(w)<m:
            for t in source.tables[n].abc:
                child=w+(t,)
                u=n-len(set(x for e in child for x in e))
                assert source.full_count(literal(n,child),u,m-len(child))==counts[child]
                seen+=1
    rows.append(dict(test='support',n=n,m=m,counts=dict(by_size),prefixes=len(counts),children=seen))
for seed in (71,991,1543):
    rng=random.Random(seed)
    for n in (4,6,8,12):
        m=n
        src=ShortSource(n,m)
        T=BridgeCounts(n,m)
        assert sum(src.uppers)==T.mass
        for _ in range(10):
            w=src.word(rng)
            assert len(w)==m and literal(n,w)==T.e
        for power in (2,3):
            M=m*n**power
            H=long_host(n,M,rng)
            assert literal(n,H)==T.e
            mask=typical(n,H,m,rng)
            if mask is not None:
                assert len(mask)==m and tuple(sorted(set(mask)))==mask
                assert literal(n,[H[i] for i in mask])==T.e
            rows.append(dict(test='typical',n=n,m=m,M=M,seed=seed,mask=mask))
print(len(rows),sum(x.get('mask') is not None for x in rows))
Path('support.json').write_text(json.dumps(rows,indent=2)+'\n')
