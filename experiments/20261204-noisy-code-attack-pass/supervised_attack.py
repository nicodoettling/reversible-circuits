"""Known-message training of secret-bit predictors; fresh heldout challenges."""
import argparse
import heapq
import itertools
import json
import random
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from core import circuit, evaluate_many, evaluate_rows, fingerprint, unpack

sys.path.insert(0, str(Path(__file__).parent/'roles/statistics'))
from fourier_classifier import weighted_scores
from statistical_attacks import parity


def batch(gates, n, count, seed):
    rng = random.Random(seed)
    secrets = [rng.getrandbits(count) for _ in range(n//4)]
    rows = evaluate_rows(gates, secrets+[0]*(n-n//4), count)
    for j in range(n):
        rows[j] ^= rng.getrandbits(count)&rng.getrandbits(count)&rng.getrandbits(count)&rng.getrandbits(count)
    return secrets, rows


def run(n, seed, model, train_count=16384, test_count=4096):
    started = datetime.now(timezone.utc).isoformat()
    clock = time.perf_counter()
    gates = [] if model=='identity' else circuit(n, seed)
    tr_s,tr_y = batch(gates,n,train_count,seed+592013)
    hr_s,hr_y = batch(gates,n,test_count,seed+792013)
    rng = random.Random(seed+992013)
    hn_y = [rng.getrandbits(test_count) for _ in range(n)]
    features = [(i,) for i in range(n)]+list(itertools.combinations(range(n),2))
    training = [(f,parity(tr_y,f)) for f in features]
    real_predictions = [0]*test_count
    null_predictions = [0]*test_count
    bit_correct = []
    for i,label in enumerate(tr_s):
        selected = heapq.nlargest(64,
            ((train_count-2*(value^label).bit_count(),f) for f,value in training),
            key=lambda item:abs(item[0]))
        real_scores = weighted_scores(hr_y,test_count,selected)
        null_scores = weighted_scores(hn_y,test_count,selected)
        bit_correct.append(sum((score<0)==bool((hr_s[i]>>j)&1)
                               for j,score in enumerate(real_scores)))
        for j,score in enumerate(real_scores):
            real_predictions[j] |= int(score<0)<<i
        for j,score in enumerate(null_scores):
            null_predictions[j] |= int(score<0)<<i
    real_values = unpack(hr_y,test_count)
    null_values = unpack(hn_y,test_count)
    truth = unpack(hr_s,test_count)
    enc = evaluate_many(gates,real_predictions+null_predictions,n)
    rd = [(x^y).bit_count() for x,y in zip(enc[:test_count],real_values)]
    nd = [(x^y).bit_count() for x,y in zip(enc[test_count:],null_values)]
    threshold = 3*n//16
    return dict(started_utc=started,finished_utc=datetime.now(timezone.utc).isoformat(),
        n=n,k=n//4,seed=seed,model=model,gate_count=len(gates),gate_sha256=fingerprint(gates),
        train_count=train_count,holdout_count_each=test_count,
        selected_features_per_secret_bit=64,feature_pool=len(features),
        training_seed=seed+592013,holdout_real_seed=seed+792013,null_seed=seed+992013,
        secret_bit_correct=bit_correct,secret_recovered=sum(a==b for a,b in zip(real_predictions,truth)),
        random_secret_recovery_expectation=test_count/2**(n//4),
        fixed_distance_threshold=threshold,real_accept=sum(d<=threshold for d in rd),
        null_accept=sum(d<=threshold for d in nd),
        mean_real_distance=sum(rd)/test_count,mean_null_distance=sum(nd)/test_count,
        seconds=time.perf_counter()-clock,
        scope='Training labels are self-generated publicly; only received y used on holdout. Per-bit counts descriptive, correlated across bits.')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--n',type=int,nargs='+',required=True)
    p.add_argument('--seeds',type=int,nargs='+',required=True)
    p.add_argument('--model',choices=['target','identity'],default='target')
    a=p.parse_args()
    for n in a.n:
        for seed in a.seeds: print(json.dumps(run(n,seed,a.model),sort_keys=True),flush=True)
