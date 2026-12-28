"""Audit connected incidence counts at ranks zero and one without a gate generator."""
from math import comb, factorial
from functools import lru_cache
import json,sys

@lru_cache(None)
def all_patterns(m,n):
    if m==0:return int(n==0)
    return sum((-1)**(n-j)*comb(n,j)*(j*(j-1)*(j-2))**m
               for j in range(n+1))//factorial(n)

@lru_cache(None)
def one_component(m,n):
    return all_patterns(m,n)-sum(comb(m-1,h-1)*one_component(h,k)*all_patterns(m-h,n-k)
                for h in range(1,m) for k in range(n+1))

for row in map(json.loads,open(sys.argv[1])):
    m,n=row['length'],row['names']
    if not row['tested'] and row['motifs']:continue
    assert row['tested']==row['motifs']
    c=one_component(m,n)
    assert c==row['ordered_mass'],(m,n,c,row)
    assert row['recognition_errors']==row['same_product']==0
    print(json.dumps(dict(length=m,wires=n,ordered_patterns=c,motifs=row['motifs'],ok=True)))
