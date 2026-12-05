"""Exact endpoint-fiber connectivity; enumerates every local kernel edge."""
import argparse
from array import array
from collections import defaultdict, Counter
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import platform
import subprocess
import time

CORE = Path(__file__).resolve().parents[3] / '20261204-rewrite-history-attack/roles/routing/core.py'
spec = importlib.util.spec_from_file_location('nct_core', CORE)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def run(n, m):
    start = time.monotonic()
    c = mod.Core(n)
    d = c.d
    powers = [d**i for i in range(m+1)]
    count = powers[m]
    parent = array('I', range(count))
    size = array('I', [1]) * count
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a,b):
        a,b = find(a),find(b)
        if a == b:
            return
        if size[a] < size[b]:
            a,b = b,a
        parent[b] = a
        size[a] += size[b]
    checks = 0
    for r in range(2, min(m,5)+1):
        fibers = defaultdict(list)
        for code,w in enumerate(itertools.product(range(d),repeat=r)):
            fibers[c.evaluate(w)].append(code)
        groups = [v for v in fibers.values() if len(v)>1]
        for i in range(m-r+1):
            tail = m-i-r
            for prefix in range(powers[i]):
                shift = prefix * powers[m-i]
                for suffix in range(powers[tail]):
                    offset = shift+suffix
                    for group in groups:
                        first = offset+group[0]*powers[tail]
                        for b in group[1:]:
                            union(first,offset+b*powers[tail])
                            checks += 1
    endpoint_components = defaultdict(set)
    component_endpoint = {}
    for code,w in enumerate(itertools.product(range(d),repeat=m)):
        p = c.evaluate(w)
        root = find(code)
        endpoint_components[p].add(root)
        if root in component_endpoint:
            assert component_endpoint[root] == p
        else:
            component_endpoint[root] = p
    def decode(code):
        word=[]
        for power in reversed(powers[:m]):
            digit,code=divmod(code,power)
            word.append(digit)
        return word
    disconnected = [(sum(size[root] for root in roots),p,roots)
                    for p,roots in endpoint_components.items() if len(roots)>1]
    disconnected.sort(key=lambda t:(t[0],t[1]))
    witnesses=[{'endpoint':list(p),'fiber_size':total,
                'components':[{'size':size[root],'word':decode(root)} for root in sorted(roots)]}
               for total,p,roots in disconnected[:5]]
    return {'n':n,'m':m,'alphabet_size':d,'alphabet':c.alphabet,
            'smallest_disconnected_witnesses':witnesses,
            'identity_components':[{'size':size[root],'word':decode(root)}
                for root in sorted(endpoint_components.get(c.identity,()))],
            'component_size_histogram':dict(Counter(size[root] for root in component_endpoint)),'words':count,'union_attempts':checks,
            'endpoints':len(endpoint_components),'components':len(component_endpoint),
            'component_count_histogram':dict(Counter(len(v) for v in endpoint_components.values())),
            'all_fibers_connected':all(len(v)==1 for v in endpoint_components.values()),
            'elapsed_seconds':time.monotonic()-start}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--n',type=int,required=True)
    ap.add_argument('--m',type=int,required=True)
    args=ap.parse_args()
    result=run(args.n,args.m)
    path=Path(__file__).resolve()
    result['metadata']={'repository_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
        'python':platform.python_version(),'dependencies':'stdlib only','seed':'none; exhaustive deterministic',
        'script_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
        'core_sha256':hashlib.sha256(CORE.read_bytes()).hexdigest(),
        'command':f'python3 -B {path.relative_to(Path.cwd())} --n {args.n} --m {args.m}'}
    (path.parent/f'components-n{args.n}-m{args.m}.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))

if __name__ == '__main__':
    main()
