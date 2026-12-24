"""Exact small conditional posterior and majority checks of the event lemma."""
from fractions import Fraction as F
from itertools import product
from math import comb
import json


def emit(case, **vals):
    print(json.dumps(dict(case=case, **vals), sort_keys=True, default=str))


def events(m):
    # A model where each observation consists of a signed orientation and a tag.
    z = tuple(product(range(m), (1,-1)))
    p = [(i+1)*F(1,2*m+2) for i in range(m)]
    w = [F(i+1,m*(m+1)) for i in range(m)]
    W = {(i,s):w[i]*abs(2*p[i]-1) for i,s in z}
    A = {(i,s):w[i]*(1+s*(2*p[i]-1)) for i,s in z}
    B = {(i,s):A[i,-s] for i,s in z}
    assert sum(A.values())==sum(B.values())==1
    tests = [{v:(1 if v[0]%(j+2)==0 else -1)*v[1] for v in z} for j in range(3)]
    tests += [{(i,s):int(i==j) for i,s in z} for j in range(m)]
    passed = 0
    for keep in product([0,1],repeat=m):
        S = [(i,s) for i,s in z if keep[i]]
        if not S:
            continue
        a,b = (sum(T[x] for x in S) for T in (A,B))
        assert a==b>=sum(W[x] for x in S)>0
        for x in S:
            assert A[x]/(A[x]+B[x])==(A[x]/a)/(A[x]/a+B[x]/b)
        for f in tests:
            adv = sum((A[x]/a-B[x]/b)*f[x] for x in S)/4
            assert adv==sum(W[i,s]*(-s)*f[i,s] for i,s in S)/(2*a)
            passed += 1
    emit("symmetric truncation",tags=m,events=2**m-1,signed_identities=passed)


for m in (3,5,7):
    events(m)
for delta in (F(1,4),F(1,64),F(1,4096)):
    eps = F(1,2)
    k = 8*int(delta.denominator*4).bit_length()*4+1
    p = (1+eps/2)/2
    exact = sum(comb(k,i)*p**i*(1-p)**(k-i) for i in range(k//2+1))
    assert exact<delta/4
    emit("majority bound",repetitions=k,eps=eps,delta=delta,error=float(exact))
