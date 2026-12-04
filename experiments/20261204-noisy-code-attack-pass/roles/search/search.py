"""Deterministic-seed heuristic tests; no external dependencies."""
import argparse
import itertools
import json
import math
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import core


def emit(x):
    print(json.dumps(x, sort_keys=True), flush=True)


def noisy(rng, n):
    return rng.getrandbits(n) & rng.getrandbits(n) & rng.getrandbits(n) & rng.getrandbits(n)


def controls(n, seed, mode):
    if mode == 'identity':
        return []
    if mode == 'shallow':
        return core.circuit(n, seed, n)
    if mode == 'linear':
        return [(t, c[:1]) for t, c in core.circuit(n, seed)]
    return core.circuit(n, seed)


def landscape(n, cseed, seed, mode, samples=8):
    start = time.perf_counter()
    k = n // 4
    rng = random.Random(seed)
    gates = controls(n, cseed, mode)
    secrets = [rng.randrange(1 << k) for _ in range(samples)]
    words = core.evaluate_many(gates, secrets, n)
    ys = [word ^ noisy(rng, n) for word in words]
    values, meta = [], []
    for j, s in enumerate(secrets):
        for r in range(k + 1):
            count = min(64, math.comb(k, r))
            masks = set()
            if count == math.comb(k, r):
                masks.update(sum(1 << i for i in a) for a in itertools.combinations(range(k), r))
            else:
                while len(masks) < count:
                    masks.add(sum(1 << i for i in rng.sample(range(k), r)))
            for mask in sorted(masks):
                values.append(s ^ mask)
                meta.append((j, r))
    out = core.evaluate_many(gates, values, n)
    bins = {r: [] for r in range(k+1)}
    better = {r: 0 for r in range(k+1)}
    for value, (j, r) in zip(out, meta):
        cost = (value ^ ys[j]).bit_count()
        bins[r].append(cost)
        better[r] += cost <= (words[j] ^ ys[j]).bit_count()
    emit(dict(attack='landscape', n=n, k=k, circuit_seed=cseed, seed=seed,
              mode=mode, samples=samples, gate_count=len(gates), evaluations=len(values)+samples,
              fingerprint=core.fingerprint(gates), seconds=time.perf_counter()-start,
              radius=[dict(radius=r, count=len(v), mean=sum(v)/len(v),
                           variance=sum((x-sum(v)/len(v))**2 for x in v)/len(v),
                           at_least_as_good_as_truth=better[r]) for r, v in bins.items()]))


def greedy(n, cseed, seed, mode, samples=12, restarts=None, noise=True):
    start = time.perf_counter()
    k = n // 4
    restarts = restarts or {24: 2, 32: 4, 48: 8, 64: 16}.get(n, 8)
    rng = random.Random(seed)
    gates = controls(n, cseed, mode)
    secrets = [rng.randrange(1 << k) for _ in range(samples)]
    codes = core.evaluate_many(gates, secrets, n)
    errors = [noisy(rng,n) if noise else 0 for _ in secrets]
    ys = [w^e for w,e in zip(codes,errors)] + [rng.getrandbits(n) for _ in secrets]
    states = [[rng.randrange(1<<k) for _ in range(restarts)] for _ in ys]
    active = [[True]*restarts for _ in ys]
    queried = [set() for _ in ys]
    counters = [0 for _ in ys]
    best_cost = [n+1 for _ in ys]
    best_secret = [None for _ in ys]
    total_evals = samples
    for round_ in range(k+1):
        values, groups = [], []
        for j in range(len(ys)):
            for q in range(restarts):
                if active[j][q]:
                    s = states[j][q]
                    group = [s] + [s ^ (1<<i) for i in range(k)]
                    groups.append((j,q,len(values),group))
                    values.extend(group)
                    queried[j].update(group)
                    counters[j] += len(group)
        if not values:
            break
        out = core.evaluate_many(gates, values, n)
        total_evals += len(values)
        for j,q,offset,group in groups:
            costs = [(out[offset+i]^ys[j]).bit_count() for i in range(k+1)]
            minimum = min(costs)
            choice = costs.index(minimum)
            if minimum < best_cost[j]:
                best_cost[j], best_secret[j] = minimum, group[choice]
            if choice == 0:
                active[j][q] = False
            else:
                states[j][q] = group[choice]
    rand_values, rand_groups = [], []
    for j in range(len(ys)):
        count = len(queried[j])
        group = rng.sample(range(1<<k),count)
        rand_groups.append((j,len(rand_values),group))
        rand_values.extend(group)
    rand_out = core.evaluate_many(gates,rand_values,n)
    total_evals += len(rand_values)
    records = []
    for j,offset,group in rand_groups:
        costs = [(rand_out[offset+i]^ys[j]).bit_count() for i in range(len(group))]
        q = costs.index(min(costs))
        records.append(dict(world='real' if j<samples else 'uniform',
                            true_secret=secrets[j] if j<samples else None,
                            true_error_weight=errors[j].bit_count() if j<samples else None,
                            objective_queries=counters[j], distinct_queries=len(queried[j]),
                            best_cost=best_cost[j], best_secret=best_secret[j],
                            recovered=(best_secret[j] == secrets[j]) if j<samples else None,
                            truth_queried=(secrets[j] in queried[j]) if j<samples else None,
                            random_best_cost=costs[q], random_recovered=(group[q] == secrets[j]) if j<samples else None,
                            random_truth_queried=(secrets[j] in group) if j<samples else None,
                            coverage=len(group)/(1<<k)))
    emit(dict(attack='greedy',n=n,k=k,circuit_seed=cseed,seed=seed,mode=mode,
              noise=noise,samples_per_world=samples,restarts=restarts,gate_count=len(gates),
              fingerprint=core.fingerprint(gates),evaluations=total_evals,
              seconds=time.perf_counter()-start,records=records))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--attack', choices=['landscape','greedy'],required=True)
    parser.add_argument('--n',type=int,nargs='+',default=[24,32,48,64])
    parser.add_argument('--seeds',type=int,nargs='+',default=[17,29,43])
    parser.add_argument('--mode',choices=['deep','identity','shallow','linear'],default='deep')
    parser.add_argument('--samples',type=int,default=12)
    parser.add_argument('--no-noise',action='store_true')
    args=parser.parse_args()
    for n in args.n:
        for seed in args.seeds:
            kw=dict(n=n,cseed=10000+seed,seed=20000+seed,mode=args.mode,samples=args.samples)
            if args.attack=='greedy':
                greedy(**kw,noise=not args.no_noise)
            else:
                landscape(**kw)


if __name__=='__main__':
    main()
