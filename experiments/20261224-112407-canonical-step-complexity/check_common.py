"""Exact finite checks of the common-prefix reduction."""
import json
from itertools import product
from fractions import Fraction as F
from check_ordinary import count


def emit(case, **vals):
    print(json.dumps(dict(case=case, **vals), sort_keys=True))


def multiset():
    # The two sides use the same fixed pool no matter which of two possible
    # marked events is chosen. Data targets are mutually distinct.
    P=(0,4,10)
    Z=((1,4,11),(1,5,12))
    Q=(2,6,13)
    W=((3,6,14),(3,7,15))
    S=(0,2,16)
    A=(1,0,17)
    B=(3,2,18)
    marker=(1,3,19)
    chain=[(i,8,20+i) for i in [1,0,2,3,4,5,6,7]]
    base=None
    for i,j in product(range(2),repeat=2):
        active=[P,Z[i],Q,W[j],S,A,B]
        full=active+[marker]+chain+[Z[1-i],W[1-j]]
        if base is None:
            base=sorted(full)
        assert base==sorted(full)
        e=count(full)
        f=count(full,before=(5,6))
        assert F(f,e)==F(count(active,before=(5,6)),count(active))
        assert (f*2>e)==(i>j) and (f*2<e)==(i<j)
        emit("common gates", choice=[i,j], gates=len(full), extensions=e, positive=f)


def rank():
    checks=0
    for c in range(1,80):
        pairs=set()
        for i,r in product(range(c),repeat=2):
            j=(r-i)%c
            assert (r-j)%c==i and (i+j)%c==r
            pairs.add((i,j))
            checks+=1
        assert len(pairs)==c*c
    emit("rank involution",tests=checks)


def data():
    # Binary observations with two possible starting laws. Incorporate the
    # unknown sign and check conditional regret for every Boolean decision.
    tests=0
    for l,r,k in product(range(6),repeat=3):
        t=F(k,5)
        for dec in product((-1,1),repeat=2):
            regret=weighted=0
            for y in range(2):
                U,V=F((l if y else 5-l),5), F((r if y else 5-r),5)
                mass=(U+V)/2
                if not mass:
                    continue
                a=(t*U+(1-t)*V)/2
                b=(t*V+(1-t)*U)/2
                h=(U-V)/(U+V)
                assert a+b==mass
                assert (a-b)/mass==(2*t-1)*h
                regret+=max(a,b)-(a if dec[y]==1 else b)
                weighted+=mass*(abs((2*t-1)*h)-dec[y]*(2*t-1)*h)/2
            assert regret==weighted
            tests+=1
    emit("posterior sign and regret",tests=tests)


def common_advice():
    cases=valid=0
    for weights in [(1,2,4),(1,3,37),(1,1,1),(3,5,701)]:
        for cols in product((F(0),F(1,4),F(1,2),F(1)),repeat=6):
            cases+=1
            den=sum(weights)
            bad=sum(cols[3*j+i]*weights[i] for j in range(2) for i in range(3))
            if bad < F(den,4):
                valid+=1
                assert any(max(cols[i],cols[i+3])<F(1,4) for i in range(3))
    emit("single advice",tests=cases, satisfying_bound=valid)


if __name__=="__main__":
    multiset()
    rank()
    data()
    common_advice()
