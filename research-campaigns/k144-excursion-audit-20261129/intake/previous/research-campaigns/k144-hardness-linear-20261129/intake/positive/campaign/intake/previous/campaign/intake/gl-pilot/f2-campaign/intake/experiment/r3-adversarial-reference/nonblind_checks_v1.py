#!/usr/bin/python3
"""Reserved nonblind checks of frozen F1/K1; imports do not execute author mains."""
import argparse
from collections import Counter,deque
from fractions import Fraction
import hashlib
import importlib.util
import itertools
import json
import os
from pathlib import Path
import platform
import random
import subprocess
import time

ROOT=Path(__file__).resolve().parent
CAMPAIGN=ROOT.parent

def read_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def atomic(path,data):
    path=Path(path)
    if path.exists():raise RuntimeError('immutable output exists')
    temp=path.with_name(path.name+'.tmp-'+str(os.getpid()))
    temp.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
    os.replace(temp,path)


B=read_module('r3_blind_ref',ROOT/'blind_reference_v1.py')
F=read_module('f1_frozen',CAMPAIGN/'r1-fixed-candidate/candidate_v1.py')
K=read_module('k1_frozen',CAMPAIGN/'r2-generated-candidate/check_candidate_v1.py')


def transpose(a):
    return tuple(sum(((a[j]>>i)&1)<<j for j in range(len(a))) for i in range(len(a)))


def evaluate(d,word):
    a=B.identity(d)
    for u,c in word:a=B.mul(a,B.transvection(d,u,c))
    return a


class Tape:
    def __init__(self,head=(),tail='zero'):
        self.head=list(head);self.pos=0;self.tail=tail
    def getrandbits(self,k):
        if self.pos<len(self.head):x=self.head[self.pos]
        else:x=0 if self.tail=='zero' else (1<<k)-1
        self.pos+=1
        assert 0<=x<(1<<k)
        return x


def f_checks():
    out=[]
    for d in (2,3):
        _,_,group,_,_,_,_=B.build(d)
        hist=Counter()
        for a in group:
            factor=F.factor(transpose(a))
            r=B.rank([x^y for x,y in zip(a,B.identity(d))],d)
            assert len(factor)==r
            assert evaluate(d,factor)==a
            hist[r]+=1
        out.append({'kind':'factor_all_group','d':d,'count':len(group),'rank_histogram':dict(hist)})
    for seed in (1403,1417,1429):
        rng=random.Random(seed)
        cases=[]
        for d in (2,3,4,8):
            for m in (0,2,2*d+6,2*d+8,2*d*d+2*d+6):
                for strict in (False,True):
                    for _ in range(6):
                        word=F.sample(d,m,rng,strict)
                        assert len(word)==m and evaluate(d,word)==B.identity(d)
                        if m>=2*d+6:assert F.cyclic_repeat(word)
                    cases.append({'d':d,'m':m,'strict':strict,'draws':6})
        out.append({'kind':'seeded_F1_correctness','seed':seed,'cases':cases})
    tapes=[('symbol_rejection',3,12,Tape(tail='max')),
           ('singular_GL_rejection',3,12,Tape()),
           ('rotation_rejection',3,12,Tape([0]*12+[1,2,4],tail='max')),
           ('odd_completion_triple',3,14,Tape([0,1,1,1]+[0]*8+[1,2,4,0]))]
    for name,d,m,tape in tapes:
        word=F.sample(d,m,tape,True)
        assert len(word)==m and evaluate(d,word)==B.identity(d)
        assert F.cyclic_repeat(word)
        if name.endswith('rejection'):assert word==[(1,2)]*m
        if name=='odd_completion_triple':assert word[3:6]==[(1,2),(1,4),(1,6)]
        out.append({'kind':'forced_F1_path','name':name,'d':d,'m':m,'getrandbits_calls':tape.pos,'head':tape.head,'tail':tape.tail,'word':word})
    return out


def permutation_moments():
    out=[]
    cases=[(3,[(0,1),(1,2)]),(3,[(0,1),(0,2),(1,2)]),
           (4,[(0,1),(1,2),(2,3)]),(4,[(0,1),(0,2),(0,3)]),
           (4,[(0,1),(2,3)]),(4,list(itertools.combinations(range(4),2)))]
    for n,edges in cases:
        ident=tuple(range(n));gens=[]
        for i,j in edges:
            a=list(ident);a[i],a[j]=a[j],a[i];gens.append(tuple(a))
        def mul(a,b):return tuple(a[b[i]] for i in range(n))
        group={ident};pending=[ident]
        while pending:
            a=pending.pop()
            for b in gens:
                c=mul(a,b)
                if c not in group:group.add(c);pending.append(c)
        dp={ident:1};counts=[1];s=len(gens)
        for _ in range(20):
            nxt=Counter()
            for a,c in dp.items():
                for b in gens:nxt[mul(a,b)]+=c
            dp=nxt;counts.append(dp.get(ident,0))
        ratios=[]
        for m in range(2,21,2):
            ratio=Fraction(s*s*counts[m-2],counts[m]);k=m//2
            assert ratio**k<=len(group)
            ratios.append(str(ratio))
        assert all(Fraction(ratios[j])>=Fraction(ratios[j+1]) for j in range(len(ratios)-1))
        out.append({'n':n,'generators':edges,'group_order':len(group),'return_counts':counts,'even_return_ratios':ratios})
    return out


def k_checks():
    labels,_,_,_,eid,tr,_=B.build(3)
    out=[]
    for a in range(1,8):
        for b in range(1,8):
            if not B.parity(a&b):continue
            allowed=[i for i,(u,c) in enumerate(labels) if u==a or c==b]
            dp=B.endpoint_dp(tr,eid,6,allowed)
            counts=[r[eid] for r in dp]
            assert len(allowed)==6 and counts[3]==12
            out.append({'kind':'matched_pk_endpoint_dp','d':3,'a':a,'b':b,'counts_m0_to_m6':counts})
    # Conditional banks are integrated exactly. These cases include nonuniform index laws.
    cases=[('uniform_t1',[Fraction(1)]),('uniform_t2',[Fraction(1,2)]*2),
           ('uniform_t3',[Fraction(1,3)]*3),('uniform_t5',[Fraction(1,5)]*5),
           ('capped_t3_L2',[Fraction(3,8),Fraction(5,16),Fraction(5,16)]),
           ('weighted_t3',[Fraction(1,2),Fraction(1,3),Fraction(1,6)])]
    for name,weights in cases:
        t=len(weights);same=Fraction();pmean=Fraction()
        laws={q:Counter() for q in (1,2,3,4)}
        for bank in itertools.product((0,1),repeat=t):
            p=sum(w for w,b in zip(weights,bank) if b==0)
            pmean+=p/Fraction(2**t)
            same+=(p*p+(1-p)**2)/Fraction(2**t)
            for q,law in laws.items():
                for transcript in itertools.product((0,1),repeat=q):
                    k=transcript.count(0)
                    law[transcript]+=p**k*(1-p)**(q-k)/Fraction(2**t)
        expected=sum(w*w for w in weights)/2
        assert pmean==Fraction(1,2) and same-Fraction(1,2)==expected
        tv={}
        for q,law in laws.items():
            assert sum(law.values())==1
            tv[q]=str(sum(abs(x-Fraction(1,2**q)) for x in law.values())/2)
        assert Fraction(tv[2])==expected
        out.append({'kind':'weighted_bank_exact','name':name,'weights':list(map(str,weights)),
                    'two_sample_advantage':str(expected),'tv_by_q':tv})
    # Fresh exception: balanced uniform bank gives exact independent transcripts.
    for t in (2,4,6):
        bits=(0,)*(t//2)+(1,)*(t//2)
        p=Fraction(bits.count(0),t)
        for q in range(1,7):
            for transcript in itertools.product((0,1),repeat=q):
                k=transcript.count(0)
                assert p**k*(1-p)**(q-k)==Fraction(1,2**q)
        out.append({'kind':'balanced_bank_exception','t':t,'q_checked':list(range(1,7)),'tv':0})
    for seed in (1403,1417,1429):
        rng=random.Random(seed)
        for d in (3,5,8):
            pk,sk=K.setup(d,3,rng)
            for m in (0,2,3):
                for _ in range(20):
                    word=K.sample(pk,sk,m,rng)
                    assert len(word)==m and evaluate(d,word)==B.identity(d)
                    assert all(u==pk[1] or c==pk[2] for u,c in word)
        out.append({'kind':'K1_seeded_correctness','seed':seed,'dimensions':[3,5,8],'lengths':[0,2,3],'draws_per_case':20})
    return out


def cp1():
    prior={'A0':Fraction(21,2200),'A1':Fraction(21,2200),'C0':Fraction(1,11),'C1':Fraction(1,11),'D':Fraction(879,1100)}
    vk=sum(m*(Fraction(1,2) if name.startswith('C') else 1) for name,m in prior.items())
    post={name:m*(Fraction(1,2) if name.startswith('C') else 1)/vk for name,m in prior.items()}
    joint=(post['A0']+post['A1'])/2
    next_mass=post['A0']/(post['A0']+2*post['C0'])
    assert vk==Fraction(10,11) and joint==Fraction(21,2000)>Fraction(1,100)
    assert next_mass==Fraction(21,221)<Fraction(1,10)
    return {'vk':str(vk),'posterior':{k:str(v) for k,v in post.items()},'joint':str(joint),'product_claim':'1/100','conditional':str(next_mass)}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',required=True);args=parser.parse_args()
    frozen={
     'r1-fixed-candidate/candidate_v1.py':'8d04486721dc632b751db673fb767dbd467139c0f919c41b060793043dab6ed3',
     'r1-fixed-candidate/proof-v1.md':'116d802b978f2da730cdbb84c33686d25999127b1f4d9ce0afc6f12a89c537d1',
     'r2-generated-candidate/check_candidate_v1.py':'50b86ecd5cfd635424fc27919efa5d014e2adaf9c226bff3015b876d4aa8a1c8',
     'r2-generated-candidate/proof-v1.md':'a3579f7341082558deb1db7240e543aa4ae50508716803255762a04a9fb8850b'}
    for name,expected in frozen.items():assert sha(CAMPAIGN/name)==expected
    start=time.monotonic()
    result={'schema':'r3-nonblind-checks-v1','frozen_hashes':frozen,'python':platform.python_version(),
     'git_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
     'script_sha256':sha(__file__),'seeded_correctness_seeds':[1403,1417,1429],
     'dependencies':'standard library; frozen F1/K1 candidate functions and independent blind arithmetic',
     'F1':f_checks(),'nonabelian_moments':permutation_moments(),'K1':k_checks(),'CP1':cp1()}
    for name,expected in frozen.items():assert sha(CAMPAIGN/name)==expected
    result['elapsed_seconds']=time.monotonic()-start
    atomic(args.output,result)
    print(json.dumps({'complete':True,'elapsed_seconds':result['elapsed_seconds'],'output':args.output,'F1_records':len(result['F1']),'K1_records':len(result['K1'])}))

if __name__=='__main__':main()
