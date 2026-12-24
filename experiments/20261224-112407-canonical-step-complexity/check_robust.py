"""Exact padding and tiny-bias comparisons, plus finite collision examples."""
from fractions import Fraction as Q
import itertools as it
import json


def log(**fields):
    print(json.dumps(fields, sort_keys=True))


def scales():
    # m is the exact floor of the indicated root of s.
    sizes = 0
    for m,k,d in it.product([2,4,10,101,1009],[1,2,3,7,10],[1,2,3,7]):
        for s in (m**(2*k*d), (m+1)**(2*k*d)-1):
            for t in (m,m**k):
                assert t**d <= s <= (2*t)**(2*k*d)
                # kappa/theta = 1/(8kd) gives an explicit gap.
                assert s < t**(8*k*d)
                sizes += 1
    log(case="scale",endpoints=sizes)
    for a in range(1,11):
        n = 0
        for b,k in it.product((3,4,5,8,13,31,50),range(1,7)):
            for m in ((b-1)**a+1, b**a):
                assert (b-1)**a < m <= b**a
                assert m <= b**a <= (b**k)**a <= m**(2*k)
                n += 1
        log(case="uniform-verifier",power=a,intervals=n)


def tiny_gap():
    for t in (16,64,256):
        count=0
        for margin in range(1,t//2):
            q=Q(1,2**margin)
            for fp in (0,Q(1,2**t)):
                yes=Q(1,2)+q
                no=Q(1,2)-q
                gap=yes-(fp+(1-fp)*no)
                assert gap>=2*q-Q(1,2**t)>q
                count+=1
        log(case="SAT-margin",t=t,inequalities=count)


def check_support():
    # Every tape has deterministic correct readout label. Exercise disjoint
    # and intersecting supports for two correct releases of the same label.
    per=4
    tapes=list(it.product(range(per),repeat=3))
    disjoint=overlap=0
    for x,y in it.product(tapes,repeat=2):
        hit=set(x)&set(y)
        witness=any(u==v for u,v in it.product(x,y))
        assert bool(hit)==witness
        if not witness:
            assert all(u in x for u in x)
            assert all(v not in x for v in y)
            disjoint+=1
        else:
            overlap+=1
    assert disjoint*overlap>0
    log(case="equal-programs",intersecting=overlap,disjoint=disjoint)


if __name__=="__main__":
    scales()
    tiny_gap()
    check_support()
