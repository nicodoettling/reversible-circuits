"""Empirical costs. Use fresh processes for independent setup measurements."""
import json
from random import Random
from statistics import median
import subprocess
import sys
from time import process_time_ns
from refresh import Code, direct


def measure(n,m,seed,repeats):
    start=process_time_ns()
    code=Code(n,m)
    setup=process_time_ns()-start
    rng=Random(seed)
    samples=[]
    times=[]
    for _ in range(repeats):
        start=process_time_ns()
        proposal=code.trial(rng)
        times.append(process_time_ns()-start)
        if proposal is not None:
            samples.append(proposal)
    assert all(len(w)==m and direct.product(n,w)==tuple(range(n)) for w in samples)
    return dict(n=n,m=m,seed=seed,repeats=repeats,success=len(samples),
                setup_ns=setup,mean_ns=sum(times)/repeats,
                median_ns=median(times),p95_ns=sorted(times)[(95*repeats-1)//100])


if __name__=='__main__':
    if len(sys.argv)>1:
        print(json.dumps(measure(*map(int,sys.argv[1:])),sort_keys=True))
    else:
        for n,m in [(20,10),(40,20),(100,48),(60,60)]:
            for seed in (71,991,1543):
                subprocess.run([sys.executable,'-B',__file__,str(n),str(m),
                                str(seed),'500'],check=True)
