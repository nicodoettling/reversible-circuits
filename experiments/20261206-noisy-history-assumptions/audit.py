"""Independent exact probability check of the simulated-correlation test."""
from fractions import Fraction as F
import itertools
import json
from pathlib import Path

bits = list(itertools.product((0, 1), repeat=2))
cases = 0
for counts in itertools.product(range(5), repeat=4):
    if sum(counts) != 4:
        continue
    joint = {b:F(c, 4) for b,c in zip(bits, counts)}
    p = [sum(w*b[i] for b,w in joint.items()) for i in range(2)]
    cov = joint[1, 1]-p[0]*p[1]
    # Two independent simulated sources, each evaluated at both descriptors.
    eh = sum(wa*wb*(a[0]-b[0])*(a[1]-b[1])
             for a,wa in joint.items() for b,wb in joint.items())
    assert eh == 2*cov
    for eta in (F(0), F(1,8), F(1,4), F(1,2)):
        noise = {b:(eta if b[0] else 1-eta)*(eta if b[1] else 1-eta) for b in bits}
        noisy = {b:F(0) for b in bits}
        for b,w in joint.items():
            for e,v in noise.items():
                noisy[b[0]^e[0], b[1]^e[1]] += w*v
        np = [eta+(1-2*eta)*x for x in p]
        fresh = {b:(np[0] if b[0] else 1-np[0])*(np[1] if b[1] else 1-np[1]) for b in bits}
        def expectation_g(law):
            return sum(w*v*(a[0]-b[0])*(a[1]-b[1])
                       for a,w in law.items() for b,v in fresh.items())
        advantage = eh*(expectation_g(noisy)-expectation_g(fresh))/2
        assert advantage == (1-2*eta)**2*cov**2
        cases += 1
result = dict(exact_joint_noise_cases=cases, all_passed=True,
              checked='randomized simulation-test acceptance gap = (1-2 eta)^2 Cov^2',
              command='python3 -B experiments/20261206-noisy-history-assumptions/audit.py')
Path(__file__).with_name('audit-results.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result))
