"""Exponent bookkeeping and the conditional density norm, using exact fractions."""
import json
from fractions import Fraction as Q


for gamma in (Q(1,2),Q(1,1000),Q(1,10**6)):
    rho=min(Q(1,100000),gamma/32)
    kappa=rho/1280
    q0=6+Q(9,25)
    q1=6+9*rho/32
    early=4*rho+q0+12*rho+(4+4*rho)/2-12
    late=rho+q1+4+(4+4*rho)/2-12-4*rho
    assert 0<kappa/2<kappa<rho<4*rho<min(Q(1,1000),gamma)
    assert early<0 and late<0
    print(json.dumps(dict(gamma=str(gamma),early=str(early),late=str(late),
                          truncation=str(kappa/2)),sort_keys=True))

for n in (2,3,7):
    for eps in (Q(0),Q(1,7),Q(1)):
        ratio=[[eps+(1-eps)*n*int(i==j) for j in range(n)] for i in range(n)]
        g=[[(i+2*j)%5-2 for j in range(n)] for i in range(n)]
        sq=[[ratio[i][j]*g[i][j]**2 for j in range(n)] for i in range(n)]
        for t in (ratio,list(zip(*ratio))):
            assert all(sum(row)==n for row in t)
        for t in (sq,list(zip(*sq))):
            assert all(sum(row)<=4*n for row in t)
        print(json.dumps(dict(states=n,uniform_weight=str(eps),
                              mean_square=str(sum(map(sum,sq))/n**2)),sort_keys=True))
