"""Summarize saved features and parity transitions without rerunning encoders."""
from collections import Counter, defaultdict
import json
import math
from pathlib import Path
import platform
import subprocess

from attack import HERE, ROOT, evaluate


def main():
    output={'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
            'python':platform.python_version(),'dependencies':'Python standard library only',
            'command':f'python3 {Path(__file__).relative_to(ROOT)}','samples':{},'transitions':{},'class_counts':{}}
    for path in sorted(HERE.glob('*-n*.jsonl')):
        if path.name.startswith('diagnostics-'):
            continue
        records=[json.loads(line) for line in path.read_text().splitlines()]
        info={}
        for label in (0,1):
            rows=[r for r in records if r['label']==label]
            d=rows[0]['d'];m=rows[0]['m']
            a=(1-2/d)**m; b=(1-4/d)**m
            data={'records':len(rows),'feature_means':{key:sum(r['features'][key] for r in rows)/len(rows) for key in rows[0]['features']},
                  'null_odd_mean':d*(1-a)/2,'null_odd_variance':d*(1-a*a)/4+d*(d-1)*(b-a*a)/4}
            if label:
                clean=[sum(v%2 for v in Counter(r['clean']).values()) for r in rows]
                data['clean_odd_mean']=sum(clean)/len(clean)
                data['clean_odd_minmax']=[min(clean),max(clean)]
                data['actual_errors_mean']=sum(r['actual_errors'] for r in rows)/len(rows)
            info[str(label)]=data
        output['samples'][path.name]=info
        models_path=path.with_name(path.stem+'-models.json')
        if models_path.exists():
            test=[r for r in records if r['split']!='train']
            metrics=[]
            for model in json.loads(models_path.read_text()):
                feature=model['feature'];threshold=model['threshold'];direction=model['direction']
                class_counts={}
                for label in (0,1):
                    sub=[r for r in test if r['label']==label]
                    accepts=sum((r['features'][feature]>threshold) if direction==1 else (r['features'][feature]<=threshold) for r in sub)
                    class_counts[str(label)]={'accepted_as_planted':accepts,'total':len(sub)}
                metrics.append({**model,**evaluate(model,test),'class_counts':class_counts})
            output['class_counts'][path.name]=metrics
    for path in sorted(HERE.glob('diagnostics-n*.jsonl')):
        records=[json.loads(line) for line in path.read_text().splitlines()]
        delta=Counter();by_r=defaultdict(Counter)
        for rec in records:
            odds=set()
            for flip in rec['flips']:
                before=len(odds)
                odds.symmetric_difference_update(flip['odd'])
                change=len(odds)-before
                delta[change]+=1
                by_r[flip['r']][change]+=1
            assert len(odds)==rec['final_features']['odd_count']
        keys=sorted({key for rec in records for key in rec['counters']})
        n=records[0]['n'];trials=len(records)
        output['transitions'][str(n)]={
            'trials':trials,'command':f'python3 experiments/20261205-public-rewrite-code-attack/roles/empirical/diagnose.py --n {n} --trials {trials}',
            'mean_counters':{key:sum(rec['counters'].get(key,0) for rec in records)/trials for key in keys},
            'delta_histogram':dict(sorted(delta.items())),
            'delta_by_r':{str(r):dict(sorted(counts.items())) for r,counts in by_r.items()},
            'mean_final_odd':sum(rec['final_features']['odd_count'] for rec in records)/trials,
            'mean_final_not':sum(rec['final_features']['not_count'] for rec in records)/trials}
    (HERE/'diagnostic-summary.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({'sample_runs':len(output['samples']),'diagnostic_runs':len(output['transitions'])}))


if __name__=='__main__':
    main()
