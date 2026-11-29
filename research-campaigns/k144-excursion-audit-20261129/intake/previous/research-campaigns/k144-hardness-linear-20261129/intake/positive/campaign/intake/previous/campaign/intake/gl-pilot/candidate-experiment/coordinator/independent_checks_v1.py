"""Independent row-matrix reference and exact even-return moment checks."""
import argparse, hashlib, itertools, json, os, platform, subprocess, time
from fractions import Fraction
from pathlib import Path

def rank(rows):
    basis = {}
    for x in rows:
        while x:
            p = x.bit_length() - 1
            if p in basis: x ^= basis[p]
            else:
                basis[p] = x
                break
    return len(basis)

def mul(a, b):
    out = []
    for x in a:
        y = 0
        for j, row in enumerate(b):
            if x >> j & 1: y ^= row
        out.append(y)
    return tuple(out)

def col_to_rows(cols):
    return tuple(sum(((cols[j] >> i) & 1) << j for j in range(len(cols))) for i in range(len(cols)))

def moments(counts, degree, size):
    out=[]
    for k in range(1, len(counts)//2):
        ratio=Fraction(counts[2*k-2]*degree**2,counts[2*k])
        assert ratio**k <= size
        out.append({'m':2*k,'return_ratio':str(ratio),'ratio_power_le_group':True})
    return out

def gl_check(d, other):
    ident=tuple(1 << i for i in range(d))
    group=[x for x in itertools.product(range(1<<d),repeat=d) if rank(x)==d]
    gates=[x for x in group if rank(tuple(a^b for a,b in zip(x,ident)))==1]
    assert len(gates)==((1<<d)-1)*((1<<(d-1))-1)
    ids={g:i for i,g in enumerate(group)}
    transitions=[[ids[mul(g,s)] for s in gates] for g in group]
    counts=[0]*len(group);counts[ids[ident]]=1
    identity_counts=[];full=[]
    for m in range(17):
        identity_counts.append(counts[ids[ident]]);full.append(counts)
        assert sum(counts)==len(gates)**m
        nxt=[0]*len(group)
        for i,row in enumerate(transitions):
            for j in row:nxt[j]+=counts[i]
        counts=nxt
    assert identity_counts[:3]==[1,0,len(gates)]
    assert identity_counts[3]==len(gates)*((1<<d)-4)
    mapping=[ids[col_to_rows(g)] for g in other['group_matrices_columns']]
    for m,row in enumerate(other['endpoint_counts']):
        assert [full[m][i] for i in mapping]==row
    if d==2:assert identity_counts[4]==27 and all(identity_counts[m]==0 for m in range(1,17,2))
    if d==3:assert identity_counts[:7]==[1,0,21,84,1953,26040,548541]
    duplicate=[]
    for m in range(2,17,2):
        prob=Fraction(len(gates)*identity_counts[m-2],identity_counts[m])
        assert (prob*len(gates))**(m//2)<=len(group)
        duplicate.append({'m':m,'specified_pair_probability':str(prob),'union_bound':str(min(1,m*prob))})
    return {'d':d,'group_order':len(group),'gates':len(gates),'identity_counts':identity_counts,'cross_reference_all_endpoints':True,'moments':moments(identity_counts,len(gates),len(group)),'duplicate_probabilities':duplicate}

def cyclic_checks():
    out=[]
    for n in range(2,19):
        for step in range(1,n//2+1):
            s=sorted({step,n-step})
            counts=[0]*n;counts[0]=1;returns=[]
            for m in range(25):
                returns.append(counts[0]);counts=[sum(counts[(i-x)%n] for x in s) for i in range(n)]
            size=len({(j*step)%n for j in range(n)})
            rows=moments(returns,len(s),size)
            out.append({'n':n,'steps':s,'generated_group_order':size,'verified_even_lengths':[r['m'] for r in rows]})
    return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',required=True);a=ap.parse_args();start=time.monotonic()
    p=Path('experiments/20261114-computational-sampler-candidates/r3-adversarial-reference/blind_reference_raw_v1.json');other=json.loads(p.read_text())
    result={'schema_version':1,'proof_status':'finite independent corroboration, not asymptotic proof','git_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'python':platform.python_version(),'dependencies':'stdlib only','seed':None,'randomness':'exact exhaustive deterministic checks','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'r3_raw_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'gl':[gl_check(d,other['references'][d-2]) for d in (2,3)],'cyclic':cyclic_checks(),'CP1':{'joint':str(Fraction(21,2000)),'marginal_product':str(Fraction(1,100)),'conditional':str(Fraction(21,221))}}
    prior={'A0':Fraction(21,2200),'A1':Fraction(21,2200),'C0':Fraction(1,11),'C1':Fraction(1,11),'D':Fraction(879,1100)}
    assert sum(prior.values())==1
    joint_vk={k:v*(Fraction(1,2) if k.startswith('C') else 1) for k,v in prior.items()}
    p_vk=sum(joint_vk.values());assert p_vk==Fraction(10,11)
    posterior={k:v/p_vk for k,v in joint_vk.items()}
    assert posterior['A0']==Fraction(21,2000) and posterior['C0']==Fraction(1,20) and posterior['D']==Fraction(879,1000)
    incidences={'x':posterior['C0']+posterior['C1'],'e0':posterior['A0']+posterior['C0'],'f0':posterior['A0']}
    assert max(incidences.values())==Fraction(1,10)
    match=(posterior['A0']+posterior['A1'])/2
    next_incidence=posterior['A0']/(posterior['A0']+2*posterior['C0'])
    assert match==Fraction(21,2000)>Fraction(1,100) and next_incidence==Fraction(21,221)<Fraction(1,10)
    result['CP1'].update({'prior':{k:str(v) for k,v in prior.items()},'vk_probability':str(p_vk),'posterior':{k:str(v) for k,v in posterior.items()},'incidences':{k:str(v) for k,v in incidences.items()},'first_mass_after_support_restriction':str(posterior['A0']+2*posterior['C0'])})
    result['elapsed_seconds']=time.monotonic()-start
    out=Path(a.output);temp=out.with_name(out.name+'.tmp');temp.write_text(json.dumps(result,indent=2)+'\n');os.replace(temp,out)
    print(json.dumps({'ok':True,'GL_cases':2,'cyclic_cases':len(result['cyclic']),'all_endpoint_crosscheck':True,'output':str(out),'elapsed_seconds':result['elapsed_seconds']}))
if __name__=='__main__':main()
