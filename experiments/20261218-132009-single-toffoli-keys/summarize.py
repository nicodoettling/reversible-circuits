"""Simultaneous Hoeffding bounds for four marginal rate differences."""
from pathlib import Path
import math,hashlib,subprocess,sys,json
raw=[json.loads(line) for line in Path('trials.jsonl').read_text().splitlines()]
assert len(raw)==16 and {r['n'] for r in raw}=={26}
names=['twin.cpp','run.sh','trials.jsonl','summarize.py']+[
    '../20261218-113701-public-identity-test/'+p for p in ['common.hpp','pattern.hpp']]
out=dict(command='bash run.sh',commit=subprocess.check_output(
    ['git','rev-parse','HEAD'],text=True).strip(),python=sys.version,cpp=subprocess.check_output(
    ['g++','--version'],text=True).splitlines()[0],hashes={p:hashlib.sha256(
    Path(p).read_bytes()).hexdigest() for p in names},cases=[])
for L in [12,22]:
    groups=[[r for r in raw if r['L']==L and r['b']==b] for b in [0,1]]
    for rows in groups:
        assert sorted(r['seed'] for r in rows)==[i+(10000 if L==22 else 0) for i in range(9301,9305)]
        assert all(sum(r['before'])==sum(r['after'])==r['count']==128 for r in rows)
    N=512
    bound=math.sqrt(math.log(2*4/.05)/N)
    for stage in ['before','after']:
        for name,bit in [('left',1),('right',2)]:
            k=[sum(sum(x for i,x in enumerate(r[stage]) if i&bit) for r in rs) for rs in groups]
            gap=(k[0]-k[1])/N
            out['cases'].append(dict(L=L,M=2*L+8,attempts=(2*L+8)**3 if stage=='after' else 0,
                        side=name,hits=k,per_world=N,gap=gap,
                        simultaneous_95=[gap-bound,gap+bound] if stage=='after' else None))
    out['cases'].append(dict(L=L,side='before_first',hits=[sum(r['first'] for r in rs) for rs in groups],per_world=N))
print(json.dumps(out,indent=2))
