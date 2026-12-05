#!/usr/bin/env python3
"""Fresh-seed replication and n=4 exact-MITM pilot; no changed sampler."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import time
import test_hiding as h

p=argparse.ArgumentParser();p.add_argument('mode',choices=('confirm','n4'));args=p.parse_args()
started=time.perf_counter();c=h.Core(3 if args.mode=='confirm' else 4)
a=c.alphabet.index((0,()));b=c.alphabet.index((0,(1,2)));d=c.alphabet.index((1,(0,)))
if args.mode=='confirm':
    fibers=h.complete_fibers(c)
    cases=[('identity16-fresh',(a,)*16,(b,)*16)]
    train_each=128;test_each=512;seeds=[32452843,32452867,32452889]
    validation={'reused_full_fiber_method':True}
else:
    fibers=None
    # Each refreshed word is checked by run at every snapshot. Existing
    # core.validate additionally checks full length<=3 tables and exact r<=5
    # endpoint preservation at n=1..4; r<=5 exhaustive fibers done in n3 suite.
    validation=h.module.validate()
    cases=[('identity16-n4',(a,)*16,(b,)*16),
           ('nonidentity32-n4',(a,d)+(a,)*30,(a,d)+(b,)*30)]
    train_each=64;test_each=64;seeds=[104729,130363,155921]
rawpath=h.HERE/(args.mode+'-samples.jsonl')
with rawpath.open('w') as raw:
    results,checks=h.run(c,fibers,cases,seeds,train_each,test_each,raw)
out={'status':'completed','mode':args.mode,'n':c.n,'seeds':seeds,
    'train_each_label':train_each,'test_each_label':test_each,
    'cases':[{'name':name,'start0':w0,'start1':w1,'endpoint':c.evaluate(w0).hex()}
             for name,w0,w1 in cases],
    'kernel':'half hold; uniform r=2,3,4,5; uniform nonwrapping window; uniform exact fiber',
    'validation':validation,'endpoint_checks':checks,'results':results,
    'command':'python3 -B experiments/20261204-local-hiding-test/roles/empirical/additional.py '+args.mode,
    'python':platform.python_version(),'dependencies':'stdlib only',
    'git_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=h.ROOT,text=True).strip(),
    'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'main_script_sha256':hashlib.sha256(Path(h.__file__).read_bytes()).hexdigest(),
    'core_sha256':hashlib.sha256(h.CORE.read_bytes()).hexdigest(),
    'raw_sha256':hashlib.sha256(rawpath.read_bytes()).hexdigest(),
    'elapsed_seconds':time.perf_counter()-started}
(h.HERE/(args.mode+'-results.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'done':True,'mode':args.mode,'seconds':out['elapsed_seconds']}),flush=True)
