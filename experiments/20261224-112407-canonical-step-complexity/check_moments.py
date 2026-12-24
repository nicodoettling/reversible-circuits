"""Exact output moments, local centering and orthogonality example."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from contextlib import redirect_stdout
import io
import json

with redirect_stdout(io.StringIO()):
    from check_second import marked


def emit(case, **data):
    print(json.dumps(dict(case=case, **data), default=str, sort_keys=True))


for t in (0, 1, 2, 4):
    (B, A), frame = marked(t)
    mu = {v: B[v] for v in B if B[v]}
    nu = {v: (A[v]-B[v])/2 for v in mu}
    h = {v: nu[v]/mu[v] for v in mu}
    xi = sum(nu[v]*h[v] for v in mu)
    cells = {}
    for v in mu:
        cells.setdefault(frame[v], []).append(v)
    collision = F(0)
    for vs in cells.values():
        m = len(vs)
        mass = sum(mu[v] for v in vs)
        assert mass == sum(A[v] for v in vs)
        assert all(m*mu[v] == mass for v in vs)
        collision += mass * (m*sum((A[v]/mass)**2 for v in vs)-1)/4
    assert collision == xi
    f = {v: F(h[v] > 0) for v in mu}
    b = sum(f[v]*nu[v] for v in mu)
    # Exact rank one and a noisy operation with additional frame signal
    for noise in (F(0), F(1,10)):
        a = xi/16
        assert 0 < a <= 1
        g = {v: h[v]*b/16 + noise*(F(v[0]==0)+F(v[2]==0)) for v in mu}
        mean = {c: sum(g[v] for v in vs)/len(vs) for c,vs in cells.items()}
        U = {v: g[v]-mean[frame[v]] for v in mu}
        first = sum(nu[v]*U[v] for v in mu)
        second = sum(mu[v]*U[v]**2 for v in mu)
        assert first == sum(nu[v]*g[v] for v in mu)
        assert second == sum(mu[v]*g[v]**2 for v in mu)-sum(
            mu[v]*mean[frame[v]]**2 for v in mu)
        eps = max(abs(first-a*b),abs(xi*second-a*a*b*b))
        error = sum(mu[v]*(xi*U[v]/(a*b)-h[v])**2 for v in mu)
        assert error <= 3*xi*eps/(a*b)**2
        if not noise:
            assert eps == error == 0
        emit("local second moment", t=t, xi=xi, noise=noise, score_error=error, eps=eps)


for m in range(1, 7):
    N = 2**m
    R = range(N)
    rows = [[1+int(r!=0)*(-1)**((r&z).bit_count()) for z in R] for r in R]
    assert all(sum(row)==N for row in rows)
    d = F(sum(abs(x-1) for row in rows for x in row),2*N*N)
    assert d==F(N-1,2*N)
    s = t = 0
    for z in R:
        s0 = sum(row[z] for row in rows)
        assert s0==N+N*(z==0)-1
        s += abs(s0-N)
        for w in R:
            t0=sum(row[z]*row[w] for row in rows)
            assert t0 == N+N*((z==0)+(w==0)+(w==z))-3
            t+=abs(t0-N)
    s,t = F(s,N*N),F(t,N**3)
    assert s<=F(2,N) and t<=F(6,N)
    emit("orthogonal output", m=m, joint_tv=d, shared_l1=t, single_l1=s)
