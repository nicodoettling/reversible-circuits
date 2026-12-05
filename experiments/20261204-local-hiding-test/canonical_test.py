"""Exact small canonical-lift chosen-pair test, not asymptotic security evidence."""
import argparse
import hashlib
import importlib.util
import json
import math
import platform
import random
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent


def module(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


core = module('history_core', 'experiments/20261204-rewrite-history-attack/roles/routing/core.py')
compiler = module('canonical_compiler', 'experiments/20261204-mixing-crypto-building-blocks/check_compiler.py')


def features(word, alphabet, starts):
    d = len(alphabet)
    counts = [0] * d
    quarters = [[0] * 3 for _ in range(4)]
    for i, g in enumerate(word):
        counts[g] += 1
        quarters[min(3, 4*i//len(word))][len(alphabet[g][1])] += 1
    positional = [int(g == h) for start in starts for g, h in zip(word, start)]
    return counts + [x for q in quarters for x in q] + positional + [
        sum(word[i] == word[i+1] for i in range(len(word)-1)),
        sum(word[i] == word[-i-1] for i in range(len(word)//2)),
        sum(word[i:i+2] == word[i+2:i+4] for i in range(len(word)-3)),
    ]


def wilson(success, total):
    p = success / total
    z = 1.959963984540054
    denom = 1 + z*z/total
    center = (p+z*z/(2*total))/denom
    half = z*math.sqrt(p*(1-p)/total + z*z/(4*total*total))/denom
    return [center-half, center+half]


def classify(rows):
    result = []
    for t in sorted({r['T'] for r in rows}):
        train = [r for r in rows if r['T'] == t and r['split'] == 'train']
        test = [r for r in rows if r['T'] == t and r['split'] == 'test']
        # Train one threshold attack, with feature and direction selected only
        # from training data. Independent held-out seeds are never optimized.
        best = None
        for j in range(len(train[0]['features'])):
            vals = sorted({r['features'][j] for r in train})
            for threshold in vals:
                for direction in (0, 1):
                    good = sum((int(r['features'][j] > threshold) ^ direction) == r['label'] for r in train)
                    candidate = (good, -j, -threshold, -direction)
                    if best is None or candidate > best[0]:
                        best = (candidate, j, threshold, direction)
        _, j, threshold, direction = best
        hits = sum((int(r['features'][j] > threshold) ^ direction) == r['label'] for r in test)
        result.append({'T':t,'attack':'training_selected_single_threshold',
                       'feature':j,'threshold':threshold,'direction':direction,
                       'train_success':best[0][0], 'train_total':len(train),
                       'test_success':hits,'test_total':len(test),
                       'test_accuracy':hits/len(test),'wilson_95':wilson(hits,len(test))})
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--per-class-split', type=int, default=32)
    args = parser.parse_args()
    started = time.perf_counter()
    c = core.Core(5)
    lookup = {g:i for i,g in enumerate(c.alphabet)}
    # Compiler lists execution order; reverse for rightmost-first word notation.
    gates = [compiler.compile_oracle(1,1,[],0),
             compiler.compile_oracle(1,1,[('and',(0,0))],1)]
    words = [tuple(lookup[(target, tuple(sorted(controls)))]
                   for controls,target in reversed(gs)) for gs in gates]
    starts = [w + (0,0)*((16-len(w))//2) for w in words]
    assert [len(w) for w in words] == [8,12]
    assert all(len(w)==16 for w in starts)
    assert c.evaluate(starts[0]) == c.evaluate(starts[1])
    expected = bytes(x ^ ((x & 1) << 2) if not (x & 2) else x for x in range(32))
    assert c.evaluate(starts[0]) == expected
    rows = []
    times = (16,256,1024)
    with (OUT / 'canonical-raw.jsonl').open('w') as stream:
        for split_id, split in enumerate(('train','test')):
            for rep in range(args.per_class_split):
                for label in (0,1):
                    seed = 87200000 + 100000*split_id + 100*rep + label
                    rng = random.Random(seed)
                    word = list(starts[label])
                    refreshes = changes = 0
                    for step in range(1,max(times)+1):
                        if rng.randrange(2):
                            r = rng.choice((2,3,4,5))
                            pos = rng.randrange(17-r)
                            old = tuple(word[pos:pos+r])
                            new = c.fiber_refresh(old,rng)
                            # Verify every proposed update, not only endpoints.
                            assert c.evaluate(old) == c.evaluate(new)
                            word[pos:pos+r] = new
                            refreshes += 1
                            changes += old != new
                        if step in times:
                            assert c.evaluate(word) == expected
                            row = {'n':5,'m':16,'T':step,'label':label,'split':split,
                                   'rep':rep,'seed':seed,'word':word[:],
                                   'features':features(word,c.alphabet,starts),
                                   'refreshes':refreshes,'changes':changes,'endpoint_ok':True}
                            rows.append(row)
                            stream.write(json.dumps(row)+'\n')
                            stream.flush()
                if rep % 8 == 7:
                    print(json.dumps({'split':split,'completed_per_class':rep+1,
                                      'elapsed_seconds':time.perf_counter()-started}),flush=True)
    result = {'status':'passed','scope':'Finite exact K for a canonical compiled equivalent pair',
              'command':f'python3 -B experiments/20261204-local-hiding-test/canonical_test.py --per-class-split {args.per_class_split}',
              'repository_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
              'python':platform.python_version(),'dependencies':'standard library only',
              'n':5,'m':16,'source_lengths':[8,12],'source_functions':['x','x AND x'],
              'starts':starts,'alphabet':c.alphabet,'times':times,
              'runs':4*args.per_class_split,'snapshots':len(rows),
              'source_hashes':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in (Path(__file__),Path(core.__file__),Path(compiler.__file__))},
              'classification':classify(rows), 'elapsed_seconds':time.perf_counter()-started,
              'limitations':['n=5 finite test; full-permutation backend exponential in n',
                             'Three correlated time snapshots; confidence intervals not simultaneous',
                             'One chosen pair; no proof of mixing or computational hiding']}
    (OUT / 'canonical-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result['classification']),flush=True)


if __name__ == '__main__':
    main()
