"""Scalar audit of every saved empirical word and independent feature recount."""
from collections import Counter
import hashlib
import itertools
import json
from pathlib import Path
import platform

HERE = Path(__file__).resolve().parent


def alphabet(n):
    return [(target, controls) for target in range(n)
            for k in range(min(2,n-1)+1)
            for controls in itertools.combinations([c for c in range(n) if c!=target],k)]


def evaluate(gates, word, x):
    for g in reversed(word):
        target, controls = gates[g]
        if all((x>>c)&1 for c in controls):
            x ^= 1<<target
    return x


def main():
    rows=[]
    semantic_checks=0
    diagnostic_checks=0
    for f in sorted((HERE/'roles/empirical').glob('*-n*.jsonl')):
        if f.name.startswith('diagnostics-'):
            continue
        data=[json.loads(line) for line in f.read_text().splitlines()]
        if not data:continue
        count=0
        for r in data:
            n,m,d=r['n'],r['m'],r['d']
            gates=alphabet(n)
            assert len(gates)==d
            assert r['T']==m*m and m==2*n*n and r['t']==m//16
            assert r['b']==n+(r['T']-1).bit_length()+(d**5-1).bit_length()+40
            word=r['word']
            assert len(word)==m and all(0<=g<d for g in word)
            counts=Counter(word)
            assert sum(v%2 for v in counts.values())==r['features']['odd_count']
            assert len(counts)==r['features']['distinct']
            if r['label']:
                assert r['base']==r['base'][::-1]
                assert len(set(r['noise_positions']))==r['t']
                assert all(x==y for i,(x,y) in enumerate(zip(r['clean'],word)) if i not in r['noise_positions'])
                assert sum(x!=y for x,y in zip(r['clean'],word))==r['actual_errors']<=r['t']
            table=[]
            for x in range(1<<n):
                val=evaluate(gates,word,x)
                table.append(val)
                semantic_checks+=1
                if r.get('inverse') is not None:
                    assert evaluate(gates,r['inverse'],x)==val
                    semantic_checks+=1
                if r['label']:
                    assert evaluate(gates,r['clean'],x)==x
                    semantic_checks+=1
            assert int(table[0]==0)==r['features']['endpoint_zero_fixed']
            assert sum(x==val for x,val in enumerate(table))==r['features']['endpoint_fixed']
            count+=1
        rows.append(dict(file=f.name,records=count,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
    for f in sorted((HERE/'roles/empirical').glob('diagnostics-*.jsonl')):
        data=[json.loads(line) for line in f.read_text().splitlines()]
        for r in data:
            gates=alphabet(r['n'])
            odds=set()
            last=-1
            for flip in r['flips']:
                assert last<flip['time']<r['T']
                last=flip['time']
                assert len(flip['old'])==len(flip['new'])==flip['r']
                counts=Counter(flip['old'])+Counter(flip['new'])
                odd={g for g,v in counts.items() if v%2}
                assert odd==set(flip['odd']) and odd
                assert sum(len(gates[g][1])==0 for g in odd)%2==flip['notflip']
                odds.symmetric_difference_update(odd)
                for x in range(1<<r['n']):
                    assert evaluate(gates,flip['old'],x)==evaluate(gates,flip['new'],x)
                    diagnostic_checks+=1
            assert len(odds)==r['final_features']['odd_count']
        rows.append(dict(file=f.name,records=len(data),sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
    result=dict(status='pass',python=platform.python_version(),dependencies='standard library',
                command='python3 -B experiments/20261205-public-rewrite-code-attack/audit.py',
                records=rows,semantic_checks=semantic_checks,diagnostic_block_checks=diagnostic_checks,
                scope='Every saved endpoint and diagnostic relation evaluated with scalar integer gates; independent odd-count recount; parameters and noise budget. Does not independently replay every public program.')
    (HERE/'audit-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='records'}))


if __name__=='__main__':main()
