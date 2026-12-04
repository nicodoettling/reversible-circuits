"""Independent bit-level replay of noisy attack certificates (no Core import)."""
import itertools
import json
from pathlib import Path
import time

HERE=Path(__file__).resolve().parent


def alphabet(n):
    return [(t,cs) for t in range(n) for k in range(min(2,n-1)+1)
            for cs in itertools.combinations([c for c in range(n) if c!=t],k)]


def eval_at(word,x,gates):
    for gi in reversed(word):
        target,controls=gates[gi]
        if all((x>>c)&1 for c in controls):x^=1<<target
    return x


def verify():
    certs=moves=nonoriginal=0
    paths=[]
    for file in sorted(HERE.glob('combined_n*.jsonl')):
        n=int(file.name.split('_')[1][1:].split('.')[0])
        gates=alphabet(n)
        for result in map(json.loads,file.read_text().splitlines()):
            source_file=result.get('source_file',f'results_n{n}.jsonl')
            source={r['seed']:r for r in map(json.loads,(HERE/source_file).read_text().splitlines())}
            observed=source[result['seed']]['observed']
            assert result['success']==bool(result['certificates'])
            for cert in result['certificates']:
                word=list(cert['word']);initial=tuple(word)
                assert len(word)==result['m']
                assert sum(a!=b for a,b in zip(word,observed))<=result['t']
                assert len(cert['path'])<=result['T']
                for i,old,new in cert['path']:
                    assert 0<=i<=len(word)-len(old)
                    assert 2<=len(old)<=5 and len(old)==len(new)
                    assert list(old)==word[i:i+len(old)]
                    assert all(isinstance(a,int) and 0<=a<len(gates) for a in new)
                    assert all(eval_at(old,x,gates)==eval_at(new,x,gates) for x in range(1<<n))
                    word[i:i+len(old)]=new;moves+=1
                assert word==cert['palindrome'] and word==word[::-1]
                assert all(eval_at(initial,x,gates)==x for x in range(1<<n))
                certs+=1;nonoriginal+=not cert['is_original'];paths.append(len(cert['path']))
    return {'status':'passed','certificates':certs,'moves':moves,
            'certificates_using_nonoriginal_words':nonoriginal,
            'min_path':min(paths),'max_path':max(paths),
            'scope':'Exact bit-level checks at finite n4/5, independent of sampler permutation code.'}


if __name__=='__main__':
    start=time.perf_counter();result=verify();result['seconds']=time.perf_counter()-start
    (HERE/'certificate_verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
