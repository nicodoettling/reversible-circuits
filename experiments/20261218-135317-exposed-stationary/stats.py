"""Public-game estimators. Report conditional and unconditional scales separately."""
import hashlib,json,math,platform,subprocess
from pathlib import Path

def emit(**kw):
    print(json.dumps(kw,sort_keys=True))
rows=[json.loads(line) for line in Path('trials.jsonl').read_text().splitlines()]
assert len(rows)==8
sources=['exposure.cpp','stats.py','trials.jsonl','run.sh']+[
    '../20261218-113701-public-identity-test/'+p for p in ['common.hpp','pattern.hpp']]
emit(case="metadata",cmd="bash run.sh",commit=subprocess.check_output(
    ['git','rev-parse','HEAD'],text=True).strip(),python=platform.python_version(),
    cpp=subprocess.check_output(['g++','--version'],text=True).splitlines()[0],
    hashes={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in sources})
for L in [12,22]:
    R=[x for x in rows if x['L']==L]
    seeds=[x['seed'] for x in R]
    assert seeds==[14101+j+10000*(L==22) for j in range(4)]
    N=sum(x['N'] for x in R)
    n=26
    d=n*math.comb(n-1,2)
    b=R[0]['blockers']
    assert all(x['n']==n and x['d']==d and x['blockers']==b and sum(x['relay'])==x['N'] for x in R)
    r=L+1
    M=2*L+5
    def record(test,k,base,weight=1,squares=1):
        gap=k/N-base
        half=math.sqrt(squares*math.log(2*12/.05)/(2*N))
        emit(case=test,L=L,n=n,N=N,observed=k,baseline=base,conditional=gap,
             c95=[gap-half,gap+half],probability=weight,unconditional=gap*weight,
             u95=[(gap-half)*weight,(gap+half)*weight],seeds=seeds,m=r if test[0]=='A' else M)
    record('A-any',sum(x['any'] for x in R),1-(1-1/d)**r)
    record('A-front',sum(x['front'] for x in R),(1-(1-(b+1)/d)**r)/(b+1))
    record('B-relay',sum(x['relay'][2]-x['relay'][0] for x in R),0,math.perm(n,5)/d**4,4)
    record('B-braid',sum(x['braid'] for x in R),.5,math.perm(n,6)/(2*d**4))
    for label in ('all','one'):
        record('compiler-'+label,sum(x[label][0] for x in R),sum(x[label][1] for x in R)/N,squares=2)
