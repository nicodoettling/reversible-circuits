"""Audit the entire union search and scan a fixed grid of examples."""
from fractions import Fraction
from itertools import combinations
from math import comb
import json
from cuts import tables, counts, thresholds, search


def cut(A,h,F,d):
    v=sum(h[x] for x in A)
    return Fraction(sum(w for (x,y),w in F.items() if x in A and y not in A),
                    2*d*min(v,sum(h.values())-v))


def scan(n,m,Z):
    h,F=counts(n,m,Z)
    d=comb(n,2)
    a=min(thresholds(n,m,Z),key=lambda r:Fraction(r['exact_phi']))
    lower,upper,A=search(h,F,d)
    assert cut(set(A),h,F,d)==upper and lower<=upper and lower<=Fraction(a['exact_phi'])
    if len(h)<=14:
        actual=min(cut(set(B),h,F,d) for k in range(1,len(h)//2+1)
                   for B in combinations(h,k))
        assert lower<=actual<=upper
        a['exhaustive']=float(actual)
        a['exhaustive_exact']=str(actual)
    a.update(lower=float(lower),upper=float(upper),chosen=A,levels=len(h),
             chosen_fraction=float(Fraction(sum(h[i] for i in A),sum(h.values()))),
             chosen_exact=str(upper),bound_exact=str(lower))
    print(json.dumps(a,sort_keys=True),flush=True)


if __name__=='__main__':
    Z=tables(160)
    for n,m in [(4,4),(4,6),(6,6),(8,8),(10,12),(100,20),(30,24),(196,28),(80,28),(1200,80)]:
        scan(n,m,Z)
    for m in (40,80,120,160):
        for n in (m//2,m,2*m,3*m,4*m,6*m,10*m):
            scan(n,m,Z)
