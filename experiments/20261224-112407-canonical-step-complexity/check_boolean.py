"""Exact finite checks for the one-sampler circuit formulation."""
from fractions import Fraction as Q
import itertools as it
import json


def log(**fields):
    print(json.dumps(fields, sort_keys=True))


def bits(m):
    return it.product(range(2),repeat=m)


def swap(pair, b):
    return pair[::-1] if b else pair


def symmetry():
    states = list(bits(2))
    q = lambda v:v[0]-v[1]
    programs = 0
    for v in it.product(states,repeat=4):
        # Table for V on one control and the other tape coordinate.
        for r in range(2):
            signed=sum(q(swap(v[2*r+u], b)) for u,b in bits(2))
            assert signed==0
        programs+=1
    log(case="final-bit-symmetry",programs=programs,controls=2)
    count=0
    for pair in states:
        for x,y in bits(2):
            assert swap(swap(pair,x),y)==swap(pair,x^y)
            count+=1
    log(case="two-swaps",identities=count)


def score():
    count=0
    for g0 in range(17):
        g=Q(g0,16)
        for err in (Q(0),Q(1,16),Q(1,4)):
            for typ in range(2):
                for sign in (-1,1):
                    q=(1-typ)*g+sign*err
                    if abs(q)>1:
                        continue
                    s=q/2-g/4
                    prob=(1+(-1)**typ*s)/2
                    assert prob>=Q(1,2)+g/8-err/4
                    count+=1
    log(case="signed-score",tests=count)


def commutator():
    # Rightmost first. Both component operators are involutions.
    count=0
    for i,j,h,p,q in bits(5):
        jj,hh=j,h
        for op in (1,0,1,0):
            if op:
                hh^=q&jj
            else:
                jj^=p&i
        assert (jj,hh)==(j,h^(i&p&q))
        count+=1
    log(case="product-commutator",tests=count)


def guard():
    for m in range(1,4):
        count=0
        for work_in in range(1<<m):
            for i,j,h,s,t,out in bits(6):
                jj,hh=j,h
                work=work_in
                for op in (1,0,1,0):
                    if op:
                        # Write output into work bit zero, use it and undo.
                        work^=out
                        hh^=jj&(work&1)
                        work^=out
                    else:
                        jj^=i&s&t&int(work==0)
                assert (jj,work)==(j,work_in)
                assert hh==h^(i&s&t&int(work==0)&out)
                count+=1
        log(case="guarded-commutator",work_bits=m,tests=count)


def programs():
    # Two programs on two bits with four hidden masks. All public functions
    # (one control to two tape bits), including both constant and nonconstant.
    names = list(bits(2))
    count=diff=0
    for table in it.product(names,repeat=2):
        for mask in it.product(names,repeat=2):
            for negative in it.product(names,repeat=2):
                for r in range(2):
                    u,b=table[r]
                    h0,h1=mask[r]
                    desired=swap(negative[u^h0], b^h1)
                    actual=swap(swap(negative[u^h0], h1), b)
                    assert actual==desired
                    count+=1
                    if r==0 and actual[0]!=actual[1]:
                        diff+=1
    log(case="all-public-tapes",evaluations=count,disagreement_at_zero=diff)


def fixed_lists():
    # Use the first index, last index and middle indexes in exhaustive small
    # exceptional sets. A list is its L-bit coefficient string.
    count = 0
    universe = tuple(range(16))
    for size in range(1,5):
        for bad in it.combinations(universe,size):
            # L=4, saving 2 bits, up to 4 bad lists.
            for code, expected in enumerate(bad):
                encoded = format(code, "02b")
                match = (x for x in universe if x in bad)
                actual = next(it.islice(match,int(encoded,2),None))
                assert actual == expected and len(encoded)==2
                count+=1
    log(case="lexicographic-bad-list-index",decodings=count)
    count=0
    for j in (1,2,4,8):
        for k in (3,8,16,24):
            for n in (16,32,64):
                length=n**j
                eps=Q(1,2**k)
                lam=eps/(32*(length+1))
                # (1+lam)^length <= 1/(1-length*lam).
                norm=length*lam/(1-length*lam)
                assert 2*norm+norm**2 < eps
                count+=1
    log(case="gate-precision",bounds=count)
    count=0
    # Each true gap and its clipped estimate may differ by 2 eps.
    for a,b in it.product(range(9),repeat=2):
        for a1,b1 in it.product(range(-2,3),repeat=2):
            selected = a if a+a1>=b+b1 else b
            assert selected>=max(a,b)-4
            count+=1
    log(case="approximate-maximizer",comparisons=count)


def easy_public():
    # A finite analogue with two components, four phases and a hold or
    # a phase increment in either direction. Several states share a record.
    def step(x,j):
        return (x & 4) + (x+j)%4
    def rep(x):
        return x & 6
    for lag in (0,1,2,3):
        reachable = {(x,x) for x in range(8)}
        for _ in range(lag):
            reachable = {(x,step(y,j)) for x,y in reachable for j in (0,1,2,3) if j!=2}
        pairs = {(rep(x),rep(y)) for x,y in reachable}
        triples = {(rep(x),rep(step(x,j)),rep(y)) for x,y in reachable for j in (-1,0,1)}
        assert {(p,q) for p,z,q in triples} == pairs
        assert {(p,q) for p,z,q in triples if z==p} == pairs
        assert all((p^q)<4 for p,q in pairs)
        log(case="constant-triple-path",lag=lag,pairs=len(pairs),triples=len(triples))
    checks = 0
    for tape in range(8):
        for public in it.product(range(8),repeat=2):
            mask = tuple(w^tape for w in public)
            assert all((u^h)==tape for u,h in zip(public,mask))
            checks+=1
    log(case="private-cancellation",cases=checks)


if __name__=="__main__":
    symmetry()
    score()
    commutator()
    guard()
    programs()
    fixed_lists()
    easy_public()
