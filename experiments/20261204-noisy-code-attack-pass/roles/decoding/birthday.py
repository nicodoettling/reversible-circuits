"""Repeated-secret birthday test: explicitly a MULTI-challenge game."""
import argparse
import math
import random
import resource
import time

from decode import core, emit, metadata


def close_pairs(values, radius):
    total = 0
    for j,value in enumerate(values):
        for earlier in values[:j]:
            total += (value^earlier).bit_count() <= radius
    return total


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--ns',type=int,nargs='+',required=True)
    p.add_argument('--seeds',type=int,nargs='+',required=True)
    p.add_argument('--trials',type=int,default=16)
    args=p.parse_args()
    metadata(args)
    for n in args.ns:
        k=n//4
        radius=int(0.18*n)
        m=1<<((k+1)//2)
        uniform_close=sum(math.comb(n,w) for w in range(radius+1))/2**n
        collision_close=sum(math.comb(n,w)*(15/128)**w*(113/128)**(n-w) for w in range(radius+1))
        for seed in args.seeds:
            gates=core.circuit(n,seed)
            rows=[]
            start=time.perf_counter()
            for trial in range(args.trials):
                rng=random.Random(seed*100003+n*1009+trial)
                secrets=[rng.getrandbits(k) for _ in range(m)]
                words=core.evaluate_many(gates,secrets,n)
                real=[v^(rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n)) for v in words]
                null=[rng.getrandbits(n) for _ in range(m)]
                counts={}
                collisions=0
                for secret in secrets:
                    collisions+=counts.get(secret,0)
                    counts[secret]=counts.get(secret,0)+1
                rc,nc=close_pairs(real,radius),close_pairs(null,radius)
                rows.append(dict(trial=trial,data_seed=seed*100003+n*1009+trial,
                                 repeated_secret_pairs=collisions,real_close_pairs=rc,null_close_pairs=nc))
                emit(dict(kind='birthday_trial',n=n,circuit_seed=seed,**rows[-1]))
            emit(dict(kind='birthday',n=n,k=k,circuit_seed=seed,circuit_sha256=core.fingerprint(gates),
                      samples_per_dataset=m,radius=radius,trials=args.trials,
                      real_accept=sum(r['real_close_pairs']>0 for r in rows),
                      null_accept=sum(r['null_close_pairs']>0 for r in rows),
                      repeated_secret_datasets=sum(r['repeated_secret_pairs']>0 for r in rows),
                      uniform_false_positive_union_bound=math.comb(m,2)*uniform_close,
                      conditional_collision_pass=collision_close,
                      expected_repeated_secret_pairs=math.comb(m,2)/2**k,
                      total_s=time.perf_counter()-start,
                      peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                      game='M jointly real challenges versus M jointly uniform challenges under same public U',
                      cost='M~2^(k/2) samples, naive O(M^2 n) pair tests; not a single-challenge birthday attack'))


if __name__=='__main__':
    main()
