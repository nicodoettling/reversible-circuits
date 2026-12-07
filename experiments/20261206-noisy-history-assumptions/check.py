"""Bounded exact/finite checks. Run with python3 -B; standard library only."""
from collections import Counter
from fractions import Fraction
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import platform
import random
import subprocess
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location('public_encoder', ROOT / 'experiments/20261205-public-rewrite-code-attack/roles/empirical/attack.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
Encoder = module.Encoder
compose = module.core_module.compose
inverse = module.core_module.inverse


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


def observations(seed):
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
    sources = [x+x[::-1] for x in itertools.product(range(enc.d), repeat=enc.m//2)]
    trajectories = []
    for source in sources:
        states = [source]
        for step in steps:
            states.append(enc.apply([step], states[-1]))
            assert enc.core.evaluate(states[-1]) == enc.core.identity
            assert scalar(enc.core, states[-1]) == enc.core.identity
        assert enc.apply(steps, states[-1], True) == source
        trajectories.append(states)
    queries = [(s, i, mask) for s in range(16, 33) for i in range(4) for mask in range(1, 4)]
    p = [Fraction(sum((states[s][i] & mask).bit_count() % 2 for states in trajectories), len(sources))
         for s, i, mask in queries]
    patterns = [sum(((states[s][i] & mask).bit_count() % 2) << j
                    for j, states in enumerate(trajectories)) for s, i, mask in queries]
    covariance_square_mean = sum(
        (Fraction((u & v).bit_count(), len(sources))-p[i]*p[j])**2
        for i, u in enumerate(patterns) for j, v in enumerate(patterns)
    )/len(queries)**2
    # All centered probes lie in the span of one indicator per (s,i,gate).
    dimension_bound = 17*enc.m*enc.d
    rows = []
    for eta in (Fraction(0), Fraction(1, 8), Fraction(1, 4), Fraction(1, 2)):
        c = 1-2*eta
        direct = Fraction(0)
        for prob in p:
            shared = (1-eta)**2 + eta**2
            noisy_p = eta+c*prob
            fresh = noisy_p**2+(1-noisy_p)**2
            assert shared-fresh == 2*c*c*prob*(1-prob)
            direct += (shared-fresh)/len(queries)**2
        mean_v = sum(x*(1-x) for x in p)/len(p)
        lower = 8*c*c*mean_v**2/len(queries)
        assert direct >= lower
        simulation_advantage = c*c*covariance_square_mean
        assert simulation_advantage >= c*c*mean_v**2/dimension_bound
        rows.append(dict(eta=str(eta), duplicate_test_advantage=str(direct),
                         cauchy_lower_bound=str(lower), mean_latent_variance=str(mean_v),
                         simulation_test_advantage=str(simulation_advantage),
                         simulation_rank_lower_bound=str(c*c*mean_v**2/dimension_bound)))
    # Different literal descriptors can still query one unchanged coordinate.
    last = [-1]*enc.m
    keys = {}
    for s in range(enc.T+1):
        if s:
            step = steps[s-1]
            if step is not None:
                i, r, _ = step
                for j in range(i, i+r):
                    last[j] = s-1
        if s >= 16:
            for i in range(enc.m):
                for mask in range(1, 4):
                    keys[(s, i, mask)] = (i, last[i], mask)
    counts = Counter(keys.values())
    distinct_equal_pairs = sum(v*(v-1)//2 for v in counts.values())
    for a, b in itertools.combinations(queries, 2):
        if keys[a] == keys[b]:
            sa, ia, ma = a
            sb, ib, mb = b
            assert all((states[sa][ia] & ma).bit_count()%2 ==
                       (states[sb][ib] & mb).bit_count()%2 for states in trajectories)
    return dict(kind='observation_exact', seed=seed, n=2, m=4, T=32,
                sources=len(sources), query_count=len(queries), rows=rows,
                local_feature_dimension_bound=dimension_bound,
                distinct_descriptors_same_untouched_readout_pairs=distinct_equal_pairs,
                program=steps)


def replay(enc, steps, source, events):
    at = {}
    for s, i, g in events:
        assert 0 <= s < len(steps)-1 and 0 <= i < enc.m and 0 <= g < enc.d
        assert (s, i) not in at
        at[s, i] = g
    word = source
    for s, step in enumerate(steps):
        word = list(enc.apply([step], word))
        for i in range(enc.m):
            if (s, i) in at:
                word[i] = at[s, i]
        word = tuple(word)
    return word


def decode_one(enc, steps, target):
    direct = enc.apply(steps, target, True)
    if direct == direct[::-1]:
        return direct, [], 0
    gate_lookup = {g:i for i,g in enumerate(enc.core.gates)}
    word = target
    tested = 0
    for s in range(len(steps)-1, -1, -1):
        if s < len(steps)-1:
            pinv = inverse(enc.core.evaluate(word))
            prefix = enc.core.identity
            for i, current in enumerate(word):
                # P=A*y*B, and A*g*B=id iff g=A^-1*P^-1*A*y.
                needed = compose(inverse(prefix), compose(pinv, compose(prefix, enc.core.gates[current])))
                if needed in gate_lookup:
                    fixed = list(word)
                    fixed[i] = gate_lookup[needed]
                    assert enc.core.evaluate(fixed) == enc.core.identity
                    source = enc.apply(steps[:s+1], fixed, True)
                    tested += 1
                    if source == source[::-1]:
                        events = [(s, i, current)]
                        assert replay(enc, steps, source, events) == target
                        return source, events, tested
                prefix = compose(prefix, enc.core.gates[current])
        word = enc.apply([steps[s]], word, True)
    raise AssertionError('complete one-fault decoder failed')


def fault_case(n, seed):
    started = time.monotonic()
    enc = Encoder(n)
    rng = random.Random(seed)
    program_seed = rng.getrandbits(128)
    steps = enc.program(program_seed)
    half = tuple(rng.randrange(enc.d) for _ in range(enc.m//2))
    source = half+half[::-1]
    clean = enc.apply(steps, source)
    assert enc.apply(steps, clean, True) == source
    assert scalar(enc.core, source) == scalar(enc.core, clean) == enc.core.identity
    event = (rng.randrange(enc.T-1), rng.randrange(enc.m), rng.randrange(enc.d))
    target = replay(enc, steps, source, [event])
    assert scalar(enc.core, target) == enc.core.evaluate(target)
    recovered, events, tested = decode_one(enc, steps, target)
    assert scalar(enc.core, recovered) == enc.core.identity
    assert recovered == recovered[::-1] and len(events) <= 1
    assert replay(enc, steps, recovered, events) == target
    return dict(kind='single_fault_recovery', n=n, d=enc.d, m=enc.m, T=enc.T,
                b=enc.b, tested_fault_budget=1, candidate_budget=enc.t,
                seed=seed, program_seed=program_seed,
                program_sha256=hashlib.sha256(json.dumps(steps,separators=(',',':')).encode()).hexdigest(),
                source=source, planted_events=[event], target=target,
                recovered_source=recovered, recovered_events=events,
                semantic_candidates_checked=tested, recovered_original_source=recovered==source,
                verified=True, elapsed_seconds=round(time.monotonic()-started, 6))


def main():
    records = [dict(kind='manifest', python=platform.python_version(), dependencies='standard library',
                    commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
                    command='python3 -B experiments/20261206-noisy-history-assumptions/check.py')]
    for seed in (4401, 4402, 4403):
        records.append(observations(seed))
    for n, seed in ((4, 6401), (4, 6402), (4, 6403), (5, 6501)):
        row = fault_case(n, seed)
        records.append(row)
        print(json.dumps({k:row[k] for k in ('n','seed','verified','semantic_candidates_checked','elapsed_seconds')}), flush=True)
    (HERE/'results.jsonl').write_text(''.join(json.dumps(row, sort_keys=True)+'\n' for row in records))
    print('PASS: exact observation formulas, scalar semantics, inverse and witness replay checks', flush=True)


if __name__ == '__main__':
    main()
