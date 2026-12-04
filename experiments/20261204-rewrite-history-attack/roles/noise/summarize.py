"""Summarize saved rows without pooling adaptive reruns as new samples."""
import json
from collections import defaultdict
from pathlib import Path

HERE=Path(__file__).resolve().parent
def read(name):return [json.loads(x) for x in (HERE/name).read_text().splitlines()]

def summarize():
    out={'primary':{},'adaptive_runs':{},'sweeps':{}}
    for n in (4,5):
        initial=f'combined_n{n}_trials'+('512_steps128' if n==4 else '128_steps512')+'.jsonl'
        heldout=f'combined_n{n}_heldout_trials128_steps512.jsonl'
        rows=read(initial)+read(heldout)
        certificates=[c for r in rows for c in r['certificates']]
        out['primary'][str(n)]={'unique_samples':len(rows),'successes':sum(r['success'] for r in rows),
            'heldout_successes':sum(r['success'] for r in read(heldout)),
            'heldout_samples':len(read(heldout)),
            'nonoriginal_accepted_endpoints':sum(not c['is_original'] for c in certificates),
            'min_path':min(c['path_length'] for c in certificates),
            'max_path':max(c['path_length'] for c in certificates),
            'min_endpoint_seconds':min(r['endpoint_seconds'] for r in rows),
            'max_endpoint_seconds':max(r['endpoint_seconds'] for r in rows),
            'min_routing_seconds':min(r['routing_seconds'] for r in rows),
            'max_routing_seconds':max(r['routing_seconds'] for r in rows),
            'input_files':[initial,heldout]}
        sweep=defaultdict(lambda:{'samples':0,'palindrome_successes':0,'free_successes':0,
                                  'sum_palindrome_distance':0,'sum_free_distance':0})
        for r in read(f'sweep_n{n}.jsonl'):
            s=sweep[str(r['t'])];s['samples']+=1;s['palindrome_successes']+=r['palindrome_success']
            s['free_successes']+=r['free_success'];s['sum_palindrome_distance']+=r['palindrome_distance']
            s['sum_free_distance']+=r['free_distance']
        out['sweeps'][str(n)]=sweep
    for file in sorted(HERE.glob('combined_n*.jsonl')):
        rows=read(file.name);out['adaptive_runs'][file.name]={'samples':len(rows),'successes':sum(r['success'] for r in rows)}
    out['notes']='Primary includes distinct seeds0..15 per n; adaptive reruns are not independent samples. Fulltable costs exponential n; successful finite witnesses do not prove asymptotic break.'
    (HERE/'summary.json').write_text(json.dumps(out,indent=2)+'\n')
    return out

if __name__=='__main__':print(json.dumps(summarize()['primary'],indent=2))
