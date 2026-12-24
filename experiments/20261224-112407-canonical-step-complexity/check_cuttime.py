"""Exact hidden-cut identities, routing and hitting times on finite projections."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
import io
from itertools import product
import json

with redirect_stdout(io.StringIO()):
    from check_records import rec, K, n


def solve(A, b):
    """Solve Ax=b exactly for a nonsingular finite hitting system."""
    C = [row+[F(x)] for row,x in zip(A,b)]
    for i in range(len(C)):
        pivot = next(j for j in range(i,len(C)) if C[j][i])
        C[i],C[pivot] = C[pivot],C[i]
        C[i] = [x/C[i][i] for x in C[i]]
        for j in range(len(C)):
            if i!=j:
                C[j] = [x-C[j][i]*y for x,y in zip(C[j],C[i])]
    return [row[-1] for row in C]


def line(m):
    index = range(m)
    P = [Counter() for x in index]
    for x in index:
        P[x][x] += F(1)
        if x and x!=m-1:
            val = F(1,2**(x+2))
            P[x][x-1] += val
            P[x-1][x] += val
            P[x][x] -= val
            P[x-1][x-1] -= val
    return P


def check(P, r, T, label):
    n = len(P)
    X = range(n)
    H = set(r)
    pairs = list(product(H,repeat=2))
    E = list(product(H,repeat=3))
    full = len(H)==n
    tau = [Counter({x:F(1)}) for x in X]
    L = []
    G,S = Counter(), Counter()
    for s in range(T+1):
        m = Counter()
        for x,y in product(X, repeat=2):
            m[r[x],r[y]] += F(tau[x][y],n)
        L.append(m)
        if s<T:
            for x,y,z in product(X,repeat=3):
                w = F(P[x][y]*tau[y][z],n)
                G[r[x],r[y],r[z]] += w
                S[r[x],r[y],r[z]] += w*F(T-s,T+1)
            tau = [Counter({z:sum(P[x][y]*tau[y][z] for y in X)
                            for z in X}) for x in X]
    rho = {a:L[0][a,a] for a in H}
    Q = {(a,b):L[1][a,b]/rho[a] for a,b in pairs}
    R = sum(rho[a] for a,b in pairs if Q[a,b])
    mu = {i:sum(l[i] for l in L)/(T+1) for i in pairs}
    O = {i:sum(l[i] for l in L[1:]) for i in pairs}
    I = {i:sum(l[i] for l in L[:-1]) for i in pairs}
    for a,c in pairs:
        assert sum(G[a,b,c] for b in H)==O[a,c]
        assert sum(G[b,a,c] for b in H)==I[a,c]
        assert sum(S[a,b,c]-S[b,a,c] for b in H)==mu[a,c]-L[0][a,c]
        assert O[a,c]-I[a,c]==L[T][a,c]-L[0][a,c]
        assert sum(G[a,c,b] for b in H)==T*L[1][a,c]
    W = Counter()
    directed = Counter()
    cost = exceptions = missing = 0
    for a,b,c in E:
        U,V = mu[a,c]*Q[a,b],mu[b,c]*Q[b,a]
        if a!=b and U*V:
            W[a,b,c] = U*V/(2*(U+V))
            cost += G[a,b,c]**2/W[a,b,c]
        elif a!=b:
            assert not G[a,b,c]
        if O[a,c]:
            directed[a,b,c] = G[a,b,c]/O[a,c]
            if Q[a,b]:
                odds = G[a,b,c]/(O[a,c]*Q[a,b])
                assert Q[a,b]*odds==directed[a,b,c]
        if G[a,b,c] != Q[b,a]*I[b,c]:
            exceptions += 1
        if full:
            assert G[a,b,c] == Q[b,a]*I[b,c]
            if a!=c and I[a,c] and Q[a,b]:
                odds = (I[b,c]*rho[a])/(rho[b]*I[a,c])
                assert Q[a,b]*odds/(O[a,c]/I[a,c])==directed[a,b,c]
            if O[a,c] and not I[a,c] and G[a,b,c]:
                missing += 1
    assert cost<=4*T*(T+1)*R
    time = Counter()
    for c in H:
        rows = [a for a in H if a!=c and mu[a,c]]
        vals = solve([[sum(W[a,b,c] for b in H) if a==d else -W[a,d,c]
                       for d in rows] for a in rows],[mu[a,c] for a in rows])
        for a,z in zip(rows,vals):
            time[a,c] = z
    avg = sum(mu[i]*time[i] for i in pairs)
    target = sum(L[T][i]*time[i] for i in pairs)
    assert sum(W[a,b,c]*(time[a,c]-time[b,c])**2 for a,b,c in E)/2==avg
    assert max(avg,target)<=8*T*(T+1)*R
    source = Counter({(a,c):L[T][a,c] for a,c in pairs if a!=c})
    occ = Counter()
    for t in range(T):
        occ += source
        assert all(occ[i]<=O[i] for i in pairs)
        source = Counter({(b,c):sum(source[a,c]*directed[a,b,c] for a in H)
                          for b,c in pairs if b!=c})
    success = 1-sum(source.values())
    assert success>=F(1,T+1)
    print(json.dumps(dict(model=label,T=T,degree=str(R),energy=float(cost),
       hitting_time=float(target),stationary_hitting=float(avg),directed_success=float(success),
       markov_formula_failures=exceptions,absent_denominators=missing),sort_keys=True))


for T in (1,2,4,8):
    check(K, list(range(n)), T, "word")
    check(K, rec, T, "projection")
    check(line(7),list(range(7)),T, "disconnected")
    check(line(7),(0,1,1,2,1,3,4),T,"skew_projection")
