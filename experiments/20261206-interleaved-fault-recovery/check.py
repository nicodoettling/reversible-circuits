"""Finite interleaved-fault audit; no external dependencies. See plan.md."""
from collections import Counter
import hashlib
import importlib.util
import itertools
import json
import math
from pathlib import Path
import platform
import random
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ENCODER_PATH = ROOT / 'experiments/20261205-public-rewrite-code-attack/roles/empirical/attack.py'
spec = importlib.util.spec_from_file_location('existing_encoder', ENCODER_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
Encoder = module.Encoder
compose, inverse = module.core_module.compose, module.core_module.inverse


def scalar(core, word):
    out = []
    for x in range(1 << core.n):
        z = x
        for g in reversed(word):
            target, controls = core.alphabet[g]
            if all((z >> c) & 1 for c in controls):
                z ^= 1 << target
        out.append(z)
    return bytes(out)


def replay(enc, steps, source, events):
    events = tuple(tuple(e) for e in events)
    assert len({(s, i) for s, i, _ in events}) == len(events)
    assert all(0 <= s < len(steps)-1 and 0 <= i < enc.m and 0 <= g < enc.d
               for s, i, g in events)
    at = {}
    for s, i, g in events:
        at.setdefault(s, []).append((i, g))
    w = tuple(source)
    for s, step in enumerate(steps):
        w = list(enc.apply([step], w))
        for i, g in at.get(s, []):
            w[i] = g
        w = tuple(w)
    return w


def mirror_distance(word):
    return sum(word[i] != word[-1-i] for i in range(len(word)//2))


def decode_one(enc, steps, target):
    """Complete for <=1 fault. Failure for larger budgets is not hardness."""
    direct = enc.apply(steps, target, True)
    if mirror_distance(direct) == 0:
        return dict(source=direct, events=[], semantic_candidates=0)
    lookup = {g:i for i,g in enumerate(enc.core.gates)}
    w, tested = tuple(target), 0
    for s in range(len(steps)-1, -1, -1):
        if s < len(steps)-1:
            pinv = inverse(enc.core.evaluate(w))
            prefix = enc.core.identity
            for i, y in enumerate(w):
                # eval(w)=A y B; the required repair is A^-1 eval(w)^-1 A y.
                needed = compose(inverse(prefix), compose(pinv, compose(prefix, enc.core.gates[y])))
                if needed in lookup:
                    repaired = list(w)
                    repaired[i] = lookup[needed]
                    tested += 1
                    source = enc.apply(steps[:s+1], repaired, True)
                    if mirror_distance(source) == 0:
                        events = [(s, i, y)]
                        assert replay(enc, steps, source, events) == tuple(target)
                        return dict(source=source, events=events, semantic_candidates=tested)
                prefix = compose(prefix, enc.core.gates[y])
        w = enc.apply([steps[s]], w, True)
    return dict(source=None, events=None, semantic_candidates=tested)


def tiny(seed):
    started = time.monotonic()
    enc = Encoder(2)
    enc.m, enc.T, enc.b = 4, 32, 64
    rng = random.Random(seed)
    steps = []
    for _ in range(enc.T):
        if rng.randrange(2):
            r = rng.choice((2, 3, 4))
            steps.append((rng.randrange(enc.m-r+1), r, rng.getrandbits(enc.b)))
        else:
            steps.append(None)
    words = list(itertools.product(range(enc.d), repeat=enc.m))
    sources = [w for w in words if w == w[::-1]]
    clean = {enc.apply(steps, w) for w in sources}
    # Distinct-position replacements after one update form an exact Hamming
    # transform. Process coordinates once, preventing duplicate (time,slot).
    dist = {w:(0, w, ()) for w in sources}
    midpoint = len(steps)//2-1
    middle_cost = None
    for s, step in enumerate(steps):
        images = {w:enc.apply([step], w) for w in words}
        assert len(set(images.values())) == len(words)
        for w, v in images.items():
            assert enc.apply([step], v, True) == w
            assert scalar(enc.core, w) == scalar(enc.core, v)
        dist = {images[w]:cert for w, cert in dist.items()}
        if s == len(steps)-1:
            continue
        for i in range(enc.m):
            nxt = dict(dist)
            for w, (cost, source, events) in dist.items():
                for g in range(enc.d):
                    if w[i] == g:
                        continue
                    v = w[:i]+(g,)+w[i+1:]
                    if v not in nxt or cost+1 < nxt[v][0]:
                        nxt[v] = (cost+1, source, events+((s, i, g),))
            dist = nxt
        if s == midpoint:
            middle_cost = {w:v[0] for w,v in dist.items()}
    assert len(dist) == len(words)
    terminal = {w:min(sum(a != b for a,b in zip(w,c)) for c in clean) for w in words}
    # Independent exhaustive enumeration of all supported one-fault histories.
    one = set(clean)
    enumerated = 0
    for source in sources:
        prefixes = []
        w = source
        for step in steps:
            w = enc.apply([step], w)
            prefixes.append(w)
        for s in range(len(steps)-1):
            for i in range(enc.m):
                for g in range(enc.d):
                    w = prefixes[s][:i]+(g,)+prefixes[s][i+1:]
                    one.add(enc.apply(steps[s+1:], w))
                    enumerated += 1
    assert one == {w for w,v in dist.items() if v[0] <= 1}
    counterexamples = []
    rows = []
    for w in words:
        cost, source, events = dist[w]
        assert cost == len(events)
        assert source == source[::-1]
        assert replay(enc, steps, source, events) == w
        assert scalar(enc.core, w) == enc.core.evaluate(w)
        row = dict(target=w, minimum_interleaved_faults=cost,
                   minimum_terminal_faults=terminal[w], source=source, events=events)
        rows.append(row)
        if cost == 1 and terminal[w] > 1:
            counterexamples.append(row)
    # Separate bidirectional minimum-cost check, not original-source recovery.
    selected = [words[0], max(words, key=lambda w:dist[w][0])]
    if counterexamples:
        selected.append(tuple(counterexamples[0]['target']))
    mitm = []
    for target in selected:
        back = {target:0}
        for s in range(len(steps)-1, midpoint, -1):
            if s < len(steps)-1:
                for i in range(enc.m):
                    nxt = dict(back)
                    for w,cost in back.items():
                        for g in range(enc.d):
                            v = w[:i]+(g,)+w[i+1:]
                            if cost+int(g != w[i]) < nxt.get(v, enc.m*enc.T):
                                nxt[v] = cost+int(g != w[i])
                    back = nxt
            back = {enc.apply([steps[s]],w,True):cost for w,cost in back.items()}
        best = min(cost+back[w] for w,cost in middle_cost.items() if w in back)
        assert best == dist[target][0]
        mitm.append(dict(target=target,minimum=best,matched=True))
    return dict(kind='tiny_exhaustive', seed=seed, n=2, d=enc.d, m=4, T=32,
                program=steps, sources=len(sources), endpoints=len(words),
                interleaved_histogram=dict(Counter(v[0] for v in dist.values())),
                terminal_histogram=dict(Counter(terminal.values())),
                one_fault_histories_enumerated=enumerated,
                strict_neighborhood_counterexamples=len(counterexamples),
                example=counterexamples[0] if counterexamples else None,
                certificates=rows,meet_in_middle_checks=mitm,
                elapsed_seconds=time.monotonic()-started)


def candidate(n, seed, budget=None):
    started = time.monotonic()
    enc = Encoder(n)
    rng = random.Random(seed)
    program_seed = rng.getrandbits(128)
    steps = enc.program(program_seed)
    half = tuple(rng.randrange(enc.d) for _ in range(enc.m//2))
    source = half+half[::-1]
    budget = enc.t if budget is None else budget
    slots = sorted(rng.sample(range((enc.T-1)*enc.m), budget))
    events = [(j//enc.m, j%enc.m, rng.randrange(enc.d)) for j in slots]
    target = replay(enc, steps, source, events)
    clean = enc.apply(steps, source)
    inv = enc.apply(steps, target, True)
    assert scalar(enc.core, source) == scalar(enc.core, clean) == enc.core.identity
    assert scalar(enc.core, target) == enc.core.evaluate(target)
    assert enc.apply(steps, clean, True) == source
    result = decode_one(enc, steps, target)
    if budget <= 1:
        assert result['source'] is not None
    if result['source'] is not None:
        assert replay(enc, steps, result['source'], result['events']) == target
    # One fault's inverse light cone is observable without recovering faults.
    singleton_inverse_distances = []
    for event in events:
        one = replay(enc, steps, source, [event])
        oneinv = enc.apply(steps, one, True)
        singleton_inverse_distances.append(sum(a!=b for a,b in zip(oneinv,source)))
    L = (enc.T-1)*enc.m
    upper_log2 = -enc.m/2*math.log2(enc.d) + math.log2(budget+1) + budget*math.log2(L*enc.d)
    endpoint = enc.endpoint(target)
    assert ((1 << n)-endpoint['endpoint_cycles'])%2 == 0
    touched = {x for g in target for x in (enc.core.alphabet[g][0], *enc.core.alphabet[g][1])}
    semantic_checks = dict(sign=1,moved_points=(1 << n)-endpoint['endpoint_fixed'],
                           standard_character=endpoint['endpoint_fixed']-1,
                           two_subset_permutation_character=math.comb(endpoint['endpoint_fixed'],2)+endpoint['endpoint_two_cycles'],
                           literal_wire_support=len(touched))
    return dict(kind='candidate_finite', n=n, d=enc.d, m=enc.m, T=enc.T,b=enc.b,
                seed=seed, program_seed=program_seed, tested_fault_budget=budget,
                candidate_fault_budget=enc.t, source=source, events=events, target=target,
                program_sha256=hashlib.sha256(json.dumps(steps,separators=(',',':')).encode()).hexdigest(),
                clean_target_hamming=sum(a!=b for a,b in zip(clean,target)),
                inverse_source_hamming=sum(a!=b for a,b in zip(inv,source)),
                inverse_mirror_distance=mirror_distance(inv),
                single_fault_inverse_hamming=singleton_inverse_distances,
                syntax=enc.syntax(target), endpoint=endpoint,semantic_checks=semantic_checks,
                null_volume_log2_upper_bound=upper_log2,
                zero_one_decoder=result, elapsed_seconds=time.monotonic()-started)


def commuting(seed):
    # Alphabet: NOT on 32 different wires, hence all pairs commute.
    rng = random.Random(seed)
    d,m,T,t = 32,64,256,16
    steps = [rng.randrange(m-1) for _ in range(T)]
    def apply(w, seq):
        w = list(w)
        for i in seq:
            w[i], w[i+1] = w[i+1], w[i]
        return tuple(w)
    def run(source, events):
        bytime = {}
        for s,i,g in events:
            bytime.setdefault(s, []).append((i,g))
        w = source
        for s,i in enumerate(steps):
            w = list(apply(w,[i]))
            for pos,g in bytime.get(s,[]):
                w[pos]=g
            w=tuple(w)
        return w
    half=tuple(rng.randrange(d) for _ in range(m//2))
    source=half+half[::-1]
    events=[(j//m,j%m,rng.randrange(d)) for j in sorted(rng.sample(range((T-1)*m),t))]
    target=run(source,events)
    w=apply(target,reversed(steps))
    recovered=w[:m//2]+w[:m//2][::-1]
    # Move every necessary correction to the first admissible fault layer.
    desired=apply(w,steps[:1])
    base=apply(recovered,steps[:1])
    edits=[(0,i,g) for i,(old,g) in enumerate(zip(base,desired)) if old!=g]
    assert len(edits)==mirror_distance(w)<=t
    assert run(recovered,edits)==target
    return dict(kind='commuting_attack',seed=seed,d=d,m=m,T=T,t=t,
                source=source,events=events,target=target,program=steps,
                recovered_source=recovered,recovered_events=edits,verified=True)


def main():
    manifest=dict(kind='manifest',python=platform.python_version(), dependencies='standard library only',
                  commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
                  command='python3 -B '+' '.join(sys.argv),
                  imported_encoder=str(ENCODER_PATH.relative_to(ROOT)),
                  encoder_sha256=hashlib.sha256(ENCODER_PATH.read_bytes()).hexdigest(),
                  backend='full 2^n permutation tables, finite diagnostic only')
    with (HERE/'results.jsonl').open('w') as f:
        def emit(row):
            f.write(json.dumps(row,sort_keys=True)+'\n')
            f.flush()
            print(json.dumps({k:v for k,v in row.items() if k in
                  ('kind','seed','n','tested_fault_budget','interleaved_histogram','terminal_histogram',
                   'strict_neighborhood_counterexamples','inverse_mirror_distance','elapsed_seconds')}
                  | ({'decoded':row['zero_one_decoder']['source'] is not None} if 'zero_one_decoder' in row else {})),flush=True)
        emit(manifest)
        for seed in (7601,7602,7603):
            emit(tiny(seed))
        for seed in (7611,7612,7613):
            emit(commuting(seed))
        for n,seed in ((4,7621),(5,7622)):
            emit(candidate(n,seed,1))
        for seed in range(7641,7647):
            emit(candidate(4,seed))
        for seed in range(7651,7654):
            emit(candidate(5,seed))
    print('PASS: all exact comparisons and certificate checks',flush=True)


if __name__ == '__main__':
    main()
