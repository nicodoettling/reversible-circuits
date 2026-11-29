#!/usr/bin/python3
"""Final predeclared GL3,m12 replication of frozen DEFAULT F2, no tuning."""
import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import random
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parent
CAMPAIGN=ROOT.parent

def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

B=load('r3_blind_arithmetic',ROOT/'blind_reference_v1.py')
F1=load('candidate_v1',CAMPAIGN/'r1-fixed-candidate/candidate_v1.py')
sys.modules['candidate_v1']=F1
F2=load('candidate_v2',CAMPAIGN/'r1-fixed-candidate/candidate_v2.py')

NAMES=('cyclic_repeat','cyclic_equal_count','all_pair_label_collisions','cyclic_equal_u','cyclic_equal_c','midpoint_rank')


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def observe(word):
    assert len(word)==12
    total=B.identity(3);mid=None
    for i,(u,c) in enumerate(word):
        total=B.mul(total,B.transvection(3,u,c))
        if i==5:mid=total
    assert total==B.identity(3)
    counts=Counter(word)
    equal=sum(word[i]==word[(i+1)%12] for i in range(12))
    return {'cyclic_repeat':int(equal>0),'cyclic_equal_count':equal,
        'all_pair_label_collisions':sum(n*(n-1)//2 for n in counts.values()),
        'cyclic_equal_u':sum(word[i][0]==word[(i+1)%12][0] for i in range(12)),
        'cyclic_equal_c':sum(word[i][1]==word[(i+1)%12][1] for i in range(12)),
        'midpoint_rank':B.rank([a^b for a,b in zip(mid,B.identity(3))],3)}


def summarize(observations,means):
    out={}
    for name in NAMES:
        value=Fraction(sum(row[name] for row in observations),len(observations))
        target=Fraction(means[name]);effect=value-target
        out[name]={'exact_target_mean':str(target),'observed_mean':str(value),
            'observed_minus_target':str(effect),'observed_mean_decimal':float(value),
            'target_mean_decimal':float(target),'effect_decimal':float(effect)}
    return out


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',required=True);args=parser.parse_args()
    output=Path(args.output)
    assert not output.exists(),'immutable output exists'
    candidate=CAMPAIGN/'r1-fixed-candidate/candidate_v2.py'
    expected='eb7659eca38610035c1edc59ac96b7cca00b185d540e3100f45b1ae29d9749f1'
    assert sha(candidate)==expected
    reference=ROOT/'f2_review_raw_v1.json'
    data=json.loads(reference.read_text())
    means=next(r['means'] for r in data['references'] if r['d']==3 and r['m']==12)
    started=time.monotonic();runs=[];all_observations=[]
    for seed in (2411,2417,2423):
        rng=random.Random(seed);observations=[]
        for _ in range(300):
            # Intentionally no 'steps' override and no strict/tuning arguments.
            word=F2.sample(3,12,rng)
            observations.append(observe(word))
        runs.append({'seed':seed,'outputs':300,'observations':observations,'statistics':summarize(observations,means)})
        all_observations+=observations
    assert sha(candidate)==expected
    result={'schema':'r3-f2-predeclared-replication-v1','status':'complete','d':3,'m':12,
        'schedule':'frozen default T=d*d*m*m=1296; uncapped exact rejection law',
        'outputs_per_seed':300,'seeds':[2411,2417,2423],'total_outputs':900,
        'observables':list(NAMES),'runs':runs,'pooled_statistics':summarize(all_observations,means),
        'scope':'finite seeded diagnostics, no mixing/gap/security certification and no tuning',
        'identity_and_length_all_passed':True,'candidate_sha256':expected,
        'initialization_sha256':sha(CAMPAIGN/'r1-fixed-candidate/candidate_v1.py'),
        'reference_sha256':sha(reference),'script_sha256':sha(__file__),
        'git_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
        'python':platform.python_version(),'dependencies':'standard library only','elapsed_seconds':time.monotonic()-started}
    temp=output.with_name(output.name+'.tmp-'+str(os.getpid()))
    temp.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');os.replace(temp,output)
    print(json.dumps({'complete':True,'output':str(output),'elapsed_seconds':result['elapsed_seconds'],
        'cyclic_repeat_means':{str(r['seed']):r['statistics']['cyclic_repeat']['observed_mean'] for r in runs},
        'pooled_effects':{k:v['effect_decimal'] for k,v in result['pooled_statistics'].items()}}))

if __name__=='__main__':main()
