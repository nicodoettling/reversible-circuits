"""Exact tests of the deck coupling, changed absolute ranks and prefix packing."""
from collections import Counter
import json
from itertools import permutations, product, combinations
from fractions import Fraction as F
from functools import lru_cache


def row(test,**fields):
    print(json.dumps(dict(test=test,**fields),sort_keys=True))


orders=list(permutations(range(4)))


def moments():
    for M in (8,9,10,12,16,24,32):
        w=M-3
        total=2*w*24
        rate=[]
        for i,j in combinations(range(3,M-3),2):
            new=Counter({j-i:w*24})
            for ll in range(w):
                for p in orders:
                    def move(a):
                        return ll+p.index(a-ll) if ll<=a<ll+4 else a
                    both=ll<=i and j<ll+4
                    d=0 if both else move(j)-move(i)
                    assert d>=0
                    new[d]+=1
            assert sum(new.values())==total
            assert sum(d*v for d,v in new.items())==total*(j-i)
            var=F(sum((d-j+i)**2*v for d,v in new.items()),total)
            assert var>=F(1,2*w)
            rate.append(var)
        row('interior_moments',M=M,pairs=len(rate),minimum=str(min(rate)))


def apply(X,j,p):
    return X[:j]+tuple(X[j+a] for a in p)+X[j+4:]


@lru_cache(None)
def rank_order(S):
    arr=[tuple(S[i] for i in p) for p in orders]
    absolute=sorted(arr)
    return tuple(arr.index(w) for w in absolute),tuple(absolute.index(w) for w in arr)


def out(X,j,v):
    return apply(X,j,orders[rank_order(X[j:j+4])[0][v%24]])


def mapr(X,Y,sched,ranks,rv=False,cap=32):
    # All gates disjoint. Test the chronology, residue boundary and inverse.
    result=[]
    failed=False
    for j,u in zip(sched,ranks):
        diff=[i for i in range(len(X)) if X[i]!=Y[i]]
        a=b=u
        if not failed and diff:
            assert len(diff)==2
            if sum(j<=i<j+4 for i in diff)==1:
                if u>=cap-cap%24:
                    failed=True
                else:
                    old,new=(Y,X) if rv else (X,Y)
                    pos=rank_order(old[j:j+4])[0][u%24]
                    v=(u//24)*24+rank_order(new[j:j+4])[1][pos]
                    if rv:a=v
                    else:b=v
        result.append(a if rv else b)
        X=out(X,j,a)
        Y=out(Y,j,b)
    return tuple(result),X,Y,failed


def change():
    base=tuple(range(6))
    for cap in (24,32,49):
        for sched in [(2,0),(1,0),(2,1),(0,2)]:
            count=Counter()
            for i,j in [(0,1),(0,2),(1,3)]:
                other=list(base)
                other[i],other[j]=other[j],other[i]
                other=tuple(other)
                seen=set()
                for r in product(range(cap),repeat=len(sched)):
                    u,X,Y,bad=mapr(base,other,sched,r,cap=cap)
                    back,U,V,other_bad=mapr(base,other,sched,u,True,cap)
                    assert (back,U,V,other_bad)==(r,X,Y,bad)
                    if not bad:
                        assert X==Y or sum(x!=y for x,y in zip(X,Y))==2
                    count['failed' if bad else 'met' if X==Y else 'unmet']+=1
                    seen.add(u)
                assert len(seen)==cap**len(sched)
            row('absolute_rank_map',cap=cap,schedule=sched,**count)


def prefix():
    # An exhaustive small test of the advice lemma independent of its
    # asymptotic tail. There are four columns and four rows.
    for num in range(5):
        minimum=256
        tested=0
        for bad in combinations(range(16),num):
            D=set(bad)
            good_tables=0
            for b in product(range(4),repeat=4):
                if any(sum(4*(x^b[v])+v in D for v in range(4))>2 for x in range(4)):
                    continue
                good_tables+=1
                if good_tables==1:
                    P={}
                    for x in range(4):
                        vals=[4*(x^b[v])+v for v in range(4)]
                        for idx,z in enumerate(sorted(vals,key=lambda z:z not in D)):
                            P[4*idx+x]=z
                    assert len(set(P.values()))==16
                    assert D.issubset({P[i] for i in range(8)})
            minimum=min(minimum,good_tables)
            tested+=1
        assert minimum>0
        row('prefix_tables',bad_size=num,sets=tested,min_successful_tables=minimum)


moments()
change()
prefix()

