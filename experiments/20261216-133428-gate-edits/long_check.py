"""Finite integrity of the combined trial, including all exceptional branches."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations
from math import comb, factorial as fac, prod
from random import Random
from long_refresh import Trial, Design, bridge, branch, first_hit
from survivors import alphabet, schedule, tilt, SurvivorTable, direct
from check import emit, identities, evaluate


def audit(d,m,b=None):
    n=d.n
    goal=tuple(range(n))
    if m%2:
        goal=(1,0)+goal[2:]
    run=Trial(d,m,goal,m-b if b is not None else None)
    all_words=identities(n,m) if not m%2 else None
    if all_words is None:
        all_words={w for w in product(alphabet(n,0),repeat=m) if evaluate(n,w)==goal}
    ids=tuple(run.branches)
    precount=Counter()
    bins=Counter()
    table={}
    tape_vol=prod(len(alphabet(n,c)) for c in d.tags)
    raw=tape_vol*comb(n,2)**run.b
    recovered=Counter()
    prob=F(1,len(ids)*run.M)
    # Recover the unconditioned mass of each branch for each accepted
    # literal history without sampling. Check every normalizing factor.
    for tape in product(*(alphabet(n,c) for c in d.tags)):
        key=branch(d,tape)
        precount[key]+=1
        g=tuple(x for x in tape if len(x)==2)
        if len(g)!=run.a:
            continue
        if key[0]=='good':
            seed=key[1]
            steps,Fset=schedule(n,d.tags,tape,seed)
            T=first_hit(steps,d.h)
            T2=first_hit(steps,d.high)
            assert T2<=T+d.budget
            if (seed,steps,Fset) not in table:
                D=d.D(T)
                Z=tilt(n,d.tags[T2:],d.high,D)[0][d.high]
                tab=SurvivorTable(n,d.tags,seed,steps,Fset,goal,run.b)
                rr=len(Fset)
                accept=Z*tab.q*F(fac(n),fac(n-rr))/(D**rr*run.M)
                assert 0<=accept<=1 and Z<=run.M
                table[seed,steps,Fset]=(tab,D**rr/Z,accept)
            tab,L,accept=table[seed,steps,Fset]
            # Raw per path probability conditioned on endpoint is inflated
            # by fac(n-r)/q for every successful history.
            if tab.success:
                p=L*accept*fac(n-len(Fset))/tab.q/len(ids)
        else:
            exc,H=run.branches[key]
            assert exc.prob>0 and exc.prob*H<=run.M
            initial=tuple(t for t in tape[:exc.f] if len(t)==2)
            v=direct.mul(direct.inv(evaluate(n,initial)),goal)
            l=m-len(initial)
            tail=direct.Tail(n,l,direct.inv(v),tuple(range(n)))
            q=F(tail.count,comb(n,2)**l)
            assert fac(n)*q<=H
            if q:
                p=exc.prob*H/run.M/exc.prob*fac(n)*q/H/q/len(ids)
        for w in product(alphabet(n,0),repeat=run.b):
            if evaluate(n,g+w)==goal:
                if key[0]=='good':
                    assert tab.success
                else:
                    assert q
                assert p==prob*fac(n)
                recovered[g+w]+=p/raw
                bins[key[0]]+=1
    assert set(recovered)==all_words
    assert set(recovered.values())=={run.beta*prob*fac(n)/comb(n,2)**m}
    assert sum(precount.values())==tape_vol
    assert all(v<=tape_vol*run.branches[k][0].prob
               for k,v in precount.items() if k[0]!='good')
    emit('combined',n=n,K=d.K,tags=d.tags,m=m,goal=goal,a=run.a,
         output_words=len(recovered),branches=len(ids),M=str(run.M),
         beta=str(run.beta),mass_per_word=str(next(iter(recovered.values()))),
         total_mass=str(sum(recovered.values())),preimages=dict(bins))
    for seed in [71,991,1543]:
        rng=Random(seed)
        counts=Counter()
        for _ in range(12500):
            w=run.trial(rng,counts)
            assert w is None or w in all_words
        emit('replay',n=n,K=d.K,m=m,seed=seed,
             events=[[a,b,v] for (a,b),v in sorted(counts.items())])


def fallback():
    checked=0
    for n in (2,3,4):
        for g in permutations(range(n)):
            for m in range(7):
                length=n-len(direct.cycle_type(g))
                valid=length<=m and (m-length)%2==0
                try:
                    w=bridge(n,m,g,Random(71))
                except ValueError:
                    assert not valid
                else:
                    assert valid and len(w)==m and evaluate(n,w)==g
                checked+=1
    emit('finite_fallback',cases=checked)


if __name__=='__main__':
    fallback()
    audit(Design(3,1,1,3,((1,1),(2,2)),3,1),4,2)
    audit(Design(4,1,1,3,((1,1),(2,2)),3,1),4,2)
    audit(Design(4,1,1,3,((1,1),(2,2)),3,1),6,4)
    audit(Design(4,1,1,4,((1,1),(2,2)),3,2),3,1)
    audit(Design(3,2,3,4,((3,2),),3,1),4,2)
