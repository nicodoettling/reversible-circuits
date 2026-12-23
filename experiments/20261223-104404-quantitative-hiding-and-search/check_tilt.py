"""Exact tests of the tilted private-order calculation."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import comb
from check_prefix import emit


def extract(v,fixed,width):
    bits=[]
    good=True
    for start in range(0,len(v),width):
        acc=0
        ok=False
        for i in range(start,start+width,2):
            if v[i]!=v[i+1]:
                acc^=v[i]
                if i not in fixed and i+1 not in fixed:
                    ok=True
        good &= ok
        bits.append(acc)
    return good,tuple(bits)


def restricted():
    checked=success=0
    n=8
    for count in range(4):
        for f in combinations(range(n),count):
            hist=defaultdict(Counter)
            for v in product(range(2),repeat=n):
                good,bits=extract(v,set(f),4)
                key=sum(v),tuple(v[i] for i in f)
                hist[key][bits]+=int(good)
            for counts in hist.values():
                vals=[counts[b] for b in product(range(2),repeat=2)]
                assert len(set(vals))==1
                checked+=1
                success+=sum(vals)>0
    emit("Slice with fixed assignments, uniform seed on the good event",
         fixed_cases=checked,positive_good=success)


def pulled():
    # A reduced template gives one of three real gates on {0,1,4}, or null.
    v=(0,1,0,1,1,0,1,0)
    templates=[(min(a,b),max(a,b),t) for a,b,t in [(1,4,0),(0,4,1),(0,1,4)]]
    wanted=(0,2,4)
    tab=defaultdict(Counter)
    ok=0
    for p in permutations(range(8)):
        inv=tuple(p.index(z) for z in range(8))
        names=tuple(p[z] for z in wanted)
        good,bits=extract(tuple(v[z] for z in inv),set(names),4)
        if not good:
            continue
        tab[names][bits]+=1
        z=bits[0]*2+bits[1]
        pulled=None
        if z!=3:
            a,b,c=templates[z]
            pulled=(*sorted([inv[a],inv[b]]),inv[c])
        target=(*sorted(names[:2]),names[-1])
        assert (pulled==wanted)==(z!=3 and templates[z]==target)
        ok+=pulled==wanted
    expected=0
    for names,hist in tab.items():
        assert len(hist)==4 and len(set(hist.values()))==1
        if (*sorted(names[:2]),names[-1]) in templates:
            expected+=sum(hist.values())//4
    assert ok==expected and ok>0
    emit("Pulled-back proposal under all 8! relabelings",
         image_conditionings=len(tab),predicted=expected,observed=ok)


def kernel():
    checks=classes=0
    for d in range(2,9):
        N=1<<(d-1).bit_length()
        for eps in [Q(1,2),Q(1,8),Q(1,128)]:
            p=eps/N
            for x,y in product(range(d),repeat=2):
                g=lambda val:-(val==y)/p+1/(p*(1-p)*d)
                row=sum((1-eps*(v==x))*g(v) for v in range(d))
                null=(N-d)*sum(g(v) for v in range(d))/d
                assert (row+null)/N==int(x==y)
                checks+=1
            for c in range(1,d+1):
                for v in range(N):
                    Z=1-eps*int(v<c)/c
                    law=[(1-eps*(a==v))/(c*Z) for a in range(c)]
                    assert sum(law)==1 and min(law)>0
                    assert sum(abs(x-1/Q(c)) for x in law)<=2*eps
                    classes+=1
    emit("Null proposals and all initial class sizes",inversions=checks,
         normalized_classes=classes)


def truncation():
    cases=0
    for m in range(1,23):
        eps=Q(1,4*m)
        for hits in range(m+1):
            for d in range(m+1):
                approx=sum(comb(hits,i)*(-eps)**i for i in range(d+1))
                assert abs((1-eps)**hits-approx)<=2*(m*eps)**(d+1)
                cases+=1
    emit("All truncations with at most 22 potential matches",cases=cases)


if __name__=="__main__":
    restricted()
    pulled()
    kernel()
    truncation()
