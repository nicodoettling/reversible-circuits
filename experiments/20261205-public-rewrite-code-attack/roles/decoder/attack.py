"""Finite public-code repair attacks; exact NCT table backend, exponential in n."""
import argparse
from collections import defaultdict
from functools import lru_cache
import importlib.util
import json
import math
from pathlib import Path
import platform
import random
import subprocess
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
spec = importlib.util.spec_from_file_location('nct_core', ROOT / 'experiments/20261204-rewrite-history-attack/roles/routing/core.py')
coremod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(coremod)


class Program:
    def __init__(self, core, m, T, rng):
        self.core, self.m = core, m
        b = core.n + math.ceil(math.log2(T)) + math.ceil(math.log2(core.d**5)) + 40
        self.b = b
        self.steps = []
        for _ in range(T):
            if rng.randrange(2) == 0:
                continue
            r = rng.choice((2,3,4,5))
            self.steps.append((rng.randrange(m-r+1), r, rng.getrandbits(b)))
        self.fiber = lru_cache(maxsize=30000)(self._fiber)

    def _fiber(self, r, product):
        c = self.core
        a = r//2
        words = []
        for pinv, left in c.prefixes[a]:
            right = c.buckets[r-a].get(product.translate(pinv))
            if right:
                words.extend(x+y for x in left for y in right)
        words.sort()
        return words, {w:i for i,w in enumerate(words)}

    def apply(self, word, backwards=False):
        w = list(word)
        for i,r,a in reversed(self.steps) if backwards else self.steps:
            block = tuple(w[i:i+r])
            words, ranks = self.fiber(r, self.core.evaluate(block))
            w[i:i+r] = words[(ranks[block] + (-a if backwards else a)) % len(words)]
        return tuple(w)


def mirror_score(w):
    return sum(w[i] != w[-1-i] for i in range(len(w)//2))


def defects(c, word):
    """D_i(g)=prefix_i g y_i prefix_i^-1; sorted edits multiply left-to-right."""
    p = c.identity
    bypos = []
    for i, old in enumerate(word):
        invp = coremod.inverse(p)
        layer = []
        for g in range(c.d):
            if g == old:
                continue
            D = coremod.compose(p, coremod.compose(c.gates[g], coremod.compose(c.gates[old], invp)))
            layer.append((i,g,D,coremod.table(coremod.inverse(D))))
        bypos.append(layer)
        p = coremod.compose(p, c.gates[old])
    return bypos


def repair(c, program, Y, t, candidate_budget=5000):
    started = time.monotonic()
    ds = defects(c,Y)
    target = coremod.inverse(c.evaluate(Y))
    seen = set()
    tested = 0
    pair_iterations = 0
    cap_reached = False
    solution = None

    def accept(edits):
        nonlocal tested, cap_reached, solution
        W = list(Y)
        for i,g in edits:
            W[i] = g
        W = tuple(W)
        if W in seen:
            return False
        seen.add(W)
        assert c.evaluate(W) == c.identity
        tested += 1
        B = program.apply(W, backwards=True)
        if mirror_score(B) == 0:
            assert program.apply(B) == W
            residual = sum(x!=y for x,y in zip(Y,W))
            assert residual <= t
            solution = dict(C=list(B[:len(B)//2]), W=list(W), residual=residual)
            return True
        if tested >= candidate_budget:
            cap_reached = True
            return True
        return False

    # Exact zero/one/two/three-substitution identity repairs, ordered positions.
    if target == c.identity and accept([]):
        return dict(solution=solution, semantic_candidates=tested, capped=cap_reached, pair_iterations=pair_iterations, elapsed=time.monotonic()-started)
    lookup = defaultdict(list)
    for row in ds:
        for i,g,D,_ in row:
            lookup[D].append((i,g))
            if D == target and accept([(i,g)]):
                return dict(solution=solution, semantic_candidates=tested, capped=cap_reached, pair_iterations=pair_iterations, elapsed=time.monotonic()-started)
    if t >= 2:
        for row in ds:
            for j,g,D,invD in row:
                want = coremod.compose(target, coremod.inverse(D))
                for i,gi in lookup.get(want,[]):
                    if i < j and accept([(i,gi),(j,g)]):
                        return dict(solution=solution, semantic_candidates=tested, capped=cap_reached, pair_iterations=pair_iterations, elapsed=time.monotonic()-started)
    if t >= 3:
        # D_i D_j D_k = target, so D_i = target D_k^-1 D_j^-1.
        target_table = coremod.table(target)
        for k,row in enumerate(ds):
            for _,gk,Dk,invDk in row:
                left = coremod.inverse(Dk).translate(target_table)
                left_table = coremod.table(left)
                for earlier in ds[:k]:
                    for j,gj,Dj,invDj in earlier:
                        pair_iterations += 1
                        want = coremod.inverse(Dj).translate(left_table)
                        for i,gi in lookup.get(want,[]):
                            if i < j and accept([(i,gi),(j,gj),(k,gk)]):
                                return dict(solution=solution, semantic_candidates=tested, capped=cap_reached, pair_iterations=pair_iterations, elapsed=time.monotonic()-started)
    return dict(solution=solution, semantic_candidates=tested, capped=cap_reached, pair_iterations=pair_iterations, elapsed=time.monotonic()-started)


def run(n, seed, diagnostics, candidate_budget):
    start = time.monotonic()
    c = coremod.Core(n)
    m = 2*n*n
    T,t = m*m,m//16
    rng = random.Random(seed)
    program = Program(c,m,T,rng)
    half = tuple(rng.randrange(c.d) for _ in range(m//2))
    B = half + half[::-1]
    W = program.apply(B)
    assert program.apply(W, backwards=True) == B
    assert c.evaluate(W) == c.identity
    marked = sorted(rng.sample(range(m),t))
    Y = list(W)
    for i in marked:
        Y[i] = rng.randrange(c.d)
    Y = tuple(Y)
    record = dict(n=n,d=c.d,m=m,T=T,t=t,b=program.b,seed=seed,R=program.steps,C=list(half),W=list(W),Y=list(Y),marked=marked,actual_errors=sum(x!=y for x,y in zip(W,Y)))
    invY = program.apply(Y, backwards=True)
    record['inverse_baseline_score'] = mirror_score(invY)
    record['inverse_true_hamming'] = sum(x!=y for x,y in zip(invY,B))
    record['oracle_single_repairs'] = []
    for i in marked:
        if Y[i] == W[i]:
            continue
        Z = list(Y)
        Z[i] = W[i]
        invZ = program.apply(Z, backwards=True)
        record['oracle_single_repairs'].append(dict(position=i,score=mirror_score(invZ),true_hamming=sum(x!=y for x,y in zip(invZ,B))))
    record['random_repair_scores'] = []
    for _ in range(diagnostics):
        Z = list(Y)
        i = rng.randrange(m)
        g = rng.randrange(c.d)
        Z[i] = g
        record['random_repair_scores'].append(dict(position=i,gate=g,score=mirror_score(program.apply(Z,backwards=True))))
    record['attack'] = repair(c,program,Y,t,candidate_budget)
    record['attack']['recovered_original'] = bool(record['attack']['solution'] and record['attack']['solution']['W'] == list(W))
    record['elapsed'] = time.monotonic()-start
    record['cache'] = str(program.fiber.cache_info())
    return record


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--n',type=int,default=4)
    p.add_argument('--seeds',type=int,nargs='+',default=[2317,4049,6121])
    p.add_argument('--diagnostics',type=int,default=8)
    p.add_argument('--candidate-budget',type=int,default=5000)
    p.add_argument('--output',default='results.jsonl')
    args = p.parse_args()
    path = HERE / args.output
    metadata = dict(kind='metadata',commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),python=platform.python_version(),command='python3 '+' '.join(__import__('sys').argv),dependencies='standard library only',backend='full 2^n permutation tables; finite diagnostics only')
    with path.open('w') as f:
        f.write(json.dumps(metadata)+'\n')
        f.flush()
        for seed in args.seeds:
            r = run(args.n,seed,args.diagnostics,args.candidate_budget)
            f.write(json.dumps(r)+'\n')
            f.flush()
            print(json.dumps({k:r[k] for k in ('n','seed','actual_errors','inverse_baseline_score','elapsed')} | {'attack':{k:v for k,v in r['attack'].items() if k!='solution'}}),flush=True)


if __name__ == '__main__':
    main()
