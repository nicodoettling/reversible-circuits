"""Calibrate observed birthday counts against exact secret-collision probability."""
import math
import random
import time

from decode import emit, sha


def main():
    start=time.perf_counter()
    for n in (64,80,96):
        k=n//4
        m=1<<((k+1)//2)
        space=1<<k
        probability=-math.expm1(sum(math.log1p(-j/space) for j in range(m)))
        hits=0
        pairs=0
        for seed in (613,941,1249):
            for trial in range(1000):
                rng=random.Random(seed*100003+n*1009+trial)
                seen={}
                repeated=0
                for _ in range(m):
                    x=rng.getrandbits(k)
                    repeated+=seen.get(x,0)
                    seen[x]=seen.get(x,0)+1
                pairs+=repeated
                hits+=repeated>0
        emit(dict(kind='collision_calibration',n=n,seeds=[613,941,1249],trials_per_seed=1000,
                  collision_datasets=hits,datasets=3000,collision_probability=probability,
                  repeated_pairs=pairs,expected_pairs=3000*math.comb(m,2)/space,
                  elapsed_s=time.perf_counter()-start,source_sha256=sha(__file__),
                  scope='secret draws only; no new noisy-circuit security experiment'))


if __name__=='__main__':
    main()
