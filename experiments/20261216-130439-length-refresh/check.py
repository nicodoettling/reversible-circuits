"""Small independent laws and finite code capacity diagnostics."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, log, exp
from random import Random
import json
import refresh as r

def emit(**info):
    print(json.dumps(info,sort_keys=True),flush=True)

def evaluate(n,w):
    p=tuple(range(n))
    for a,b in reversed(w):
        p=tuple(b if x==a else a if x==b else x for x in p)
    return p

def connected(n,w):
    seen={0}
    for _ in range(n):
        for a,b in w:
            if a in seen or b in seen:
                seen.update((a,b))
    return len(seen)==n

def identities(n,m):
    left=defaultdict(list)
    for w in product(combinations(range(n),2),repeat=m//2):
        left[evaluate(n,w)].append(w)
    return {a+b[::-1] for vals in left.values() for a,b in product(vals,repeat=2)}

def check_code(n,m):
    words=identities(n,m)
    table=r.Code(n,m)
    decoded=Counter(table.decode(i) for i in range(table.size))
    skipped=decoded.pop(None,0)
    assert decoded==Counter(words) and table.decode(table.size) is None
    assert len(words)==r.count_table(n,m)[1][n][m//2]
    # Check every local transition and use the exact column mass 1/2^bits
    # per word to include every refresh without materializing dense rows.
    for w in words:
        if w:
            for i,(a,b) in enumerate(zip(w,w[1:])):
                opts=r.jump.pairs(range(n),a,b)
                for x,y in opts:
                    assert w[:i]+((x,y))+w[i+2:] in words
                    rev=r.jump.pairs(range(n),x,y)
                    assert (a,b) in rev and len(rev)==len(opts)
        assert len(w)==m and evaluate(n,w)==tuple(range(n))
    emit(test='code',n=n,m=m,count=len(words),skipped=skipped,dyadic=1<<table.bits)

def count_checks():
    for n in range(2,9):
        C,Z=r.count_table(n,16)
        current={tuple(range(n)):1}
        small=r.Connected()
        for m in range(17):
            if m%2==0:
                assert current.get(tuple(range(n)),0)==Z[n][m//2]
                assert small.size(n,m)==C[n][m//2]
            if m==16:
                break
            nxt=defaultdict(int)
            for p,c in current.items():
                for a,b in combinations(range(n),2):
                    q=list(p)
                    q[a],q[b]=q[b],q[a]
                    nxt[tuple(q)]+=c
            current=nxt
        emit(test='counts',n=n,Z=Z[n],C=C[n])

def piece_checks():
    # Exhaust all first-gate slices for the full-support decoder at S4.
    # This includes disconnected words, which must be rejected.
    n=4
    code=r.Code(n,8)
    assert (4,4) in code.use_full
    labels=tuple(range(n))
    words={w for w in identities(4,8) if connected(4,w)}
    for first in combinations(labels,2):
        words0={w for w in words if w[0]==first}
        assert len(words0)==len(words)//6
    total=code.width(4,4)
    indices=range(total//6)
    first=Counter(code.full_piece(labels,4,i) for i in indices)
    rejected=first.pop(None,0)
    assert first==Counter(w for w in words if w[0]==(0,1))
    for j,e in enumerate(combinations(labels,2)):
        for i in [0,len(indices)//2,len(indices)-1]:
            w=code.full_piece(labels,4,j*len(indices)+i)
            assert w is None or (w in words and w[0]==e)
    # Force the tree branch for a small example with unused indices.
    tree=r.Code(3,8,exact_limit=0,support_limit=0)
    hits=Counter(tree.decode(i) for i in range(tree.size))
    bad=hits.pop(None,0)
    assert hits==Counter(identities(3,8)) and bad
    emit(test='padding',full_first=total//6,rejected=rejected,tree_unused=bad)
    q=r.Connected()
    for n,m in [(3,6),(4,6),(3,8)]:
        exact={w for w in identities(n,m) if connected(n,w)}
        out=Counter(q.decode(tuple(range(n)),m,i) for i in range(q.size(n,m)))
        assert out==Counter(exact)
        emit(test='connected',n=n,m=m,valid=len(out))

def length_checks():
    for n,b in [(2,8),(3,6),(4,4)]:
        sets=[identities(n,i) for i in range(0,b+1,2)]
        counts=[len(s) for s in sets]
        for z in [F(1,13),F(1),F(3,2)]:
            weights=r.weights(counts,z)
            mean=F(sum(2*i*c for i,c in enumerate(weights)),sum(weights))
            law=r.Lengths(0,counts,mean)
            assert law.residual(z)==0
            for _ in range(65):
                law.refine()
            assert law.lo<=z<=law.hi and law.hi-law.lo<=F(1,2**64)
            # At z=1 all words in the whole interval are equiprobable.
            mass=[F(x,sum(weights)*count) for x,count in zip(weights,counts)]
            assert all(p==mass[0]*z**i for i,p in enumerate(mass))
            assert sum(p*len(words) for p,words in zip(mass,sets))==1
            for i,p in enumerate(mass):
                for j,q in enumerate(mass):
                    assert p*(q/4)==q*(p/4)
            emit(test='mean',n=n,z=str(z),mu=str(mean),sizes=counts)
    # Non-rational root. Certify the exact mean and tail bounds by brackets.
    w=r.Mean(4,10)
    law=w.law
    for _ in range(80):
        law.refine()
    assert law.residual(law.lo)<=0<=law.residual(law.hi)
    for z in (law.lo,law.hi):
        wt=r.weights(law.counts,z)
        val=F(sum((law.a+2*i)*c for i,c in enumerate(wt)),sum(wt))
        assert abs(val-10)<F(1,10**14)
    emit(test='bracket',n=4,mu=10,zlow=str(law.lo),zhigh=str(law.hi))

def replay(seed):
    rng=Random(seed)
    for n,mu in [(2,0),(2,3),(3,F(7,2)),(4,10),(4,96),(5,2)]:
        src=r.Mean(n,mu)
        lengths=Counter()
        for _ in range(12):
            x=src.sample(rng)
            y=r.step(x,src,rng)
            for w in (x,y):
                assert evaluate(n,w)==tuple(range(n)) and len(w)%2==0
            lengths[len(x)]+=1
        emit(test='replay',seed=seed,n=n,mu=str(mu),lengths=lengths)
    for n,m in [(3,4),(4,4),(4,6),(5,8),(16,12),(40,20)]:
        code=r.Code(n,m)
        success=0
        w=((0,1),)*m
        for _ in range(40):
            y=code.trial(rng)
            if y is not None:
                success+=1
                assert len(y)==m and evaluate(n,y)==tuple(range(n))
            w=r.step(w,code,rng)
            assert len(w)==m and evaluate(n,w)==tuple(range(n))
        emit(test='trials',n=n,m=m,seed=seed,success=success)

def capacities():
    for n,m in [(n,r.basic_bounds(n)[1]) for n in (16,20,30,40,60,80,100)]+[(20,20),(40,40),(60,60)]:
        code=r.Code(n,m)
        orig=r.Code(n,m,exact_limit=0,support_limit=0)
        Z=r.count_table(n,m)[1][n][m//2]
        assert Z<=code.size<=orig.size
        emit(test='capacity',n=n,m=m,Z=Z,M=code.size,tree=orig.size,
             fraction=Z/code.size,tree_fraction=Z/orig.size,dyadic_success=Z/2**code.bits)

def windows():
    for n in (2,3,4,8,12,16,20,30,40,60,80,100):
        a,s,B,b=r.bounds(n)
        limit=2*(r.floor_cuberoot(n*n*n.bit_length()**4)//10)
        C=r.Code(n,s)
        z=r.count_table(n,s)[1][n]
        assert all(C.mass[n,j]<=2*z[j] for j in range(s//2+1))
        if s<limit:
            assert r.Code(n,s+2).size>2*r.count_table(n,s+2)[1][n][-1]
        emit(test='window',n=n,a=a,S=s,B=B,b=b,ceiling=limit)


def sharp():
    lo,hi=.5,1.
    for _ in range(60):
        x=(lo+hi)/2
        if log(1-x)+3*x>0:
            lo=x
        else:
            hi=x
    def rate(a):
        ent=0 if a==1 else -a*log(a)-(1-a)*log(1-a)
        return 8*2**.5*exp(-1.5)*a**1.5*exp(ent/(2*a))
    b=rate(x)
    assert max(rate(i/10000) for i in range(1,10001))<=b+1e-10
    emit(test='constant',alpha=x,b=b,coefficient=(4/(9*b))**(2/3))

if __name__=='__main__':
    for n,m in [(2,0),(2,4),(3,2),(3,4),(4,4),(4,6),(3,8)]:
        check_code(n,m)
    try:
        r.Code(4,3)
        raise AssertionError('odd accepted')
    except ValueError:
        pass
    count_checks()
    piece_checks()
    length_checks()
    for seed in (71,991,1543):
        replay(seed)
    capacities()
    windows()
    sharp()
