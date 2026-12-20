"""Summaries of the frozen tests with paired variances and held-out comparisons."""
from collections import defaultdict
from pathlib import Path
import math
import json
import platform
import subprocess
import hashlib

def rows(filename):
    return [json.loads(x) for x in Path(filename+'.jsonl').read_text().splitlines()]

def emit(**kw):
    print(json.dumps(kw,sort_keys=True))

def digest(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()

def walk(filename):
    groups=defaultdict(list)
    for r in rows(filename):
        for t,*vals in r['records']:
            groups[r['n'],r['k'],r['mode'],t].append((r['trials'],vals))
    for (n,k,mode,t),g in sorted(groups.items()):
        trials=sum(v for v,_ in g)
        vals=[sum(i) for i in zip(*(x for _,x in g))]
        features={}
        for i,(tag,scale) in enumerate(zip(['first','aligned','matches','adjacent'],[1,8,64,7])):
            s,q,a=vals[3*i:3*i+3]
            # One randomly selected position, position pair, or bigram gives a Boolean test.
            delta=s/trials/scale
            se=math.sqrt(max(0,(q-s*s/trials)/((trials-1)*trials)))/scale
            features[tag]=[a/trials/scale,(a-s)/trials/scale,delta,se]
        emit(case=filename,n=n,k=k,mode=mode,t=t,N=trials,features=features,changed=vals[-1])

def selected():
    gs=defaultdict(list)
    for r in rows('repeat') + rows('longer'):
        for t,a,b in r['records']:
            gs[r['k'],t].append((r['trials_per_arm'],a,b))
    for (k,t),g in sorted(gs.items()):
        N,A,B=map(sum,zip(*g))
        gap=(A-B)/N
        # Exact one-sided conditional tail for the frozen alternative.
        tail=sum(math.comb(N,i)*math.comb(N,A+B-i) for i in range(A,min(A+B,N)+1))
        p=tail/math.comb(2*N,A+B)
        radius=math.sqrt(math.log(40)/N)
        emit(case='replication',k=k,t=t,per_arm=N,hits=[A,B],gap=gap,hoeffding95=[gap-radius,gap+radius],
             fisher_one_sided=p,accuracy=(1+gap)/2)
        if k==26 and t==(2*k)**3:
            d=7800
            loss=22*(4*(k-12)+10)*5*d**3*rows('audit')[-1]['identities']
            emit(case='transfer',loss=loss,conservative_public_lower=max(0,(gap-radius)/loss))

def bounds():
    for n in (26,64,128,256,512,1024,4096,16384):
        d=n*(n-1)*(n-2)//2
        k=n**4
        m=2*k
        p=sum(x*math.perm(n,j) for j,x in enumerate(rows('census')[0]['counts16']))/(16*d**4)
        rho=1-2/d
        expd=math.exp(d*math.log1p(-2/d))
        mean=rho*(1-expd)/2
        var=1/d+rho*(1-(1-expd)/2)-mean*mean
        e=(math.sqrt(72)/d+math.sqrt(8*p))**2/(m-3)
        for q in (32,512):
            t=m*m//q
            num=math.ceil((k//2-4-d+1)/3)
            mu=t*3/(2*(m-3))
            cone=(num-mu-num*math.log(num/mu))/math.log(10)
            corr=var*math.exp(t*math.log1p(-e/var))
            emit(case='bound',n=n,k=k,M=m,t=t,denom=q,p_bad=p,variance=var,energy=e,
                 covariance_before_cone_error=corr,log10_cone_bound=cone)
if __name__=='__main__':
    files=sorted(f for f in Path('.').iterdir() if f.suffix in {'.hpp','.cpp','.sh','.py','.jsonl'} and f.name!='results.jsonl')
    emit(case='metadata',commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
         python=platform.python_version(),cpp=subprocess.check_output(['g++','--version'],text=True).splitlines()[0],
         files={f.name:digest(f) for f in files})
    for fn in ('dense','pattern','prefix'):
        walk(fn)
    selected()
    bounds()
