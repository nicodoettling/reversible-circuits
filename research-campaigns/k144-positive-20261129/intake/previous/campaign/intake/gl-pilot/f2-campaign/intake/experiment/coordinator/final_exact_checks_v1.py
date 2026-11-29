"""Small decisive coordinator replay, independent matrix enumeration, frozen inputs."""
import argparse, collections, hashlib, itertools, json, os, platform, random, subprocess, sys
from fractions import Fraction
from pathlib import Path
from independent_checks_v1 import rank, mul
ROOT=Path('experiments/20261114-computational-sampler-candidates')
sys.path.insert(0,str(ROOT/'r1-fixed-candidate'))
import candidate_v1 as f1
import candidate_v2 as f2

def make_gate(u,c,d):return tuple((1<<i)^(c if u>>i&1 else 0) for i in range(d))
def labels(d):return [(u,c) for u in range(1,1<<d) for c in range(1,1<<d) if (u&c).bit_count()%2==0]
def eval_word(word,d):
    x=tuple(1<<i for i in range(d))
    for u,c in word:x=mul(x,make_gate(u,c,d))
    return x

def main():
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);args=p.parse_args();records=[]
    for d in (2,3):
        S=labels(d);gs={x:make_gate(*x,d) for x in S};fibers=collections.defaultdict(set)
        for a,b in itertools.product(S,repeat=2):fibers[mul(gs[a],gs[b])].add((a,b))
        cases=collections.Counter()
        for h,truth in fibers.items():
            kind,data=f2.pair_fiber_description(h);cases[kind]+=1
            if kind=='identity':observed={(a,a) for a in S}
            elif kind=='transvection':
                w,f=data
                observed={((w,c),(w,c^f)) for u,c in S if u==w and c!=f}
                observed|={((u,f),(u^w,f)) for u,c in S if c==f and u!=w}
            else:assert kind=='rank_two';observed=set(data)
            assert observed==truth
        records.append({'kind':'independent_pair_fibers','d':d,'all_pairs':len(S)**2,'endpoints':len(fibers),'cases':dict(cases),'passed':True})
        if d==3:
            inverse_label={mat:label for label,mat in gs.items()}
            words=[(a,b,inverse_label[h]) for h,pairs in fibers.items() if h in inverse_label for a,b in pairs]
            assert len(words)==84
            n=0
            for word in words:
                for i,j in itertools.combinations(range(3),2):
                    moved=f2.transport(word,i,j);assert eval_word(moved,d)==eval_word(word,d);assert f2.inverse_transport(moved,i,j)==list(word);n+=1
            records.append({'kind':'transport_all_GL3_triples','words':84,'position_checks':n,'passed':True})
    d=3;S=[x for x in labels(d) if x[0]==1 or x[1]==1];ident=(1,2,4)
    words=[w for w in itertools.product(S,repeat=3) if eval_word(w,d)==ident]
    types=collections.Counter(rank([u for u,c in w]) for w in words);assert dict(types)=={1:6,2:6}
    t=3;total=Fraction(0)
    for bank in itertools.product((0,1),repeat=t):
        total+=Fraction(sum(bank[i]==bank[j] for i,j in itertools.product(range(t),repeat=2)),2**t*t*t)
    assert total==Fraction(2,3)
    records.append({'kind':'K_transverse_key_smallest_game','d':3,'pk_a':1,'pk_b':1,'library_symbols':len(S),'literal_words':len(words),'rank_family_sizes':dict(types),'t':t,'real_equal':str(total),'ideal_equal':'1/2','advantage':str(total-Fraction(1,2)),'passed':True})
    old=[(1,2),(1,4),(1,6)]*2;new=[(6,6),(7,6)]+old[2:]
    assert eval_word(old,3)==eval_word(new,3)==ident
    assert rank([u for u,c in old])==1 and rank([u for u,c in new])==2
    assert mul(make_gate(*old[0],3),make_gate(*old[1],3))==mul(make_gate(*new[0],3),make_gate(*new[1],3))
    records.append({'kind':'explicit_Hurwitz_invariant_crossing','old_word':old,'new_word':new,'old_image_rank':1,'new_image_rank':2,'passed':True})
    seed=20261114;w=f2.sample(3,12,random.Random(seed));assert len(w)==12 and eval_word(w,3)==ident
    records.append({'kind':'frozen_default_schedule_smoke','d':3,'m':12,'steps':1296,'seed':seed,'word':w,'identity_and_length':True,'inference':'functionality only'})
    files=['r1-fixed-candidate/candidate_v1.py','r1-fixed-candidate/candidate_v2.py','r1-fixed-candidate/proof-v1.md','r1-fixed-candidate/proof-v2.md','r2-generated-candidate/proof-v1.md','r2-generated-candidate/clarification-v1.md']
    out={'status':'complete','python':platform.python_version(),'dependencies':'stdlib only','git_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'input_sha256':{x:hashlib.sha256((ROOT/x).read_bytes()).hexdigest() for x in files},'records':records,'scope':'Small decisive finite verification; not an unconditional security or mixing proof.'}
    path=Path(args.output);tmp=path.with_name(path.name+'.tmp');tmp.write_text(json.dumps(out,indent=2)+'\n');os.replace(tmp,path)
    print(json.dumps({'status':'complete','records':len(records),'output':str(path)}))
if __name__=='__main__':main()
