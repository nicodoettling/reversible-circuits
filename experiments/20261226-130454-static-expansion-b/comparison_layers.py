"""Verify the repeated tallies and compare the two-list and four-layer bounds."""
from compare import Q,load
import json


def check(n):
    short=load(f"observed{n}")
    lower=load(f"layers{n}")
    both=load(f"quot{n}")
    assert short==lower[:-2] and lower==both[:-1]
    merge=short[-1]
    incidence,lo,hi=both[-3:]
    assert merge["classes"]==incidence["classes"]
    assert incidence["names"]==short[0]["full_left"]
    c=Q(lo["drift"],lo["peak"])
    u=Q(hi["numerator"],hi["denominator"])
    assert Q(1,2**lo["exp"])<=c<=u<=1
    comparison=load("comparison")[n-3]
    assert comparison["target"]==short[0]["target"]==lo["target"]==hi["target"]
    a,b,k,a0=map(Q,comparison["exact"])
    # The homogeneous word score is constant on layer 1.
    # Lambda of (P_2+P_3+P_4)/3 restricted to the range of P_1
    # lower bounds 16/3 times the four-layer certificate.
    four=3*c/16
    half=3*c/80
    assert b>=four and k>=half
    if n==4:
        assert four>10*a0 and half>2*a0 and b>26904*a
        assert Q(5327,10**11)<a0<Q(5328,10**11)
        assert four>Q(547,10**9) and half>Q(109,10**9)
    print(json.dumps(dict(width=n,compress=[float(c),float(u)],
                     four=[float(four),float(min(3*u/4,b))],
                     lazy=[float(half),float(min(9*u/20,k))],
                     vs_two=[float(four/a0),float(half/a0)])))


if __name__=="__main__":
    check(3)
    check(4)

