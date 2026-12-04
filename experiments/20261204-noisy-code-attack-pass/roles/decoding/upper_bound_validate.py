"""Finite rounding checks for the coordinator's general fixed-radius bound."""
import datetime
import json
import math

largest=0.0
for n in range(1,1025):
    threshold=(n+19)//20-1
    exact=sum(math.comb(n,w)*(1/16)**w*(15/16)**(n-w) for w in range(threshold+1))
    bound=math.exp(-n/800)
    assert exact<=bound+1e-14
    largest=max(largest,exact/bound)
gamma=math.log2(16/15)+math.log2(15)/20-1/4
assert gamma>.03845
print(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                      n_checked=[1,1024],strict_threshold='W<n/20 iff W<=ceil(n/20)-1',
                      gamma=gamma,max_exact_tail_over_chernoff_bound=largest,
                      status='all rounding and numerical Chernoff checks passed',
                      scope='finite falsification check; general proof in analysis.md')))
