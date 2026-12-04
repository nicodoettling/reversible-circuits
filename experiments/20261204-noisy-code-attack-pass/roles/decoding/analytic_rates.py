"""Deterministic generic-attack bounds, not a sampled experiment."""
import json
import math

for n in (16,24,32,48,64,80,96,128,256,512,1024,1536):
    for radius in (0,1,2,3):
        volume=sum(math.comb(n,w) for w in range(radius+1))
        logcoverage=n*math.log2(15/16)+math.log2(sum(math.comb(n,w)/15**w for w in range(radius+1)))
        lognull=math.log2(volume)+n//4-n
        print(json.dumps(dict(n=n,k=n//4,radius=radius,patterns=volume,
                              log2_true_coverage=logcoverage,log2_null_union_bound=lognull,
                              coverage=2**logcoverage,
                              advantage_lower_bound=2**logcoverage-2**lognull)))
