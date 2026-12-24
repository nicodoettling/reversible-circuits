"""Exact same-label second draw, erasure and posterior calibration checks."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
import io
import json
from itertools import product

with redirect_stdout(io.StringIO()):
    from check_records import n, Power, partitions


def emit(case, **vals):
    print(json.dumps(dict(case=case, **vals), default=str, sort_keys=True))


def marked(t):
    m = len(partitions)
    P = [Counter() for _ in range(2)]
    coarse = {}
    for j, part in enumerate(partitions):
        for i, block in enumerate(part):
            for x, y in product(block, range(n)):
                v = x, j, y
                P[1][v] = Power[t][x][y] / (n*m)
                P[0][v] = sum(Power[t][z][y] for z in block) / (n*m*len(block))
                coarse[v] = i, j, y
    assert all(sum(a.values()) == 1 for a in P)
    return P, coarse


for t in (0, 1, 2, 4, 8):
    (B, A), coarse = marked(t)
    mu = {v: (A[v]+B[v])/2 for v in A if A[v]+B[v]}
    nu = {v: (A[v]-B[v])/2 for v in mu}
    assert sum(mu.values()) == 1 and sum(nu.values()) == 0
    s = sum(map(abs, nu.values()))
    h = {v: nu[v]/mu[v] for v in mu}
    residual = Counter()
    for v in mu:
        residual[coarse[v]] += nu[v]
    assert all(z == 0 for z in residual.values())
    # Several scores including ties, endpoints and a constant.
    for f in (dict.fromkeys(mu, F(1)), {v: F(v[0], n) for v in mu},
              {v: F(h[v] > 0) for v in mu}, {v: F(1,2)+h[v]/2 for v in mu}):
        a,b = (sum(P[w]*f[w] for w in mu) for P in (A,B))
        for v in mu:
            avg = sum((mu[w]+h[v]*nu[w])*f[w] for w in mu)
            assert avg == b + (a-b)*(1+h[v])/2
    for corr in (F(-1), F(0), F(1,7), F(1)):
        err = F(0)
        for v,w in product(mu, repeat=2):
            tgt = ((1+corr)*(A[v]*A[w]+B[v]*B[w]) +
                   (1-corr)*(A[v]*B[w]+B[v]*A[w]))/4
            assert tgt == mu[v]*(mu[w]+corr*h[v]*nu[w])
            err += abs(tgt-mu[v]*mu[w])/2
        assert err == abs(corr)*s*s/2
    emit("same label", t=t, support=len(mu), tv=s, independent_error=s*s/2,
         erased_distance=sum(map(abs, residual.values())), correlations=4)

for p in (F(0), F(1,10), F(1,3), F(1,2), F(1)):
    flip = 2*p*(1-p)
    for x,y in product(range(2),repeat=2):
        prob = lambda i,b: p if i!=b else 1-p
        joint = sum(prob(x,b)*prob(y,b)/2 for b in (0,1))
        assert joint == (flip if x!=y else 1-flip)/2
    emit("noisy bit", p=p, flip=flip, tv=abs(1-2*p))
