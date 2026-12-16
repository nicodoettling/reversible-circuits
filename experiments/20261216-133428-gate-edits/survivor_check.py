"""Audit projected and literal weights. All seeds share the same raw tape."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb, factorial as fac, prod
from random import Random
from survivors import (alphabet, direct, schedule, growth, SurvivorTable,
                       tilt, late, orbit, flip, addition)
from check import emit, identities, evaluate


def schedules(n,tags,first,K,b):
    # Compare every raw tape with every conditioned support, including wrong parity.
    alph=[alphabet(n,c) for c in tags]
    total=prod(map(len,alph))*comb(n,2)**b
    rows=defaultdict(Counter)
    literal=Counter()
    histogram=Counter()
    checks=successes=0
    for tape in product(*alph):
        keep=[x for x in tape if len(x)==2]
        seq=[schedule(n,tags,tape,j) for j in range(K)]
        winners=[j for j,(s,Fset) in enumerate(seq) if sum(s[:first])>=K]
        u0=schedule(n,tags[:first],tape[:first],None)[0]
        if not winners:
            assert sum(u0)<K*K
        winner=min(winners,default=-1)
        for w in product(alphabet(n,0),repeat=b):
            goal=evaluate(n,keep+list(w))
            histogram[len(winners)]+=1
            literal[winner,goal,tuple(keep)+w]+=1
            for j,(s,Fset) in enumerate(seq):
                rows[j,s,Fset][goal]+=1
    assert sum(histogram.values())==total
    reconstructed=Counter()  # literal counts after final checks
    partitioned=Counter()
    for (j,s,Fset),row in rows.items():
        prob=F(1)
        size=0
        for inc,c in zip(s,tags):
            p=growth(n,size,c)
            prob*=p if inc else 1-p
            size+=inc
        prob/=comb(n,size)
        assert sum(row.values())==prob*total
        for g in permutations(range(n)):
            tab=SurvivorTable(n,tags,j,s,Fset,g,b)
            checks+=1
            assert tab.q/fac(size)*prob==F(row[g],total)
            assert tab.success==row[g]
            for i in range(tab.success):
                tape,w=tab.decode(i)
                vals=[x for x in tape if len(x)==2]
                word=tuple(vals)+w
                assert evaluate(n,word)==g
                winners=[k for k in range(K) if sum(schedule(n,tags[:first],tape[:first],k)[0])>=K]
                winners.sort()
                if not winners or winners[0]!=j:
                    continue
                successes+=1
                reconstructed[j,g,word]+=1
                partitioned[len(word),g,word]+=1
    assert reconstructed==Counter({k:v for k,v in literal.items() if k[0]>=0})
    for (winner,g,w),v in literal.items():
        if winner<0:
            partitioned[len(w),g,w]+=v
    # Conditional on any actual swap count each output of that length has one mass.
    age={}
    for (m,g,w),v in partitioned.items():
        assert age.setdefault(m,v)==v
    assert sum(partitioned.values())==total
    emit('shared_tapes',n=n,K=K,tags=list(tags),tail=b,raw=total,
         endpoint_tables=checks,winners=sorted(histogram.items()),kept=successes,
         multiplicity=sorted(age.items()))


def projected(n,r):
    targets=tuple(range(r))
    buckets=defaultdict(set)
    samples=0
    for x in permutations(range(n),r):
        rest=set(range(n))-set(x)
        for k in range(1+len(rest)):
            for add in combinations(rest,k):
                U=frozenset((*x,*add))
                key=orbit(targets,x,U)
                after=[]
                for inc in (0,1):
                    inside=set(range(n))-U
                    if inc:
                        row=Counter(orbit(targets,x,U|{z}) for z in inside)
                    else:
                        row=Counter(orbit(targets,tuple(flip(z,t) for z in x),U)
                                    for t in alphabet(n,2) if addition(t,inside,0,2) is None)
                    after.append(tuple(sorted(row.items())))
                buckets[key].add(tuple(after))
                samples+=1
    assert all(len(val)==1 for val in buckets.values())
    emit('orbit',n=n,r=r,configurations=samples,shapes=len(buckets))


def tilted():
    cases=0
    for n in (3,4,7):
        tags=(2,2,1,1,1,1,1,1)
        for start in range(n+1):
            for D in (F(1),F(4),F(17,2)):
                Z=tilt(n,tags,start,D)[0][start]
                mass=F(0)
                for s in product((0,1),repeat=len(tags)):
                    p=F(1)
                    k=start
                    for t,z in zip(tags,s):
                        q=growth(n,k,t)
                        p*=q if z else 1-q
                        k+=z
                        if not p:
                            break
                    mass+=p*D**(n-k)
                assert Z==mass
                for seed in [71,991,1543]:
                    row,y=late(n,tags,start,D,Random(seed))
                    assert sum(row)<=n-start and y==Z
                cases+=1
    emit('tilt_schedule',cases=cases)
    for n in (64,128,256):
        s=n-n//16
        tags=(1,)*(3*n)
        D=F(6)
        lam=F(3,2*n)
        Z=tilt(n,tags,s,D)[0][s]
        bound=(1+(D-1)*(1-lam)**len(tags))**(n-s)
        assert Z<=bound
        emit('falling_factorial',n=n,steps=len(tags),r=n-s,Z=float(Z),bound=float(bound))


if __name__=='__main__':
    for n in (2,3,4):
        schedules(n,(1,1,1),1,1,1)
    schedules(3,(2,2,2,1),3,2,1)
    for r in range(7):
        projected(6,r)
    tilted()
