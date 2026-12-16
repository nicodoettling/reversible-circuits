"""Finite exact audits of the recursive algorithm, with a separate literal oracle."""
import json
from collections import Counter
from itertools import combinations,product
from functools import lru_cache
from math import comb,factorial
from random import Random
from fractions import Fraction
from all_length import Tables,promote,shrink
from cycles import graph,read,forest,marking,Decorated,convert,split
from current import reduce_one

SEEDS=(71,991,1543)


def emit(test,**kw):
    print(json.dumps(dict(test=test,**kw),sort_keys=True),flush=True)


def evaluate(n,w):
    p=list(range(n))
    for a,b in reversed(w):
        p=[b if x==a else a if x==b else x for x in p]
    return tuple(p)


def profile(n,w):
    lab=list(range(n))
    for a,b in w:
        x,y=lab[a],lab[b]
        lab=[x if j==y else j for j in lab]
    return tuple(sorted((tuple(i for i,j in enumerate(lab) if j==v),
                         sum(lab[a]==v for a,b in w)) for v in set(lab)))


@lru_cache(None)
def literal(n,m,conn):
    return tuple(w for w in product(combinations(range(n),2),repeat=m)
                 if evaluate(n,w)==tuple(range(n)) and
                 (not conn or len(profile(n,w))==1))


def unpack(s,n,m,tag):
    """Use literal child indices in place of random recursive refinements."""
    top=s.A[n,m] if tag else s.Z[n,m]
    for r in range(top):
        C,H,bits=s.unpack(n,m,r,tag)
        w=[None]*m
        for pos,x in H:
            w[pos]=(x,x)
        for group,where,idx in C:
            for j,(a,b) in zip(where,literal(len(group),len(where),True)[idx],strict=True):
                w[j]=(group[a],group[b])
        yield tuple(w),bits,len(C)


def nonempty(n,m):
    """Inductive frequency test. Sum out the irrelevant lower sink ordering."""
    S=Tables(n,m)
    assert S.C[n,m]==len(literal(n,m,True))
    assert S.A[n-1,m]==n*len(literal(n,m,True))
    g=m//2-n+1
    assert g>=0
    count=Counter()
    seen=set()
    sink=factorial(n-1)
    # The non-special sink edges are ordinary and never examined by
    # marked graph transport. They alter only the final sink decoration.
    for i,(w,colors,c) in enumerate(unpack(S,n-1,m,True)):
        assert (w,colors) not in seen
        seen.add((w,colors))
        for j in range(1<<(m+g)):
            out=promote(n,w,colors,c,j*sink)
            count[out]+=sink
            if j==0 and i%101==0:
                for k in range(sink):
                    assert promote(n,w,colors,c,k,True)==out
    assert set(count)==set(literal(n,m,True))
    assert set(count.values())=={shrink(n,m)}
    emit('connected_exact',n=n,m=m,lower=len(seen),outputs=len(count),
         total=sum(count.values()),per_word=shrink(n,m),evaluated=sum(count.values())//sink)


def cycle_type(p):
    visited=set()
    out=[]
    for i in range(len(p)):
        if i not in visited:
            l=0
            while i not in visited:
                visited.add(i)
                l+=1
                i=p[i]
            out.append(l)
    return tuple(sorted(out))


def diagnostics(n,w):
    assert evaluate(n,w)==tuple(range(n))
    yield 'support',profile(n,w)
    yield 'edge_counts',tuple(sorted(Counter(w).items()))
    yield 'repeats',sum(a==b for a,b in zip(w,w[1:]))
    for j,t in enumerate(w):
        yield 'position',j,t
        yield 'prefix',j,cycle_type(evaluate(n,w[:j+1]))
        for r in (2,3,4,5):
            if r+j<=len(w):
                yield 'block',j,r,cycle_type(evaluate(n,w[j:j+r]))


def global_exact(n,m):
    S=Tables(n,m)
    ref=literal(n,m,False)
    actual=[w for w,_,_ in unpack(S,n,m,False)]
    assert len(ref)==S.total and Counter(ref)==Counter(actual)
    assert S.space==S.reserve*len(ref)
    assert S.space<=1<<S.bits<2*S.space
    assert S.decode(S.space) is None and S.decode(-1) is None
    profiles={profile(n,w) for w in ref}
    f=Counter(i for w in ref for i in diagnostics(n,w))
    assert f==Counter(i for w in actual for i in diagnostics(n,w))
    if S.space<=65536:
        words=Counter(S.decode(i,True) for i in range(1<<S.bits))
        invalid=words.pop(None,0)
        assert invalid==(1<<S.bits)-S.space
        assert words==Counter({w:S.reserve for w in ref})
    for i in (0,1,S.total-1,S.space-1):
        if i<S.space:
            assert S.decode(i,True) in ref
    emit('global_exact',n=n,m=m,words=len(ref),profiles=len(profiles),
         distinct_diagnostics=len(f),bits=S.bits,success=str(Fraction(S.space,1<<S.bits)),
         binary_exhausted=S.space<=65536)


def larger(n,m,seed):
    S=Tables(n,m)
    rng=Random(seed)
    P=set()
    for _ in range(6):
        w=S.sample(rng,True)
        assert len(w)==m and evaluate(n,w)==tuple(range(n))
        P.add(profile(n,w))
    emit('larger',n=n,m=m,seed=seed,distinct_profiles=len(P),trials=6,
         bits=S.bits,total_bits=S.total.bit_length(),acceptance=float(Fraction(S.space,1<<S.bits)))


def reverse(n,m,seed):
    rng=Random(seed)
    tokens=Counter()
    longest=0
    for _ in range(25):
        w=[(rng.randrange(i),i) for i in range(1,n)]
        w+=[tuple(sorted(rng.sample(range(n),2))) for _ in range(m//2-n+1)]
        w+=w[::-1]
        for j in range(5*m*m):
            k=rng.randrange(m-1)
            a,b=w[k:k+2]
            w[k:k+2]=b,tuple(sorted(sum(b)-x if x in b else x for x in a))
        G=graph(n,w,rng.getrandbits(m),rng.sample(range(n),n))
        g=m//2-n+1
        assert len(forest(G)[0])==g and read(G,True)[0]==tuple(w)
        D=Decorated(G,True,marking(G,True,rng.getrandbits(g)))
        low=convert(D,True)
        assert convert(low,True)==D
        _,F=split(D)
        inv=sum(1 for j,(_,a) in enumerate(F.charges) for _,b in F.charges[j+1:] if a>0>b)
        length=0
        while F.charges:
            i=next(i for i in range(len(F.charges)-1) if F.charges[i][1]>0>F.charges[i+1][1])
            F,token=reduce_one(F,i)
            tokens[token[0]]+=1
            length+=1
        assert length<=inv<=m*m//4
        longest=max(longest,length)
    emit('two_way',n=n,m=m,seed=seed,tokens=dict(tokens),longest=longest,trials=25)


if __name__=='__main__':
    for n,m in [(1,2),(4,1),(3,-2),(2,3)]:
        try:
            Tables(n,m)
        except ValueError:
            continue
        raise AssertionError('bad parameters accepted')
    for n in (2,3,4):
        for m in (0,2,4,6):
            global_exact(n,m)
    for n,m in [(3,4),(4,6),(8,14),(8,32),(13,42),(20,38),(20,80),(32,110)]:
        for seed in SEEDS:
            reverse(n,m,seed)
    for n,m in [(3,4),(4,4),(4,6),(8,14),(8,48),(16,100),(32,60),(64,44)]:
        for seed in SEEDS:
            larger(n,m,seed)
    for n,m in [(2,2),(2,4),(2,6),(3,4),(3,6),(4,6)]:
        nonempty(n,m)
