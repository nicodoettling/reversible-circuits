"""Exact signed sums and overlap estimates on all three-bit functions."""
from itertools import product
from fractions import Fraction as F
import json


def dot(x,y):
    return (x&y).bit_count()%2


def check(m):
    n=2**m
    X=range(n)
    counts={}
    masks=[[(-1)**dot(x,v) for x in X] for v in range(1,n)]
    for codes in product(range(4),repeat=n):
        sign=[(-1)**(t%2) for t in codes]
        z=[t//2 for t in codes]
        imbalance=[sum(s for s,a in zip(sign,z) if a==i) for i in range(2)]
        if sum(imbalance)!=0:continue
        means=[F(imbalance[i],z.count(i) or 1) for i in range(2)]
        f=[s*means[a] for s,a in zip(sign,z)]
        rho=sum(f)/n
        assert rho==sum(x*x for x in f)/n
        mu=F(sum(map(abs,imbalance)),n)
        assert rho>=mu**2
        ok=[]
        for mask in masks:
            for b in (-1,1):
                subset=[i for i in X if mask[i]==b]
                defect=F(2*sum(abs(sum(sign[i] for i in subset if z[i]==a))
                               for a in range(2)),n)
                if defect==0:
                    assert sum(f[i]*mask[i] for i in X)==-n*b*rho
                    ok.append([b*x for x in mask])
        if rho:
            assert (1+len(ok))*rho<=1
            if ok and rho<1:
                overlap=F(sum(sum(v)**2 for v in zip(*ok)),n*len(ok)**2)
                assert overlap>=rho/(1-rho)
        else:
            assert len(ok)%2==0
        key=(bool(rho),len(ok))
        counts[key]=counts.get(key,0)+1
    for (positive,k),count in sorted(counts.items()):
        print(json.dumps(dict(width=m,positive=positive,eligible=k,cases=count),sort_keys=True))


for m in (1,2,3):check(m)

