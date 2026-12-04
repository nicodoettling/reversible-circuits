"""Summarize fixed attack outputs without selecting a threshold on holdout."""
import json
import math
from collections import defaultdict
from pathlib import Path

root=Path(__file__).resolve().parent
selected=['greedy_deep.jsonl','greedy_holdout.jsonl','error_deep_selected.jsonl',
          'error_holdout.jsonl','anneal_holdout.jsonl','constraint_deep.jsonl',
          'constraint_shallow.jsonl','constraint_reverse_holdout.jsonl',
          'constraint_rounded_holdout.jsonl','constraint_cold.jsonl','constraint_hot.jsonl',
          'constraint_long64.jsonl']
for filename in selected:
    groups=defaultdict(list)
    for line in (root/filename).open():
        x=json.loads(line)
        if x['attack'].endswith('_progress'):continue
        groups[x['n']].append(x)
    for n,runs in groups.items():
        rr=[v for x in runs for v in x['records'] if v['world']=='real']
        null=[v for x in runs for v in x['records'] if v['world']=='uniform']
        out=dict(file=filename,n=n,public_circuits=len(runs),real_count=len(rr),null_count=len(null),
                 recovered=sum(v['recovered'] for v in rr),
                 seconds=sum(x['seconds'] for x in runs),
                 evaluations=sum(x['evaluations'] for x in runs) if all('evaluations' in x for x in runs) else None)
        if 'random_recovered' in rr[0]:
            a=sum(v['recovered'] and not v['random_recovered'] for v in rr)
            b=sum(v['random_recovered'] and not v['recovered'] for v in rr)
            p=min(1.,2*sum(math.comb(a+b,j) for j in range(min(a,b)+1))/(2**(a+b)))
            out.update(random_recovered=sum(v['random_recovered'] for v in rr),
                       attack_only=a,random_only=b,paired_exact_two_sided_p=p)
        if 'coverage' in rr[0]:out['nominal_coverage_sum']=sum(v['coverage'] for v in rr)
        if 'distinct_queries' in rr[0]:out['mean_distinct_queries']=sum(v['distinct_queries'] for v in rr)/len(rr)
        if 'actual_error_weight' in rr[0]:out['actual_error_at_most_one']=sum(v['actual_error_weight']<=1 for v in rr)
        if 'min_error_weight_hit' in rr[0]:
            accept=lambda v: v['min_error_weight_hit'] is not None and v['min_error_weight_hit']<=n//8
        else:
            field='best_feasible_cost' if 'best_feasible_cost' in rr[0] else 'best_cost'
            accept=lambda v:v[field]<=n//8
        out.update(threshold=n//8,real_accept=sum(accept(v) for v in rr),
                   null_accept=sum(accept(v) for v in null))
        if 'runs' in rr[0]:
            out['total_flips']=sum(w['executed_flips'] for v in rr+null for w in v['runs'])
            out['real_rounded_prefixes']=sum(w.get('rounding_candidates',0) for v in rr for w in v['runs'])
        print(json.dumps(out,sort_keys=True))
