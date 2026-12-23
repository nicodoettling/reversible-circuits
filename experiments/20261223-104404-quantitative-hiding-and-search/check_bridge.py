"""Direct deterministic tests of the two entropy budgets and variance comparisons."""
from itertools import product
from math import log, sqrt
from decimal import Decimal, localcontext
from check_prefix import emit

TOL = 1e-10


def examples():
    yield [1], [[1]]
    for pi in ([1/3]*3, [0.125, 0.375, 0.5]):
        for a,b,c in product(range(3), repeat=3):
            rates = [[0, a, b], [a, 0, c], [b, c, 0]]
            K = [[r/(64*p) for r in row] for row,p in zip(rates,pi)]
            for j,row in enumerate(K):
                row[j] = 1-sum(row)
                assert row[j] >= 0.5
            yield pi, K


def step(K, f):
    return [sum(x*y for x,y in zip(row,f)) for row in K]


def prob_law(pi,K,x,g,t):
    # The initial law is a delta. Holding ensures zero mass propagates backward.
    n = len(pi)
    f = [[int(i==x)/pi[i] for i in range(n)]]
    gg = [g]
    for _ in range(t):
        f.append(step(K,f[-1]))
        gg.append(step(K,gg[-1]))
    p = gg[t][x]
    if p == 0:
        assert gg[t-1][x] == 0
        return False

    aa = bb = 0
    for s in range(t):
        a = b = 0
        for i,j in product(range(n),repeat=2):
            q = pi[i]*f[s][i]*K[i][j]*gg[t-s-1][j]/p
            if q > 0:
                a += q*log(gg[t-s-1][j]/gg[t-s][i])
                b += q*log(f[s][i]/f[s+1][j])
        assert a>=-TOL and b>=-TOL
        assert abs(gg[t-1][x]/p-1) <= 12*sqrt(max(a,0)*max(b,0))+TOL
        aa += a
        bb += b
    u = -log(p)
    H = -log(min(pi))
    assert aa<=u+TOL and bb<=u+H+TOL
    assert t*abs(gg[t-1][x]/p-1)<=12*sqrt(max(0,u)*(H+u))+TOL
    direct_a = direct_b = 0
    for j in range(n):
        q = pi[j]*f[t][j]*g[j]/p
        if q > 0:
            direct_a += q*log(g[j]/p)
            direct_b -= q*log(pi[x]*f[t][j])
    assert abs(aa-direct_a)<TOL and abs(bb-direct_b)<TOL
    return True


def weighted():
    nz = zz = 0
    for pi,K in examples():
        for g in product((0.,2**-80,0.5,1.),repeat=len(pi)):
            for x in range(len(pi)):
                for t in (1,2,7):
                    if prob_law(pi,K,x,g,t):
                        nz+=1
                    else:
                        zz+=1
    emit("forward and reverse relative entropies",positive=nz,zero=zz,tol=TOL)


def suffix():
    tests=0
    for pi,K in examples():
        n=len(pi)
        for h in product((-1,0,1),repeat=n):
            # For each possible initial state, choose the score on its whole row.
            d=[sum(K[i][j]*(h[i]-h[j])**2 for j in range(n))/2 for i in range(n)]
            f=[h]
            ds=[d]
            h2=[a*a for a in h]
            for _ in range(10):
                h2=step(K,h2)
                ds.append(step(K,ds[-1]))
                f.append(step(K,f[-1]))
            prev=[0]*n
            for l in range(1,11):
                sq=[a*a for a in f[l]]
                for _ in range(10-l):
                    sq=step(K,sq)
                v=[a-b for a,b in zip(h2,sq)]
                for i in range(n):
                    assert v[i]>=prev[i]-TOL
                    if l==1:
                        assert v[i]>=ds[9][i]-TOL
                    assert v[i]<=2*l*sum(d[i] for d in ds[10-l:10])+TOL
                    tests+=1
                prev=v
    emit("all suffix lengths through ten",scores_and_lengths=tests,tol=TOL)


def shifts():
    tests=0
    for m in (3,10,20,50,100):
        n=2**m
        t=(2*n**4+5)**3
        H=(2*n**4+5)*log(n*(n-1)*(n-2)/2)
        for b in (n**0.1,n**0.3,n**0.6):
            with localcontext() as ctx:
                ctx.prec=500
                l=int(Decimal(t)*(Decimal(b)/Decimal(H+b)).sqrt()/96)
                r=12*(Decimal(b)*Decimal(H+b)).sqrt()/(t-l)
                assert 2*l<=t and r*l<=Decimal(b)/4
            tests+=1
    emit("larger cutoff threshold",parameters=tests,tol=TOL)


if __name__=="__main__":
    weighted()
    suffix()
    shifts()
