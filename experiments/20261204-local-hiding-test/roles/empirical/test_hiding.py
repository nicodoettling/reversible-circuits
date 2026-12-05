#!/usr/bin/env python3
"""Finite exact-K selected-pair falsification; standard library only."""
import argparse
import collections
import hashlib
import importlib.util
import itertools
import json
import math
from pathlib import Path
import platform
import random
import subprocess
import time

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
CORE=ROOT/'experiments/20261204-rewrite-history-attack/roles/routing/core.py'
spec=importlib.util.spec_from_file_location('history_core',CORE)
module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
Core=module.Core


def complete_fibers(core):
    fibers={}
    for r in (2,3,4,5):
        by_product=collections.defaultdict(list)
        for w in itertools.product(range(core.d),repeat=r):
            by_product[core.evaluate(w)].append(w)
        fibers[r]=dict(by_product)
    return fibers


def validate(core,fibers):
    counts=[]; preservation=0
    rng=random.Random(38491)
    for r, buckets in fibers.items():
        assert sum(len(v) for v in buckets.values())==core.d**r
        for product,words in buckets.items():
            options,total=core.fiber_options(words[0])
            assert total==len(words), (r,product,total,len(words))
        # Full set equality on independent, deterministically selected fibers.
        keys=list(buckets)
        for p in rng.sample(keys,min(25,len(keys))):
            opts,total=core.fiber_options(buckets[p][0])
            generated=[l+rr for left,right,_ in opts for l in left for rr in right]
            assert len(generated)==len(set(generated))==len(buckets[p])
            assert set(generated)==set(buckets[p])
            preservation+=len(generated)
        counts.append({'r':r,'words':core.d**r,'fibers':len(buckets)})
    return {'status':'passed','all_fiber_cardinalities':counts,
            'full_set_comparisons':100,'set_members_checked':preservation,
            'sampling':'uniform choice of completely enumerated exact fiber'}


def feature_names(d):
    return ([f'count_{g}' for g in range(d)]+
            [f'quarter_{q}_count_{g}' for q in range(4) for g in range(d)]+
            ['adjacent_repeat','distance2_repeat','first_equals_last','max_gate_count'])


def features(word,d):
    count=[0]*d;quarters=[0]*(4*d);m=len(word)
    for i,g in enumerate(word):
        count[g]+=1;quarters[min(3,(4*i)//m)*d+g]+=1
    return count+quarters+[
        sum(x==y for x,y in zip(word,word[1:])),
        sum(x==y for x,y in zip(word,word[2:])),
        int(word[0]==word[-1]),max(count)]


def fit_stump(train):
    best=None
    for j in range(len(train[0][0])):
        ordered=sorted((f[j],y) for f,y in train)
        n0=sum(y==0 for _,y in ordered);n1=len(ordered)-n0
        left0=left1=0
        options=[(ordered[0][0]-0.5,n1)]
        for i,(v,y) in enumerate(ordered):
            left0+=y==0;left1+=y==1
            if i==len(ordered)-1 or ordered[i+1][0]!=v:
                threshold=v if i==len(ordered)-1 else (v+ordered[i+1][0])/2
                options.append((threshold,left0+n1-left1))
        for threshold,score in options:
            for flip,s in ((False,score),(True,len(train)-score)):
                item=(s,-j,-threshold,not flip,j,threshold,flip)
                if best is None or item[:4]>best[:4]:best=item
    return {'feature':best[4],'threshold':best[5],'flip':best[6],
            'training_accuracy':best[0]/len(train)}


def fit_centroid(train):
    d=len(train[0][0]);n=[0,0];s=[[0.0]*d for _ in range(2)];sq=[0.0]*d
    for f,y in train:
        n[y]+=1
        for j,v in enumerate(f):s[y][j]+=v;sq[j]+=v*v
    means=[[v/n[y] for v in s[y]] for y in range(2)]
    variances=[]
    for j in range(d):
        mu=(s[0][j]+s[1][j])/sum(n)
        variances.append(max(0.1,sq[j]/sum(n)-mu*mu))
    return {'means':means,'variances':variances}


def wilson(success,n):
    z=1.959963984540054;p=success/n;den=1+z*z/n
    mid=(p+z*z/(2*n))/den
    rad=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return [mid-rad,mid+rad]


def evaluate_model(train,test,names):
    stump=fit_stump(train);centroid=fit_centroid(train)
    right_stump=right_centroid=0
    for f,y in test:
        pred=int(f[stump['feature']]>stump['threshold'])^stump['flip']
        right_stump+=pred==y
        distances=[sum((v-centroid['means'][a][j])**2/centroid['variances'][j]
                       for j,v in enumerate(f)) for a in range(2)]
        right_centroid+=int(distances[1]<distances[0])==y
    stump['feature_name']=names[stump['feature']]
    return {'test_n':len(test),'train_n':len(train),'stump':{
        **stump,'successes':right_stump,'accuracy':right_stump/len(test),
        'wilson95':wilson(right_stump,len(test))},'centroid':{
        'successes':right_centroid,'accuracy':right_centroid/len(test),
        'wilson95':wilson(right_centroid,len(test))}}


def run(core,fibers,cases,seeds,train_each,test_each,raw):
    results=[];endpoint_checks=0
    for case_name,w0,w1 in cases:
        m=len(w0);assert len(w1)==m
        endpoint=core.evaluate(w0);assert endpoint==core.evaluate(w1)
        times=[0,m,m*m,4*m*m]
        for master_seed in seeds:
            samples={t:{'train':[],'test':[]} for t in times}
            start=time.perf_counter()
            for label,initial in enumerate((w0,w1)):
                for split,count in (('train',train_each),('test',test_each)):
                    for rep in range(count):
                        # Independent deterministic seeds for every trajectory.
                        seed_text=f'{case_name}|{master_seed}|{label}|{split}|{rep}'
                        seed=int.from_bytes(hashlib.sha256(seed_text.encode()).digest()[:8],'big')
                        rng=random.Random(seed);word=list(initial);last=0
                        for t in times:
                            for _ in range(t-last):
                                if rng.randrange(2)==0:continue
                                r=rng.choice((2,3,4,5));i=rng.randrange(m-r+1)
                                block=tuple(word[i:i+r]);target=core.evaluate(block)
                                word[i:i+r]=(rng.choice(fibers[r][target]) if fibers is not None
                                    else core.fiber_refresh(block,rng))
                            assert core.evaluate(word)==endpoint
                            endpoint_checks+=1
                            samples[t][split].append((features(word,core.d),label))
                            raw.write(json.dumps({'case':case_name,'seed':master_seed,
                                'split':split,'rep':rep,'label':label,'T':t,
                                'word':bytes(word).hex()},separators=(',',':'))+'\n')
                            last=t
            for t in times:
                results.append({'case':case_name,'n':core.n,'m':m,'T':t,
                    'master_seed':master_seed,**evaluate_model(samples[t]['train'],
                    samples[t]['test'],feature_names(core.d))})
            print(json.dumps({'case':case_name,'seed':master_seed,
                              'seconds':time.perf_counter()-start}),flush=True)
    return results,endpoint_checks


def main():
    p=argparse.ArgumentParser();p.add_argument('--train-each',type=int,default=64)
    p.add_argument('--test-each',type=int,default=64);args=p.parse_args()
    started=time.perf_counter();core=Core(3)
    fibers=complete_fibers(core);validation=validate(core,fibers)
    print(json.dumps({'validation':validation}),flush=True)
    a=core.alphabet.index((0,()));b=core.alphabet.index((0,(1,2)))
    c=core.alphabet.index((1,(0,)))
    cases=[('identity16',(a,)*16,(b,)*16),
           ('identity32',(a,)*32,(b,)*32),
           ('nonidentity32',(a,c)+(a,)*30,(a,c)+(b,)*30)]
    seeds=[104729,130363,155921]
    with (HERE/'samples.jsonl').open('w') as raw:
        results,endpoint_checks=run(core,fibers,cases,seeds,
                                    args.train_each,args.test_each,raw)
    output={'status':'completed','scope':'exact finite K chosen-pair tests only',
        'n':3,'alphabet':core.alphabet,'cases':[
            {'name':name,'start0':w0,'start1':w1,'endpoint':core.evaluate(w0).hex()}
            for name,w0,w1 in cases],'seeds':seeds,
        'train_each_label':args.train_each,'test_each_label':args.test_each,
        'kernel':'half hold; uniform r=2,3,4,5; uniform nonwrapping position; uniform exact fiber',
        'validation':validation,'endpoint_checks':endpoint_checks,'results':results,
        'command':'python3 -B experiments/20261204-local-hiding-test/roles/empirical/test_hiding.py',
        'python':platform.python_version(),'dependencies':'stdlib only',
        'git_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'core_sha256':hashlib.sha256(CORE.read_bytes()).hexdigest(),
        'raw_sha256':hashlib.sha256((HERE/'samples.jsonl').read_bytes()).hexdigest(),
        'elapsed_seconds':time.perf_counter()-started}
    (HERE/'results.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({'done':True,'seconds':output['elapsed_seconds'],
                      'endpoint_checks':endpoint_checks}),flush=True)

if __name__=='__main__':main()
