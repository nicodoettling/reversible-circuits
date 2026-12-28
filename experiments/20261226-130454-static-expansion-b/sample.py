"""iid product-weighted sample for width four and length thirteen."""
from collections import Counter
import json
from random import Random
import subprocess
import sys
import time
from sharp import permutation, compose, letters

SEEDS=(260126,260226,260326,260426)
N=4
gates=[permutation(s,N) for s in letters(N)]
support=[i for i in range(1<<N) if i.bit_count()>=2]


def sample(seed,rng,i):
    word=[rng.randrange(len(gates)) for _ in range(13)]
    img=tuple(range(16))
    for j in word:
        img=compose(img,gates[j])
    key=sum(support.index(img[x])<<(4*j) for j,x in enumerate(support))
    return dict(seed=seed,index=i,word=word,target=key)


def full_list():
    streams=[(s,Random(s)) for s in SEEDS]
    return [sample(s,rng,i) for i in range(80) for s,rng in streams]


def run(exe):
    start=time.monotonic()
    for i,rec in enumerate(full_list()):
        elapsed=time.monotonic()-start
        if elapsed>=5900:
            print("stopping after",i,"products",elapsed,file=sys.stderr,flush=True)
            return
        try:
            proc=subprocess.run([exe,"4",str(rec['target']),"1600"],capture_output=True,
                                text=True,timeout=6100-elapsed)
        except subprocess.TimeoutExpired:
            rec['skip']='budget'
            print(json.dumps(rec),flush=True)
            return
        if proc.returncode:
            rec.update(skip='solver',message=proc.stderr[-160:])
        else:
            rows=[json.loads(line) for line in proc.stdout.splitlines()]
            assert rows and all(row['target']==rec['target'] for row in rows)
            if 'skip' in rows[-1]:
                rec['skip']=rows[-1]['skip']
            else:
                h,b,u=rows[0],rows[-2],rows[-1]
                assert h['words']==sum(t['words'] for t in rows[1:-2])
                assert h['components']==sum(t['classes'] for t in rows[1:-2])
                assert b['peak']<=b['drift']<<b['gap_exp']
                assert u['upper_exp']<=b['gap_exp']
                rec.update(words=h['words'],components=h['components'],vertices=h['full_left']+h['full_right'],
                           max_mass=h['max_mass'],edges=h['edges'],bound=b['gap_exp'],
                           peak=b['peak'],drift=b['drift'],steps=b['iterations'],upper=u['upper_exp'],
                           above18=sum(t['words'] for t in rows[1:-2] if t['exp']>18))
        print(json.dumps(rec,separators=(',',':')),flush=True)
        print(i+1,rec['target'],rec.get('bound',rec.get('skip')),int(time.monotonic()-start),
              file=sys.stderr,flush=True)


def summarize(path):
    rows=[json.loads(s) for s in open(path)]
    for x,y in zip(rows,full_list()):
        assert all(x[k]==v for k,v in y.items())
    for seed in (*SEEDS,None):
        batch=[r for r in rows if seed is None or r['seed']==seed]
        cert=[r for r in batch if 'bound' in r]
        for r in cert:
            assert r['peak']<=r['drift']<<r['bound']
        print(json.dumps(dict(seed=seed,n=len(batch),certified=len(cert),
                              status=Counter(r.get('skip','verified') for r in batch),
                              distinct_targets=len(set(r['target'] for r in batch)),
                              success18=sum(r['bound']<=18 for r in cert),
                              lower_exp=Counter(r['bound'] for r in cert),
                              upper_exp=Counter(r['upper'] for r in cert),
                              words_verified=sum(r['words'] for r in cert),
                              worst_excess_mass=sum(r['above18']/r['words'] for r in cert)/max(len(batch),1),
                              all_exclusions_counted_as_failure=(len(batch)-len(cert)+
                                  sum(r['above18']/r['words'] for r in cert))/max(len(batch),1))))
    assert len(rows)<=320


if __name__=="__main__":
    if sys.argv[1]=="run":
        run(sys.argv[2])
    elif sys.argv[1]=="summary":
        summarize(sys.argv[2])
