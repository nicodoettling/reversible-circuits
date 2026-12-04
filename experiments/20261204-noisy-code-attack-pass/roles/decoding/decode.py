"""Exact and bounded-radius public-code attacks; Python standard library only."""
import argparse
import hashlib
import importlib.util
import itertools
import json
import math
import platform
import random
import resource
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('frozen_core', ROOT / 'core.py')
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)


def emit(obj):
    print(json.dumps(obj, sort_keys=True), flush=True)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def metadata(args):
    emit(dict(kind='metadata', utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
              argv=sys.argv, parameters=vars(args), python=platform.python_version(),
              commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
              source_sha256=sha(__file__), core_sha256=sha(ROOT / 'core.py'),
              rng='random.Random; independent 4-way bitwise AND gives Ber(1/16)',
              dependencies='stdlib', target='real U(s,0)+e versus independent uniform y'))


def samples(book, n, count, seed):
    rng = random.Random(seed)
    real = []
    for _ in range(count):
        secret = rng.randrange(len(book))
        error = rng.getrandbits(n) & rng.getrandbits(n) & rng.getrandbits(n) & rng.getrandbits(n)
        real.append((book[secret] ^ error, secret, error.bit_count()))
    null = [rng.getrandbits(n) for _ in range(count)]
    return real, null


def nearest(book, value):
    best = 1000000
    index = -1
    ties = 0
    for j, candidate in enumerate(book):
        dist = (candidate ^ value).bit_count()
        if dist < best:
            best, index, ties = dist, j, 1
        elif dist == best:
            ties += 1
    return best, index, ties


def exact_case(n, seed, train, holdout, control=False):
    start = time.perf_counter()
    gates = [] if control else core.circuit(n, seed)
    setup = time.perf_counter()
    book = core.evaluate_many(gates, list(range(1 << (n//4))), n)
    built = time.perf_counter()
    assert len(set(book)) == len(book)
    if book:
        for secret in (0, len(book)//2, len(book)-1):
            assert book[secret] == core.evaluate(gates, secret)
    train_real, train_null = samples(book, n, train, seed*101+11)
    real, null = samples(book, n, holdout, seed*101+29)
    trd = [nearest(book, y)[0] for y, _, _ in train_real]
    tud = [nearest(book, y)[0] for y in train_null]
    threshold = max(range(-1, n+1), key=lambda t: sum(d<=t for d in trd)-sum(d<=t for d in tud))
    real_results = [nearest(book, y) for y, _, _ in real]
    null_results = [nearest(book, y) for y in null]
    ended = time.perf_counter()
    real_pass = sum(d<=threshold for d,_,_ in real_results)
    null_pass = sum(d<=threshold for d,_,_ in null_results)
    return dict(kind='exact_nearest', n=n, k=n//4, circuit_seed=seed, control='identity' if control else 'n^3 NCT',
                gate_count=len(gates), circuit_sha256=core.fingerprint(gates),
                train_seed=seed*101+11, holdout_seed=seed*101+29,
                codebook_size=len(book), train_each=train, holdout_each=holdout, threshold=threshold,
                real_accept=real_pass, null_accept=null_pass, advantage=(real_pass-null_pass)/holdout,
                secret_recovered=sum(j==sample[1] for (_,j,_),sample in zip(real_results,real)),
                unique_secret_recovered=sum(j==sample[1] and ties==1 for (_,j,ties),sample in zip(real_results,real)),
                nearest_ties=sum(ties>1 for _,_,ties in real_results),
                real_distance_hist=dict(Counter(d for d,_,_ in real_results)),
                null_distance_hist=dict(Counter(d for d,_,_ in null_results)),
                actual_error_hist=dict(Counter(t for _,_,t in real)),
                real_records=[dict(noise_weight=s[2], distance=v[0], recovered=v[1]==s[1], ties=v[2]) for s,v in zip(real,real_results)],
                null_distances=[v[0] for v in null_results],
                setup_s=setup-start, codebook_s=built-setup, queries_s=ended-built, total_s=ended-start,
                codeword_comparisons=2*(train+holdout)*len(book),
                peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                cost='exponential in n: codebook 2^(floor(n/4)); exact nearest scan')


def error_masks(n, radius):
    return [sum(1<<j for j in c) for weight in range(radius+1)
            for c in itertools.combinations(range(n), weight)]


def bounded_batch(gates, values, n, masks):
    """Bit-sliced inverse testing; return exact recovered secrets per query."""
    count = len(masks)
    rows = core.evaluate_rows(gates, core.pack([y^e for y in values for e in masks], n), len(values)*count, True)
    passing = (1 << (len(values)*count))-1
    for row in rows[n//4:]:
        passing &= ~row
    outputs = []
    block_mask = (1<<count)-1
    for j in range(len(values)):
        matches = (passing >> (j*count)) & block_mask
        secrets = []
        while matches:
            bit = (matches & -matches).bit_length()-1
            offset = j*count+bit
            secret = sum(((rows[a]>>offset)&1)<<a for a in range(n//4))
            secrets.append(secret)
            matches &= matches-1
        outputs.append(secrets)
    return outputs


def bounded_case(n, seed, radius, count, batch):
    start = time.perf_counter()
    gates = core.circuit(n, seed)
    rng = random.Random(seed*103+37)
    secrets = [rng.getrandbits(n//4) for _ in range(count)]
    encoded = core.evaluate_many(gates, secrets, n)
    errors = [rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n) for _ in range(count)]
    real = [value^error for value,error in zip(encoded,errors)]
    null = [rng.getrandbits(n) for _ in range(count)]
    masks = error_masks(n, radius)
    real_out, null_out = [], []
    prepared = time.perf_counter()
    for values, target in ((real,real_out),(null,null_out)):
        for j in range(0,count,batch):
            target.extend(bounded_batch(gates, values[j:j+batch], n, masks))
    expected_coverage = sum(math.comb(n,w)*(1/16)**w*(15/16)**(n-w) for w in range(radius+1))
    assert all(secret in recovered for secret,error,recovered in zip(secrets,errors,real_out) if error.bit_count()<=radius)
    ended = time.perf_counter()
    return dict(kind='bounded_inverse', n=n, k=n//4, circuit_seed=seed,
                circuit_sha256=core.fingerprint(gates), data_seed=seed*103+37, gate_count=len(gates),
                radius=radius, patterns=len(masks), queries_each=count, batch=batch,
                real_accept=sum(bool(a) for a in real_out), null_accept=sum(bool(a) for a in null_out),
                secret_recovered=sum(s in r for s,r in zip(secrets,real_out)),
                true_error_in_radius=sum(e.bit_count()<=radius for e in errors),
                actual_error_hist=dict(Counter(e.bit_count() for e in errors)),
                real_match_counts=[len(a) for a in real_out], null_match_counts=[len(a) for a in null_out],
                binomial_coverage=expected_coverage,
                uniform_union_bound=len(masks)*2**(n//4-n),
                inverse_candidates=2*count*len(masks), setup_s=prepared-start, attack_s=ended-prepared,
                total_s=ended-start, peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                cost='O(n^(radius) * n^3) per query for constant radius; coverage decays exponentially at constant eta')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['exact','bounded'])
    parser.add_argument('--ns', type=int, nargs='+', required=True)
    parser.add_argument('--seeds', type=int, nargs='+', required=True)
    parser.add_argument('--train', type=int, default=128)
    parser.add_argument('--holdout', type=int, default=256)
    parser.add_argument('--radius', type=int, default=2)
    parser.add_argument('--batch', type=int, default=16)
    parser.add_argument('--control', action='store_true')
    args = parser.parse_args()
    metadata(args)
    for n in args.ns:
        for seed in args.seeds:
            emit(exact_case(n,seed,args.train,args.holdout,args.control) if args.mode=='exact'
                 else bounded_case(n,seed,args.radius,args.holdout,args.batch))


if __name__ == '__main__':
    main()
