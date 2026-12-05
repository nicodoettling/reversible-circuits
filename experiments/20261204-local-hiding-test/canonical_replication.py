"""Fresh held-out replication of frozen canonical-pair threshold attacks."""
import hashlib
import json
import platform
import random
import subprocess
import time
from pathlib import Path
import canonical_test as base


def main():
    started = time.perf_counter()
    source = base.OUT / 'canonical-results.json'
    initial = json.loads(source.read_text())
    c = base.core.Core(initial['n'])
    starts = initial['starts']
    classifiers = {r['T']:r for r in initial['classification']}
    hits = {t:0 for t in classifiers}
    endpoint = c.evaluate(starts[0])
    records = 0
    per_class = 512
    with (base.OUT/'canonical-replication-raw.jsonl').open('w') as stream:
        for rep in range(per_class):
            for label in (0,1):
                seed = 99300000 + 100*rep + label
                rng = random.Random(seed)
                word = list(starts[label])
                for step in range(1,max(classifiers)+1):
                    if rng.randrange(2):
                        r = rng.choice((2,3,4,5))
                        pos = rng.randrange(17-r)
                        old = tuple(word[pos:pos+r])
                        new = c.fiber_refresh(old,rng)
                        assert c.evaluate(old)==c.evaluate(new)
                        word[pos:pos+r] = new
                    if step in classifiers:
                        model = classifiers[step]
                        f = base.features(word,c.alphabet,starts)
                        pred = int(f[model['feature']] > model['threshold']) ^ model['direction']
                        hits[step] += pred == label
                        assert c.evaluate(word) == endpoint
                        row = {'rep':rep,'label':label,'seed':seed,'T':step,
                               'word':word[:],'prediction':pred,'endpoint_ok':True}
                        stream.write(json.dumps(row)+'\n')
                        records += 1
            if rep % 64 == 63:
                stream.flush()
                print(json.dumps({'completed_per_class':rep+1,
                                  'elapsed_seconds':time.perf_counter()-started}),flush=True)
    report = {'status':'passed','command':'python3 -B experiments/20261204-local-hiding-test/canonical_replication.py',
              'repository_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=base.ROOT,text=True).strip(),
              'python':platform.python_version(),'dependencies':'standard library only',
              'classifiers':'Frozen from canonical-results.json; no new feature/threshold selection',
              'training_source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'n':5,'m':16,'runs':2*per_class,'snapshots':records,
              'classification':[{'T':t,'test_success':h,'test_total':2*per_class,
                                 'test_accuracy':h/(2*per_class),
                                 'wilson_95':base.wilson(h,2*per_class)} for t,h in hits.items()],
              'elapsed_seconds':time.perf_counter()-started,
              'limitations':'One finite chosen pair, simple frozen attacks, correlated time snapshots; no asymptotic security implication'}
    (base.OUT/'canonical-replication-results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report['classification']),flush=True)


if __name__ == '__main__':
    main()
