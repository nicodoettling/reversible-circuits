"""Audit pair deletion, insertion multiplicity and preimage counts on small alphabets."""
from itertools import product,combinations,permutations
from collections import Counter,defaultdict
from functools import lru_cache
from sparse import trace,emit,commute
from fractions import Fraction

A=(0,1,2)
B=(0,2,3) # commutes with A
C=(4,0,5) # does not
D=(6,7,8)
E=(9,10,11)
F=(12,13,14)
alphabet=(A,B,C,D,E,F)

def pairs(w):
    return [(i,j) for i,j in combinations(range(len(w)),2)
            if w[i]==w[j] and all(commute(w[i],x) for x in w[i+1:j])]

@lru_cache(None)
def reduce(w):
    p=pairs(w)
    if not p:return trace(w),1
    v=Counter()
    for i,j in p:
        x,t=reduce(w[:i]+w[i+1:j]+w[j+1:])
        v[x]+=t
    assert len(v)==1
    return next(iter(v.items()))

def accept(w):
    rest=list(w)
    while rest:
        S=set(rest.pop())
        l=1
        while True:
            for i,g in enumerate(rest):
                if S.intersection(g):
                    l+=1; S.update(rest.pop(i)); break
            else:break
        if 2*l+1-len(S)>3:return False
    return True

def insertions(w,r):
    if r==0:yield w;return
    for v in insertions(w,r-1):
        for i,j in combinations(range(len(v)+2),2):
            for g in alphabet:
                yield v[:i]+(g,)+v[i:j-1]+(g,)+v[j-1:]

def fresh(w):
    S={x for g in w for x in g}
    return [g for g in alphabet if not S.intersection(g)]

def check(m):
    from math import factorial
    c=Counter()
    legal=defaultdict(set)
    core=defaultdict(set)
    for w in product(alphabet,repeat=m):
        y,h=reduce(w)
        c["words"]+=1
        c["orders_checked"]+=h
        if not accept(w):continue
        c["accepted"]+=1
        p=pairs(w)
        r=(m-len(y))//2
        assert h==factorial(r) and len(p)==r
        c["pairs_"+str(r)]+=1
        if not r:continue
        z=tuple(v for k,v in enumerate(w) if not any(k in a for a in p))
        assert trace(z)==y
        legal[y].add(w)
        core[y].add(z)
        if any(i<k<j<t for (i,j),(k,t) in permutations(p,2)):c["crossing"]+=1
        if any(i<k<t<j for (i,j),(k,t) in permutations(p,2)):c["nested"]+=1
        if any(set(w[i]).intersection(g) for i,_ in p for g in z):c["shared"]+=1
    by_d=Counter()
    for y,good in legal.items():
        r=(m-len(y))//2
        got=Counter()
        for z in core[y]:
            for w in insertions(z,r):
                if w in good:got[w]+=1
        assert set(got)==good and set(got.values())=={factorial(r)}
        c["proposed_and_kept"]+=sum(got.values())
        # Replace the first pair index by a disjoint label.
        weights=Counter()
        incoming=Counter()
        bounded=True
        for w in good:
            i,j=pairs(w)[0]
            fs=fresh(w[:i]+w[i+1:j]+w[j+1:])
            if not fs:
                bounded=False
                c["no_fresh_on_toy"]+=1
            by_d[len(fs)]+=1
            for g in fs:
                z=w[:i]+(g,)+w[i+1:j]+(g,)+w[j+1:]
                assert z in good
                weights[z]+=Fraction(1,len(fs))
                incoming[z]+=1
        assert not incoming or max(incoming.values())<=r*len(alphabet)
        if bounded:assert sum(weights.values())==len(good)
        c["max_incoming"]=max([c["max_incoming"]]+list(incoming.values()))
    c["deletion_fibers"]=len(legal)
    emit(m=m,alphabet=alphabet,counts=dict(c),fresh_choices=dict(by_d))

if __name__=="__main__":
    for m in [4,5,6]:check(m)
