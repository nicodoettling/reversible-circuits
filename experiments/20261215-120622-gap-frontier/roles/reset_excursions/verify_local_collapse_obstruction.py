#!/usr/bin/env python3
"""Verify the S5 local-collapse certificate and test hybrid root existence."""
import itertools
import json
import random
from pathlib import Path
from verify_reset_middle import mul, swap, dist, ordinary, fallback

base = Path(__file__).parent
certificate = json.loads((base/'local_collapse_search.json').read_text())
n = 5
ps = list(itertools.permutations(range(n)))
ix = {p:i for i,p in enumerate(ps)}
even = [i for i,p in enumerate(ps) if dist(p)%2==0]
ident = tuple(range(n))
ref = ident
actual_history = []
for s in certificate['history']:
    a = tuple(s['a'])
    if s['kind'] == 'ordinary':
        actual_history.append(dict(i=ref[s['label']], j=s['target'], eta=s['eta']))
    else:
        actual_history.append(dict(i=ref[s['j']], j=s['j'], eta=s['a']))
    ref = mul(ref,a)
assert ref == ident

def original(p, s):
    i,j,eta=s['i'],s['j'],tuple(s['eta'])
    x=p.index(i)
    return mul(p, eta if x==j else swap(n,x,j))

hmap=[]
counts={}
for q in ps:
    out=q
    for s in actual_history:
        out=original(out,s)
    hmap.append(ix[out])
    if dist(q)%2==0:
        key=f'{dist(q)}->{dist(out)}'
        counts[key]=counts.get(key,0)+1
        if dist(q)<=2:
            assert out==ident
assert hmap[ix[tuple(certificate['witness'])]] != ix[ident]

trans=[swap(n,*e) for e in itertools.combinations(range(n),2)]
maps=[]
for i in range(n):
    for j in range(n):
        for eta in trans:
            s=dict(i=i,j=j,eta=eta)
            maps.append(([ix[original(p,s)] for p in ps],s))
found=None
for f,fs in maps:
    for g,gs in maps:
        if not any(hmap[g[f[x]]]==x for x in even):
            found=[fs,gs]
            break
    if found:
        break
if found is None:
    rng=random.Random(104729)
    for trial in range(50000):
        length=(4,6,8,10)[trial%4]
        state=list(range(len(ps)))
        hist=[]
        for _ in range(length):
            mp,s=rng.choice(maps)
            state=[mp[x] for x in state]
            hist.append(s)
        if not any(hmap[state[x]]==x for x in even):
            found=hist
            break
if found is not None:
    def no_fixed(hist):
        state=list(range(len(ps)))
        for ins in hist:
            mp=[ix[original(p,ins)] for p in ps]
            state=[mp[x] for x in state]
        return not any(hmap[state[x]]==x for x in even)
    changed=True
    while changed:
        changed=False
        for i,j in itertools.combinations(range(len(found)),2):
            shorter=[s for k,s in enumerate(found) if k not in (i,j)]
            if no_fixed(shorter):
                found=shorter
                changed=True
                break
    assert no_fixed(found)
result=dict(N=n,local_collapse_verified=True,initial_final_distance_counts=counts,
            reference_word_closed=True,actual_local_collapse_instructions=actual_history,
            no_fixed_root_prefix=found,
            conclusion='Local radius-two collapse does not imply full collapse; ' +
            ('an explicit even-length prefix also removes every even fixed root.' if found else
             'no tested prefix obstruction found.'))
(base/'local_collapse_obstruction_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
