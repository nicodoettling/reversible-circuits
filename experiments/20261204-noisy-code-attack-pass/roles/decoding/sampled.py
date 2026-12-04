"""Known sampled-codebook attack with fixed distance threshold and fresh tests."""
import argparse
import math
import random
import resource
import time

from decode import core, emit, metadata
from stream_exact import nearest_rows


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--ns',type=int,nargs='+',required=True)
    p.add_argument('--seeds',type=int,nargs='+',required=True)
    p.add_argument('--powers',type=int,nargs='+',default=[8,12,16,18,20])
    p.add_argument('--count',type=int,default=512)
    args=p.parse_args()
    metadata(args)
    for n in args.ns:
        k=n//4
        powers=sorted(set(min(k,b) for b in args.powers))
        qmax=1<<max(powers)
        radius=n//8
        for seed in args.seeds:
            start=time.perf_counter()
            gates=core.circuit(n,seed)
            rng=random.Random(seed*109+59)
            selected=rng.sample(range(1<<k),qmax)
            inputs=core.pack(selected,k)+[0]*(n-k)
            outputs=core.evaluate_rows(gates,inputs,qmax)
            built=time.perf_counter()
            data_rng=random.Random(seed*113+61)
            secrets=[data_rng.getrandbits(k) for _ in range(args.count)]
            clean=core.evaluate_many(gates,secrets,n)
            errors=[data_rng.getrandbits(n)&data_rng.getrandbits(n)&data_rng.getrandbits(n)&data_rng.getrandbits(n) for _ in secrets]
            real=[a^b for a,b in zip(clean,errors)]
            null=[data_rng.getrandbits(n) for _ in secrets]
            wanted=set(secrets)
            positions={s:j for j,s in enumerate(selected) if s in wanted}
            for power in powers:
                t0=time.perf_counter()
                q=1<<power
                mask=(1<<q)-1
                rows=[row&mask for row in outputs]
                real_out=[nearest_rows(rows,q,y) for y in real]
                null_out=[nearest_rows(rows,q,y) for y in null]
                passes=sum(v[0]<=radius for v in real_out)
                nullpasses=sum(v[0]<=radius for v in null_out)
                included=sum(positions.get(s,qmax)<q for s in secrets)
                covered=sum(positions.get(s,qmax)<q and e.bit_count()<=radius for s,e in zip(secrets,errors))
                assert passes>=covered
                emit(dict(kind='sampled_codebook',n=n,k=k,circuit_seed=seed,circuit_sha256=core.fingerprint(gates),
                          subset_seed=seed*109+59,data_seed=seed*113+61,codewords=q,queries_each=args.count,
                          radius=radius,real_accept=passes,null_accept=nullpasses,
                          secret_in_subset=included,secret_in_subset_and_radius=covered,
                          secret_recovered=sum(selected[v[1]]==s for v,s in zip(real_out,secrets)),
                          advantage=(passes-nullpasses)/args.count,
                          subset_fraction=q/2**k,
                          uniform_false_positive_union_bound=q*sum(math.comb(n,w) for w in range(radius+1))/2**n,
                          real_radius_coverage=sum(math.comb(n,w)*(1/16)**w*(15/16)**(n-w) for w in range(radius+1)),
                          shared_maximum_codebook=qmax,shared_setup_s=built-start,
                          query_s=time.perf_counter()-t0,
                          peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                          game='single fresh challenge with public U and attacker-generated known codewords',
                          cost='Q preprocessing evaluations and Q-distance search; true-secret coverage Q/2^k'))


if __name__=='__main__':
    main()
