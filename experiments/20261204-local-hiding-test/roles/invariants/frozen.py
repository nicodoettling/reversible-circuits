"""Compact frozen-pair certificate and bounded square-padding connectivity test."""
from collections import deque
import hashlib
import importlib.util
import json
from pathlib import Path
import platform
import subprocess
import time

CORE = Path(__file__).resolve().parents[3] / '20261204-rewrite-history-attack/roles/routing/core.py'
spec = importlib.util.spec_from_file_location('nct_core', CORE)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def neighbors(c, w, cache):
    for r in range(2,min(len(w),5)+1):
        for i in range(len(w)-r+1):
            b=w[i:i+r]
            key=(r,c.evaluate(b))
            if key not in cache:
                options,total=c.fiber_options(b)
                cache[key]=[x+y for left,right,_ in options for x in left for y in right]
                assert len(cache[key]) == total
            for b2 in cache[key]:
                if b2 != b:
                    yield w[:i]+b2+w[i+r:]


def bidir(c,a,b,cap=100000):
    cache={}
    seen=[{a:None},{b:None}]
    frontier=[{a},{b}]
    layers=0
    start=time.monotonic()
    while frontier[0] and frontier[1] and sum(map(len,seen)) < cap:
        side=int(len(frontier[1]) < len(frontier[0]))
        new=set()
        for w in frontier[side]:
            for v in neighbors(c,w,cache):
                if v in seen[side]:
                    continue
                seen[side][v]=w
                if v in seen[1-side]:
                    paths=[]
                    for d in (0,1):
                        path=[]
                        x=v
                        while x is not None:
                            path.append(x)
                            x=seen[d][x]
                        paths.append(path)
                    path=paths[0][::-1]+paths[1][1:]
                    assert path[0] == a and path[-1] == b
                    return {'status':'connected','states':sum(map(len,seen)),
                            'path':path,'path_updates':len(path)-1,
                            'elapsed_seconds':time.monotonic()-start}
                new.add(v)
                if sum(map(len,seen)) >= cap:
                    return {'status':'cap_reached','states':sum(map(len,seen)),
                            'elapsed_seconds':time.monotonic()-start}
        frontier[side]=new
        layers+=1
    return {'status':'disconnected' if not all(frontier) else 'cap_reached',
            'states':sum(map(len,seen)),'elapsed_seconds':time.monotonic()-start}


def main():
    here=Path(__file__).resolve().parent
    raw=json.loads((here/'components-n3-m6.json').read_text())
    pair=raw['smallest_disconnected_witnesses'][0]['components']
    original=raw['alphabet']
    words=[[(t,tuple(cs)) for t,cs in (original[g] for g in p['word'])] for p in pair]
    rows=[]
    for n in (3,4,5):
        c=mod.Core(n)
        mapping={g:i for i,g in enumerate(c.alphabet)}
        a,b=[tuple(mapping[g] for g in w) for w in words]
        assert c.evaluate(a) == c.evaluate(b)
        windows=[]
        for wi,w in enumerate((a,b)):
            for r in range(2,6):
                for i in range(len(w)-r+1):
                    opts,total=c.fiber_options(w[i:i+r])
                    windows.append({'word':wi,'r':r,'i':i,'fiber_size':total})
        row={'n':n,'words':[a,b],'gate_words':words,'equal_endpoint':True,
             'frozen':all(x['fiber_size']==1 for x in windows),'window_fibers':windows}
        if n==3:
            # Same square pad to each: this is a finite Pad test, not all Pad.
            row['padding2']=bidir(c,a+(0,0),b+(0,0))
            if row['padding2']['status']=='connected':
                # Append same extra square to each certified intermediate state.
                path=[list(w)+[0,0] for w in row['padding2']['path']]
                row['padding4']={'status':'connected_by_embedded_path','path':path,
                                 'path_updates':len(path)-1}
        rows.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ('gate_words','window_fibers')}),flush=True)
    path=Path(__file__).resolve()
    result={'rows':rows,'metadata':{'repository_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
        'python':platform.python_version(),'dependencies':'stdlib only','seed':'none; deterministic bounded enumeration',
        'script_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'core_sha256':hashlib.sha256(CORE.read_bytes()).hexdigest(),
        'command':'python3 -B experiments/20261204-local-hiding-test/roles/invariants/frozen.py'}}
    (here/'frozen-results.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__ == '__main__':
    main()
