"""Reproduce the preliminary parameter search for missed cuts."""
import json
from fractions import Fraction
from math import comb
from cuts import tables,counts,thresholds,search


if __name__=='__main__':
    Z=tables(80)
    for m in (8,12,16,20,24,28,32,40,60,80):
        for factor in (3,5,7,9,10,12,15,20,25,30,40,50,70,100):
            n=m*factor
            h,F=counts(n,m,Z)
            a=min(Fraction(z['exact_phi']) for z in thresholds(n,m,Z))
            lo,up,A=search(h,F,comb(n,2),1)
            print(json.dumps(dict(n=n,m=m,beats=up<a,ratio=float(up/a),subset=A),sort_keys=True))
