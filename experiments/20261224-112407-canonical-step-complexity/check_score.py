"""Check first-move score identities on small symmetric kernels."""
import json
from itertools import product
from math import fsum, log2
from fractions import Fraction as F


def entropy(row):
    return -fsum(float(x)*log2(float(x)) for x in row if x)


def eq(x, y):
    assert abs(float(x)-float(y)) < 1e-10, (x, y)
    return abs(float(x)-float(y))


def check(k, name, L):
    n = len(k)
    xset = range(n)
    assert all(sum(row)==1 for row in k)
    assert all(k[x][y] == k[y][x] for x in xset for y in xset)
    powers = [[[F(x==y) for y in xset] for x in xset]]
    for _ in range(L):
        prev = powers[-1]
        powers.append([[sum(k[x][u] * prev[u][y] for u in xset)
                        for y in xset] for x in xset])
    H = [fsum(map(entropy,p))/n for p in powers]
    gains = []
    regrets = []
    forecasts = {}
    gap = []
    err = 0
    for t in range(L):
        a,b = powers[t:t+2]
        gain = regret = 0
        delta = relwin = F(0)
        for x,y in product(xset,repeat=2):
            f = [F(a[u][y]>b[x][y]) for u in xset]
            m = sum(k[x][u]*f[u] for u in xset)
            q = [k[x][u]*(1+(f[u]-m)/2) for u in xset]
            assert min(q)>=0 and sum(q)==1
            forecasts[t,x,y]=q
            for u in xset:
                p = k[x][u]
                joint = p*a[u][y]/n
                delta += f[u]*(joint-p*b[x][y]/n)
                relwin += q[u]*a[u][y]/n
                if joint:
                    gain += float(joint)*log2(float(q[u]/p))
                    regret += float(joint)*log2(float(p*a[u][y]/(b[x][y]*q[u])))
        assert relwin == 1+delta/2
        err = max(err,eq(gain+regret,H[t+1]-H[t]))
        gains.append(gain)
        regrets.append(regret)
        gap.append(float(delta))
    assert min(regrets)>=-1e-12
    assert all(gap[i]>=gap[i+1]-1e-12 for i in range(L-1))
    # Exact expectation over entire consistent paths, including zero support.
    success = F(0)
    kl = 0.0
    paths = 0
    for path in product(xset,repeat=L+1):
        x,y = path[0],path[-1]
        p,q=F(1,n),powers[-1][x][y]/n
        for j,(u,v) in enumerate(zip(path,path[1:])):
            p *= k[u][v]
            q *= forecasts[L-1-j,u,y][v]
            if not p:
                break
        if p:
            kl += float(p)*log2(float(p/q))
            success += q
            paths += 1
    err = max(err,eq(kl,fsum(regrets)),eq(kl+fsum(gains),H[-1]))
    assert float(success)+1e-10 >= 2**(-kl)
    print(json.dumps(dict(model=name, L=L, states=n, paths=paths, max_error=err,
          log_shortfall=kl, success=str(success), lower_bound=2**(-kl),
          full_entropy=H[-1], gain=gains[-1], shortfall=regrets[-1],
          fair_gap=gap[-1]),sort_keys=True))


if __name__ == "__main__":
    check([[F(1)]], "singleton", 4)
    check([[F(1,2)]*2 for _ in range(2)],"uniform_pair", 5)
    check([[F(3,4),F(1,4),F(0)], [F(1,4),F(1,2),F(1,4)],
           [F(0),F(1,4),F(3,4)]],"lazy_line",6)
    check([[F(x==y,2) + F((x-y)%5 in (1,4),4) for x in range(5)]
           for y in range(5)],"lazy_cycle",5)
    # Rightmost-first products of binary letters with a 4-slot parity
    # constraint, reduced to translation by complementing even subsets.
    elements=[x for x in range(16) if x.bit_count()%2==0]
    check([[F(x==y,2)+F(1,16) for x in elements] for y in elements],
          "one_four_slot_parity_class",3)
