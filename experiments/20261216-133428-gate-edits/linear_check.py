"""Finite integrity of the subset envelope, late price and exact trials."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial as fac, prod
from random import Random
from check import emit, evaluate
from linear_refresh import (Linear, LinearTrial, Prefix, certified,
                            envelope, linear_bridge)
from survivors import direct, alphabet, schedule, SurvivorTable, growth


def subsets(n,f):
    edges=alphabet(n,0)
    words={w:evaluate(n,w) for w in product(edges,repeat=f)}
    checks=0
    worst=0
    for g in permutations(range(n)):
        tab=Prefix(g,f)
        seen=Counter()
        offset=0
        for key,z in zip(tab.keys,tab.weights,strict=True):
            step=16**(n-key[0])
            assert z%step==0
            for i in range(offset,offset+z,step):
                w=tab.decode(i)
                assert tab.decode(i+step-1)==w
                seen[w]+=step
                checks+=1
            offset+=z
        val={w:envelope(direct.mul(direct.inv(p),g)) for w,p in words.items()}
        assert all(seen[w]==16**n*b for w,b in val.items())
        assert tab.Z==sum(val.values())/len(words)
        worst=max(worst,sum(x*x for x in val.values())/len(words))
    emit('subset_ranks',n=n,f=f,blocks=checks,words=len(words),max_second=str(worst))


def spectral(n):
    valid=[]
    for b in (1,2,4,8,16,24,32,50,80,120,160):
        if not certified(n,b):
            continue
        valid.append(b)
        memo={}
        for g in permutations(range(n)):
            shape=direct.cycle_type(g)
            if shape not in memo:
                memo[shape]=direct.Tail(n,b,direct.inv(g),tuple(range(n))).count
            assert F(memo[shape]*fac(n),comb(n,2)**b)<=8*envelope(g)
    assert valid
    emit('certificate',n=n,tested=valid)


def eigen(n,R,K):
    den=comb(n,2)+n*K
    def p(z):
        return F(z*(n+1-z),den)
    cases=0
    for j in range(1,R+1):
        a=0
        for z in range(j,R+1):
            b=comb(z,j)*fac(j)*prod(F(n+1-l,n+1-l-j) for l in range(j+1,z+1))
            assert (1-p(z))*b+p(z)*a==(1-p(j))*b
            assert a<b<=(2*n)**j
            a=b
            cases+=1
    emit('death_eigen',n=n,R=R,K=K,cases=cases)


def audit(d,m,g,a):
    n=d.n
    run=LinearTrial(d,m,g,mode=a)
    edges=alphabet(n,0)
    words={w for w in product(edges,repeat=m) if evaluate(n,w)==g}
    tables={}
    suffix={}
    for w in words:
        suffix.setdefault(w[:a],[]).append(w)
    probabilities={}
    bins=Counter()
    hist=Counter()
    for tape in product(*(alphabet(n,c) for c in d.tags)):
        swaps=tuple(x for x in tape if len(x)==2)
        if len(swaps)!=a:
            continue
        winner=d.winner(tape)
        if winner is not None:
            seq,Fset=schedule(n,d.tags,tape,winner)
            T,U=d.times(seq)
            key=winner,seq,Fset
            if key not in tables:
                tab=SurvivorTable(n,d.tags,winner,seq,Fset,g,m-a)
                r=len(Fset)
                Z=d.rows(T,U)[0][d.high]
                test=F(fac(n),fac(n-r))*tab.q*Z/(d.weight(T,r)*run.M)
                assert 0<=test<=1
                tables[key]=(test,d.weight(T,r)/Z,tab.q,r)
            test,cost,q,r=tables[key]
        for w in suffix.get(swaps,()):
            if winner is None:
                x=direct.mul(direct.inv(evaluate(n,w[:d.f])),g)
                l=m-d.f
                if x not in probabilities:
                    probabilities[x]=F(direct.Tail(n,l,direct.inv(x),tuple(range(n))).count,len(edges)**l)
                q=probabilities[x]
                test=run.pref.Z*fac(n)*q/(run.M*envelope(x))
                assert 0<test<=1
                mass=test*envelope(x)/run.pref.Z/q
            else:
                mass=cost*test*fac(n-r)/q
            assert mass==fac(n)/run.M,(mass,fac(n)/run.M,n,d,w,winner)
            hist[w]+=mass
            bins[str(winner)]+=1
    assert set(hist)==words and len(set(hist.values()))==1
    per=next(iter(hist.values()))/(prod(len(alphabet(n,c)) for c in d.tags)
                                  *len(edges)**(m-a)*(d.K+1))
    assert per==run.beta*fac(n)/(run.M*(d.K+1)*len(edges)**m)
    for seed in [71,991,1543]:
        rng=Random(seed)
        for _ in range(500):
            w=run.trial(rng)
            assert w is None or w in words
    emit('linear_trial',n=n,m=m,K=d.K,endpoint=g,words=len(words),bins=dict(bins),
         per_word=str(per),mode=a)


def weights():
    d=Linear(8,1,1,9,5,2,4,2,64,F(4))
    T,U=2,4
    row=d.rows(T,U)
    Z=0
    for s in product((0,1),repeat=d.t-U):
        p=F(1)
        k=d.high
        for bit in s:
            prob=growth(d.n,k,1)
            p*=prob if bit else 1-prob
            k+=bit
            if not p:
                break
        if p:
            Z+=p*d.weight(T,d.n-k)
    assert Z==row[0][d.high]
    emit('piecewise_tilt',schedules=2**(d.t-U),Z=str(Z))


if __name__=='__main__':
    for n,f in [(2,3),(3,4),(4,3)]:
        subsets(n,f)
    for n in range(2,7):
        spectral(n)
    for n,R,K in [(16,4,1),(129,16,2),(4096,64,16)]:
        eigen(n,R,K)
    weights()
    for n,m in [(3,4),(4,4),(4,6),(4,3)]:
        f=3 if m>3 else 2
        g=tuple(range(n)) if m%2==0 else (1,0,2,3)
        d=Linear(n,1,1,3,f,2,3,1,n*n,0)
        audit(d,m,g,2)
        assert evaluate(n,linear_bridge(n,m,g,Random(71)))==g
    audit(Linear(4,2,2,4,4,3,4,1,16,0),6,tuple(range(4)),3)
