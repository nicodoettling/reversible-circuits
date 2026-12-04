"""Memory-bounded exact codebook decoding with bit-sliced Hamming distances."""
import argparse
import json
import math
import random
import resource
import time
from collections import Counter

from decode import core, emit, metadata


def input_rows(n, start, count):
    assert count & (count-1) == 0 and start % count == 0
    allbits = (1<<count)-1
    log = count.bit_length()-1
    rows = []
    for i in range(n):
        if i < log:
            block = 1<<i
            rows.append((allbits // ((1<<block)+1)) << block)
        else:
            rows.append(allbits if (start>>i)&1 else 0)
    return rows


def nearest_rows(rows, count, value):
    mask = (1<<count)-1
    planes = []
    for j,row in enumerate(rows):
        carry = row ^ (mask if (value>>j)&1 else 0)
        i = 0
        while i < len(planes):
            old = planes[i]
            planes[i] ^= carry
            carry &= old
            i += 1
        planes.append(carry) if not planes or (j+1)&j == 0 else None
    candidates = mask
    best = 0
    for i in range(len(planes)-1,-1,-1):
        zero = candidates & ~planes[i]
        if zero:
            candidates = zero
        else:
            best |= 1<<i
    return best, (candidates & -candidates).bit_length()-1, candidates.bit_count()


def validate():
    from decode import nearest
    for n in (4,8,12):
        gates = core.circuit(n, 729+n)
        for start,count in ((0,16),(16,16),(64,32)):
            rows = input_rows(n,start,count)
            assert core.unpack(rows,count) == [v & ((1<<n)-1) for v in range(start,start+count)]
            outputs = core.evaluate_rows(gates,rows,count)
            book = core.unpack(outputs,count)
            for value in (0,1,(1<<n)-1,37 & ((1<<n)-1)):
                assert nearest_rows(outputs,count,value) == nearest(book,value)
    return 36


def attack(n,seed,train,holdout,chunk_power):
    start_time = time.perf_counter()
    k = n//4
    gates = core.circuit(n,seed)
    rng = random.Random(seed*107+43)
    real_count = train+holdout
    secrets = [rng.getrandbits(k) for _ in range(real_count)]
    enc = core.evaluate_many(gates,secrets,n)
    errs = [rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n)&rng.getrandbits(n) for _ in secrets]
    values = [x^e for x,e in zip(enc,errs)] + [rng.getrandbits(n) for _ in secrets]
    best = [(n+1,-1,0) for _ in values]
    chunk_power = min(chunk_power,k)
    count = 1<<chunk_power
    ready = time.perf_counter()
    for begin in range(0,1<<k,count):
        t0=time.perf_counter()
        outputs = core.evaluate_rows(gates,input_rows(n,begin,count),count)
        t1=time.perf_counter()
        for j,value in enumerate(values):
            dist,idx,ties=nearest_rows(outputs,count,value)
            old=best[j]
            if dist<old[0]:
                best[j]=(dist,begin+idx,ties)
            elif dist==old[0]:
                best[j]=(dist,old[1],old[2]+ties)
        emit(dict(kind='chunk',n=n,circuit_seed=seed,start=begin,count=count,
                  circuit_eval_s=t1-t0,query_s=time.perf_counter()-t1,
                  elapsed_s=time.perf_counter()-start_time,
                  peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
    train_real=best[:train]
    train_null=best[real_count:real_count+train]
    threshold=max(range(-1,n+1),key=lambda t:sum(v[0]<=t for v in train_real)-sum(v[0]<=t for v in train_null))
    real=best[train:real_count]
    null=best[real_count+train:]
    emit(dict(kind='stream_exact',n=n,k=k,circuit_seed=seed,circuit_sha256=core.fingerprint(gates),
              data_seed=seed*107+43,gate_count=len(gates),codebook_size=1<<k,chunk_size=count,
              train_each=train,holdout_each=holdout,threshold=threshold,
              real_accept=sum(v[0]<=threshold for v in real),null_accept=sum(v[0]<=threshold for v in null),
              secret_recovered=sum(v[1]==s for v,s in zip(real,secrets[train:])),
              unique_secret_recovered=sum(v[1]==s and v[2]==1 for v,s in zip(real,secrets[train:])),
              real_distance_hist=dict(Counter(v[0] for v in real)),null_distance_hist=dict(Counter(v[0] for v in null)),
              actual_error_hist=dict(Counter(e.bit_count() for e in errs[train:])),
              real_records=[dict(noise_weight=e.bit_count(),distance=v[0],recovered=v[1]==s,ties=v[2])
                            for e,v,s in zip(errs[train:],real,secrets[train:])],
              null_distances=[v[0] for v in null],
              setup_s=ready-start_time,total_s=time.perf_counter()-start_time,
              peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              cost='exact exponential 2^k enumeration; streaming and bit-slicing reduce memory/constants only'))


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--n',type=int,required=True)
    p.add_argument('--seeds',type=int,nargs='+',required=True)
    p.add_argument('--train',type=int,default=16)
    p.add_argument('--holdout',type=int,default=32)
    p.add_argument('--chunk-power',type=int,default=20)
    args=p.parse_args()
    metadata(args)
    emit(dict(kind='validation',exact_scalar_comparisons=validate()))
    for seed in args.seeds:
        attack(args.n,seed,args.train,args.holdout,args.chunk_power)


if __name__=='__main__':
    main()
