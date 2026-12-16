"""Audit the tail restriction (LR.9), spectral atoms and the length coin."""
import refresh as r
from unbounded import Unbounded
from check import emit, identities, evaluate, connected
from fractions import Fraction as F
from random import Random
from math import comb, factorial
from itertools import combinations


def audit_tree(n,w):
    pos=r.jump.tree_positions(w)
    head=[]
    stream=list(w)
    for i,k in enumerate(pos):
        for j in range(k,i,-1):
            a,b=stream[j-1:j+1]
            stream[j-1:j+1]=[b,r.jump.conjugate(a,b)]
        head.append(stream[i])
    assert tuple(head)==tuple(w[j] for j in pos)
    for length in range(len(w)+1):
        kept=sum(k<length for k in pos)
        # One common conjugation by all subsequent retained edges.
        old=set(r.jump.support(w[:length]))
        for k in pos:
            if k>=length:
                a,b=w[k]
                old={b if x==a else a if x==b else x for x in old}
        tail=stream[len(pos):len(pos)+length-kept]
        assert set(r.jump.support(tail))<=old and len(old)<=2*kept
    assert evaluate(n,w)==evaluate(n,stream)


def audit_atoms(n):
    d=comb(n,2)
    U=Unbounded(n,4)
    assert U.atoms[-1][1]==F(2,factorial(n))
    # Extrapolate beyond the moments used for interpolation by a
    # completely separate single-cycle-type continuation recurrence.
    tables=r.Tables()
    for j in range(2*d+5):
        h=sum(p*t**j for t,p in U.atoms)
        assert h*d**(2*j)==tables.count((1,)*n,2*j)
    for z in (F(1,3),F(5,6)):
        total=sum(p/(1-z*t) for t,p in U.atoms)
        mu=sum(2*z*t*p/(1-z*t)**2 for t,p in U.atoms)/total
        law=Unbounded(n,mu)
        assert law.residual(z)==0
        lo,hi=F(0),F(1)
        for _ in range(48):
            lo,hi=law.narrow(lo,hi)
        assert lo<=z<=hi and hi-lo<=F(1,2**48)
        emit(test='spectral',n=n,atoms=len(U.atoms),z=str(z),mu=str(mu),empty=str(1/total))
    lo,hi=F(0),F(1)
    for _ in range(60):
        lo,hi=U.narrow(lo,hi)
    emit(test='mean4',n=n,empty_approx=float(1/sum(p/(1-lo*t) for t,p in U.atoms)))


if __name__=='__main__':
    for n,m in [(3,4),(4,6)]:
        count=0
        for w in identities(n,m):
            if connected(n,w):
                audit_tree(n,w)
                count+=1
        emit(test='tree_prefix',n=n,m=m,count=count)
    for n in range(2,9):
        audit_atoms(n)
    for seed in [71,991,1543]:
        rng=Random(seed)
        u=Unbounded(3,6)
        for _ in range(40):
            w=u.sample(rng)
            assert evaluate(3,w)==(0,1,2)
        for _ in range(4):
            w=u.at_length(52,rng)
            assert len(w)==52 and evaluate(3,w)==(0,1,2)
        y=u.step(w,rng)
        assert evaluate(3,y)==(0,1,2)
        b=r.Mean(3,4,lower=0)
        x=b.sample(rng)
        y=r.step(x,b,rng,thin_bits=3)
        assert evaluate(3,x)==evaluate(3,y)==(0,1,2)
        emit(test='unbounded_replay',n=3,seed=seed,draws=40,long=4)
        # This degree has a positive sparse window. Verify routing so
        # tiny lengths cannot trigger a full partition table by mistake.
        from unittest.mock import patch
        u=Unbounded(8,4)
        assert r.bounds(8)[1]>=4
        with patch.object(r.direct,'bridge',side_effect=AssertionError):
            for m in (0,2,4):
                w=u.at_length(m,rng)
                assert len(w)==m and evaluate(8,w)==tuple(range(8))
        emit(test='uncapped_sparse',n=8,seed=seed,lengths=[0,2,4])
