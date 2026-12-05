"""Coordinator seed replay and independent scalar audit of runtime variants."""
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import platform

from audit import alphabet, evaluate

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('empirical_attack', HERE/'roles/empirical/attack.py')
emp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(emp)


def main():
    replays=[]
    for n in (4,5,6):
        enc=emp.Encoder(n)
        data=[json.loads(line) for line in (HERE/f'roles/empirical/confirm-n{n}.jsonl').read_text().splitlines()]
        # A fresh null and planted example in each confirmation batch.
        for split in ('test_a','test_b'):
            for label in (0,1):
                r=next(r for r in data if r['split']==split and r['label']==label)
                repeated=enc.sample(r['seed'],label,split,no_inverse=r['inverse'] is None)
                assert repeated==r
                replays.append(dict(n=n,seed=r['seed'],split=split,label=label))
    variants=[]
    enc=emp.Encoder(5)
    gates=alphabet(5)
    for line in (HERE/'roles/decoder/runtime-probe-results.jsonl').read_text().splitlines():
        r=json.loads(line)
        assert r['T']==r['multiplier']*r['m']**2
        assert r['m']==50 and r['t']==3 and r['d']==55
        assert r['b']==5+(r['T']-1).bit_length()+(55**5-1).bit_length()+40
        assert sum(v%2 for v in Counter(r['Y']).values())==r['odd']
        assert sum(v%2 for v in Counter(r['clean']).values())==r['clean_odd']
        assert r['accept']==int(r['odd']<=16)
        assert len(set(r['marked']))==3
        assert all(a==b for i,(a,b) in enumerate(zip(r['Y'],r['clean'])) if i not in r['marked'])
        assert sum(a!=b for a,b in zip(r['Y'],r['clean']))==r['actual_errors']<=3
        assert all(evaluate(gates,r['clean'],x)==x for x in range(32))
        replayed=False
        if not any(v['multiplier']==r['multiplier'] for v in variants):
            enc.T=r['T']; enc.b=r['b']
            steps=enc.program(r['program_seed'])
            assert hashlib.sha256(json.dumps(steps,separators=(',',':')).encode()).hexdigest()==r['program_sha256']
            assert enc.apply(steps,tuple(r['C']+r['C'][::-1]))==tuple(r['clean'])
            replayed=True
        variants.append(dict(seed=r['seed'],multiplier=r['multiplier'],program_replayed=replayed))
    result=dict(status='pass',python=platform.python_version(),dependencies='standard library',
                command='python3 -B experiments/20261205-public-rewrite-code-attack/replay.py',
                confirmation_replays=replays,variant_checks=variants,
                scope='Seed/program replay shares the empirical encoder; all 32 variant identities and count/noise checks use independent scalar logic.')
    (HERE/'replay-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('confirmation_replays','variant_checks')}))


if __name__=='__main__':
    main()
