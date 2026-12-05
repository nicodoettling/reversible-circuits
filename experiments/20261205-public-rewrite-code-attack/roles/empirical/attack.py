"""Finite heldout attacks on the actual frozen public noisy rewrite code."""
import argparse
from collections import Counter, OrderedDict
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

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
spec = importlib.util.spec_from_file_location('rewrite_core', ROOT / 'experiments/20261204-rewrite-history-attack/roles/routing/core.py')
core_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core_module)


class Encoder:
    def __init__(self, n, cache_limit=40000):
        self.core = core_module.Core(n)
        self.n = n
        self.d = self.core.d
        self.m = 2*n*n
        self.T = self.m*self.m
        self.t = self.m//16
        self.b = n+(self.T-1).bit_length()+(self.d**5-1).bit_length()+40
        self.cache = OrderedDict()
        self.cache_limit = cache_limit

    def fiber(self, block):
        key = (len(block), self.core.evaluate(block))
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        options, total = self.core.fiber_options(block)
        words = sorted(a+b for left, right, _ in options for a in left for b in right)
        assert len(words) == total
        value = (words, {w:i for i,w in enumerate(words)})
        self.cache[key] = value
        if len(self.cache) > self.cache_limit:
            self.cache.popitem(last=False)
        return value

    def program(self, seed):
        rng = random.Random(seed)
        steps = []
        for _ in range(self.T):
            if not rng.randrange(2):
                steps.append(None)
            else:
                r = rng.choice((2,3,4,5))
                steps.append((rng.randrange(self.m-r+1), r, rng.getrandbits(self.b)))
        return steps

    def apply(self, steps, word, backwards=False):
        word = list(word)
        for step in (reversed(steps) if backwards else steps):
            if step is None:
                continue
            i,r,a = step
            block = tuple(word[i:i+r])
            fiber, ranks = self.fiber(block)
            word[i:i+r] = fiber[(ranks[block]+(-a if backwards else a)) % len(fiber)]
        return tuple(word)

    def syntax(self, word, prefix=''):
        counts = Counter(word)
        out = {
            'odd_count':sum(v%2 for v in counts.values()),
            'distinct':len(counts),
            'equal_pairs':sum(v*(v-1)//2 for v in counts.values()),
            'adjacent_repeats':sum(a==b for a,b in zip(word, word[1:])),
            'mirror_matches':sum(word[i]==word[-i-1] for i in range(len(word)//2)),
            'not_count':sum(len(self.core.alphabet[g][1])==0 for g in word),
            'cnot_count':sum(len(self.core.alphabet[g][1])==1 for g in word),
        }
        out['not_parity']=out['not_count']%2
        out['cnot_parity']=out['cnot_count']%2
        return {prefix+k:v for k,v in out.items()}

    def endpoint(self, word):
        p = self.core.evaluate(word)
        visited = set()
        cycles = []
        for x in range(len(p)):
            if x in visited:
                continue
            at=x
            length=0
            while at not in visited:
                visited.add(at)
                length+=1
                at=p[at]
            cycles.append(length)
        return {
            'endpoint_fixed':sum(v==1 for v in cycles),
            'endpoint_two_cycles':sum(v==2 for v in cycles),
            'endpoint_cycles':len(cycles),
            'endpoint_largest_cycle':max(cycles),
            'endpoint_zero_fixed':int(p[0]==0),
            'endpoint_zero_weight':p[0].bit_count(),
            'endpoint_low_weight_fixed':sum(p[x]==x for x in range(len(p)) if x.bit_count()<=1),
            'endpoint_bit_agreements':sum(self.n-(x^p[x]).bit_count() for x in range(len(p))),
        }

    def sample(self, seed, label, split, no_inverse=False):
        rng = random.Random(seed)
        program_seed = rng.getrandbits(128)
        steps = self.program(program_seed)
        metadata = dict(n=self.n,m=self.m,T=self.T,t=self.t,d=self.d,b=self.b,
                        seed=seed,program_seed=program_seed,label=label,split=split)
        if label:
            half = tuple(rng.randrange(self.d) for _ in range(self.m//2))
            base = half+half[::-1]
            clean = self.apply(steps, base)
            assert self.core.evaluate(clean)==self.core.identity
            noisy = list(clean)
            positions = rng.sample(range(self.m), self.t)
            for position in positions:
                noisy[position]=rng.randrange(self.d)
            word=tuple(noisy)
            metadata.update(clean=list(clean),base=list(base),noise_positions=positions,
                            actual_errors=sum(a!=b for a,b in zip(clean,word)))
        else:
            word=tuple(rng.randrange(self.d) for _ in range(self.m))
        inverse=None if no_inverse else self.apply(steps,word,backwards=True)
        if inverse is not None:
            assert self.core.evaluate(inverse)==self.core.evaluate(word)
        metadata.update(word=list(word),inverse=None if inverse is None else list(inverse),
                        program_sha256=hashlib.sha256(json.dumps(steps,separators=(',',':')).encode()).hexdigest())
        metadata['features'] = {**self.syntax(word),**({} if inverse is None else self.syntax(inverse,'inverse_')),**self.endpoint(word)}
        return metadata


def validate(n):
    small = Encoder(2)
    count=0
    for r in (2,3,4,5):
        buckets={}
        for word in itertools.product(range(small.d),repeat=r):
            buckets.setdefault(small.core.evaluate(word),[]).append(word)
        for fiber in buckets.values():
            got,ranks=small.fiber(fiber[0])
            assert got==fiber
            assert all(ranks[w]==j for j,w in enumerate(fiber))
            count+=len(fiber)
    enc=Encoder(n)
    rng=random.Random(92017+n)
    checked=0
    all_short_words=0
    for r in (2,3):
        # Full product buckets are independently assembled from direct words.
        # Comparing every bucket tests both fiber completeness and lex ranking.
        direct={}
        for word in itertools.product(range(enc.d),repeat=r):
            direct.setdefault(enc.core.evaluate(word),[]).append(word)
        for expected in direct.values():
            actual,ranks=enc.fiber(expected[0])
            assert actual==expected
            all_short_words+=len(expected)
    for r in (2,3,4,5):
        for _ in range(3):
            block=tuple(rng.randrange(enc.d) for _ in range(r))
            fiber,ranks=enc.fiber(block)
            target=enc.core.evaluate(block)
            assert block in ranks
            assert len(set(fiber))==len(fiber)
            assert all(enc.core.evaluate(w)==target for w in fiber)
            checked+=len(fiber)
    for seed in (501,907,1201):
        program=enc.program(seed)
        word=tuple(rng.randrange(enc.d) for _ in range(enc.m))
        image=enc.apply(program,word)
        assert enc.apply(program,image,True)==word
        assert enc.core.evaluate(image)==enc.core.evaluate(word)
    return {'exhaustive_n2_words':count,'n':n,'complete_r2_r3_words':all_short_words,'sampled_fiber_words':checked,'full_roundtrips':3}


def train_stumps(records):
    features=sorted(records[0]['features'])
    stumps=[]
    for feature in features:
        values=sorted({r['features'][feature] for r in records})
        best=None
        for threshold in [values[0]-1]+values:
            for direction in (1,-1):
                hits=sum((int(r['features'][feature]>threshold) if direction==1 else int(r['features'][feature]<=threshold))==r['label'] for r in records)
                candidate=(hits,-abs(threshold),direction,threshold)
                if best is None or candidate>best:
                    best=candidate
        hits,_,direction,threshold=best
        stumps.append(dict(feature=feature,threshold=threshold,direction=direction,train_hits=hits,train_total=len(records)))
    return sorted(stumps,key=lambda s:(-s['train_hits'],s['feature']))


def evaluate(stump,records):
    hits=sum((int(r['features'][stump['feature']]>stump['threshold']) if stump['direction']==1 else int(r['features'][stump['feature']]<=stump['threshold']))==r['label'] for r in records)
    n=len(records)
    z=1.959963984540054
    phat=hits/n
    denominator=1+z*z/n
    center=(phat+z*z/(2*n))/denominator
    radius=z*math.sqrt(phat*(1-phat)/n+z*z/(4*n*n))/denominator
    return dict(hits=hits,total=n,accuracy=phat,wilson95=[center-radius,center+radius])


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--n',type=int,required=True)
    parser.add_argument('--train-per-class',type=int,default=32)
    parser.add_argument('--test-per-class',type=int,default=64)
    parser.add_argument('--run',default='main')
    parser.add_argument('--seed-offset',type=int,default=0)
    parser.add_argument('--models',type=Path)
    parser.add_argument('--no-inverse',action='store_true')
    args=parser.parse_args()
    started=time.perf_counter()
    validation=validate(args.n)
    print(json.dumps({'validation':validation,'elapsed':time.perf_counter()-started}),flush=True)
    enc=Encoder(args.n)
    records=[]
    path=HERE/f'{args.run}-n{args.n}.jsonl'
    models=json.loads(args.models.read_text()) if args.models else None
    with path.open('w') as stream:
        for split,seedbase,perclass in [('train',431000,args.train_per_class),('test_a',892000,args.test_per_class),('test_b',1463000,args.test_per_class)]:
            for index in range(perclass):
                for label in (0,1):
                    seed=10**10*args.n+args.seed_offset+seedbase+2*index+label
                    rec=enc.sample(seed,label,split,args.no_inverse)
                    records.append(rec)
                    stream.write(json.dumps(rec,separators=(',',':'))+'\n')
                    stream.flush()
                if index%16==15:
                    print(json.dumps({'n':args.n,'split':split,'pairs':index+1,'elapsed':time.perf_counter()-started,'cache':len(enc.cache)}),flush=True)
            if split=='train':
                if models is None:
                    models=train_stumps([r for r in records if r['split']=='train'])
                (HERE/f'{args.run}-n{args.n}-models.json').write_text(json.dumps(models,indent=2)+'\n')
                print(json.dumps({'top_training_stumps':models[:5]}),flush=True)
            else:
                subset=[r for r in records if r['split']==split]
                print(json.dumps({'n':args.n,'split':split,'top_model':models[0],'evaluation':evaluate(models[0],subset)}),flush=True)
    summary={
        'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'python':platform.python_version(),'dependencies':'Python standard library only',
        'command':f'python3 {Path(__file__).relative_to(ROOT)} --n {args.n} --train-per-class {args.train_per_class} --test-per-class {args.test_per_class} --run {args.run} --seed-offset {args.seed_offset}'+(f' --models {args.models}' if args.models else '')+(' --no-inverse' if args.no_inverse else ''),
        'validation':validation,'elapsed_seconds':time.perf_counter()-started,
        'parameters':{'n':args.n,'m':enc.m,'T':enc.T,'t':enc.t,'d':enc.d,'b':enc.b},
        'models':[]}
    for model in models:
        summary['models'].append({**model,**{split:evaluate(model,[r for r in records if r['split']==split]) for split in ('test_a','test_b')},'test_combined':evaluate(model,[r for r in records if r['split']!='train'])})
    (HERE/f'{args.run}-n{args.n}-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps({'summary_written':True,'elapsed_seconds':summary['elapsed_seconds']}),flush=True)


if __name__=='__main__':
    main()
