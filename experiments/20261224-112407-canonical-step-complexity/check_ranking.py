"""Exact finite checks of the rank, posterior and retention identities."""
from fractions import Fraction as F
from itertools import product, permutations
import json


def emit(case, **vals):
    print(json.dumps(dict(case=case, **vals), default=str, sort_keys=True))


def check(q, w, name):
    """Use a symmetric paired binary channel with exact posterior q."""
    q = list(map(F, q))
    s = sum(w)
    w = [F(x, 2*s) for x in w]*2
    q += [1-x for x in q]
    ix = list(range(len(q)))
    P = [2*q[i]*w[i] for i in ix]
    Q = [2*(1-q[i])*w[i] for i in ix]
    assert sum(P)==sum(Q)==1
    pairs = list(product(ix, repeat=2))
    A = {(i,j):P[i]*Q[j] for i,j in pairs}
    B = {(i,j):Q[i]*P[j] for i,j in pairs}
    for i,j in pairs:
        assert (A[i,j]-B[i,j])==4*w[i]*w[j]*(q[i]-q[j])
        if A[i,j]+B[i,j]:
            p = A[i,j]/(A[i,j]+B[i,j])
            assert (p>F(1,2))==(q[i]>q[j])
            assert abs(p-F(1,2))>=abs(q[i]-q[j])/2
    free = sum(max(A[t],B[t]) for t in pairs)/2
    best = sum(max(P[i], Q[i]) for i in ix)/2
    assert best <= free <= 2*best-F(1,2)
    trials = cuts = 0
    for order in permutations(ix):
        # Nonzero errors also for descending true order.
        e = F(1, 2000000)
        g = {(i,j):F(1,2) if i==j else
                    1-e if order[i]>order[j] else e for i,j in pairs}
        score = [sum(w[j]*g[i,j] for j in ix) for i in ix]
        err = [sum(w[j]*abs(q[i]-q[j])*abs(g[i,j]-(q[i]>q[j])) for j in ix) for i in ix]
        regret = free - sum(A[t]*g[t]+B[t]*(1-g[t]) for t in pairs)/2
        assert regret==2*sum(w[i]*err[i] for i in ix)
        trials += 1
        for h in [F(1,120), F(1,512)]:
            for r in [F(1,4), F(1,2), F(3,4)]:
                L = [i for i in ix if err[i]<=h*h and q[i]<=r-h]
                H = [i for i in ix if err[i]<=h*h and q[i]>=r+h]
                if not H or sum(w[i] for i in L)<=8*h:
                    continue
                z = max(score[i] for i in L if sum(
                    w[j] for j in L if score[j]>=score[i])>=8*h)
                assert all(score[j]>=z+2*h for j in H)
                assert sum(w[i] for i in L if score[i]>z)<=8*h
                cuts += 1
    assert cuts
    emit(name+"_rank", atoms=len(ix), trials=trials, score_checks=cuts,
         single_success=best, pair_success=free)

    passages = points = 0
    for z in product([F(1), F(0), F(1,3)], repeat=len(ix)):
        prob = sum(w[i]*z[i] for i in ix)
        a,b = (sum(T[i]*z[i] for i in ix) for T in (P,Q))
        if not a*b:
            continue
        p = a/(2*prob)
        d = sum(w[i]*z[i]*abs(q[i]-p) for i in ix)/prob
        Tv = sum(z[i]*abs(P[i]/a-Q[i]/b) for i in ix)/2
        assert d<=2*p*(1-p)
        assert Tv==d/(2*p*(1-p))
        f = [F(i,len(ix)) for i in ix]
        assert sum(w[i]*z[i]*(q[i]-p)*f[i] for i in ix)/prob==(
            p*(1-p)*sum(z[i]*f[i]*(P[i]/a-Q[i]/b) for i in ix))
        passages += 1
        for i,j in pairs:
            scale = z[i]*z[j]/(a*b)
            if scale*(A[i,j]+B[i,j]):
                x,y = A[i,j]*scale,B[i,j]*scale
                assert x/(x+y)==A[i,j]/(A[i,j]+B[i,j])
                points += 1
    emit(name+"_retention", rules=passages, points=points)


check([0,F(1,2),F(3,4)],[1,3,2],"ties")
check([0,F(1,1000),F(999,1000)],[1,8,2],"extreme")
check([F(1,5),F(1,3),F(1,4)],[1,40,3],"uneven")
