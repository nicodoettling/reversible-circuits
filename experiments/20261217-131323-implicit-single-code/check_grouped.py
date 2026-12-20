"""Audit the profile order, equal multiplicities, and finite cut bounds."""
from collections import Counter
import json
from random import Random
from codebook import Grouped,Codebook
from walk import make_cursor
from check_sampler import literal,diagnostics,profile,evaluate,SEEDS


def counts(w):
    labels=sorted({x for t in w for x in t})
    small=[tuple(labels.index(x) for x in t) for t in w]
    v=len(labels)
    assert evaluate(v,small)==tuple(range(v))
    q=sum(len(g)==k==2 for g,k in profile(v,small))
    return q,v


def check(n,m):
    S=Grouped(n,m)
    assert S.total==Codebook(n,m).total
    C=make_cursor(S)
    intervals=list(S.intervals())
    last=0
    statuses=Counter()
    for key,a,b in intervals:
        assert a==last and b>a
        last=b
        for r in (a,b-1,(a+b)//2):
            w,mark=S.decode(r,True,True)
            assert counts(w)==key and S.encode(w,mark)==r
        statuses[key]=(b-a)//S.reserve
    assert last==S.space
    K=1<<C.h
    T=1<<(max(1,S.bits)-C.h)
    # At any fixed suffix y the counts change only at endpoint residues.
    residues={0}|{x%T for _,a,b in intervals for x in (a,b)}
    for y in residues:
        full=0
        for key,a,b in intervals:
            ways=(b-1-y)//T-(a-1-y)//T
            assert abs(ways*T-(b-a))<T
            full+=ways
        assert full==(S.space-1-y)//T+1
    done=0
    if n<=4 and m<=6:
        ref=literal(n,m,False)
        assert Counter(map(counts,ref))==statuses
        actual=Counter()
        seen=set()
        hist=Counter(z for w in ref for z in diagnostics(n,w))
        for w in ref:
            a,width,_=S.layout[counts(w)]
            marks=range(S.reserve) if S.space<=200000 else [0,1,S.reserve//2,S.reserve-1]
            for mark in marks:
                r=S.encode(w,mark)
                assert a*S.reserve<=r<(a+width)*S.reserve and r not in seen
                seen.add(r)
                got,t=S.decode(r,False,True)
                assert (got,t)==(w,mark)
                actual[got]+=1
        assert actual==Counter({w:len(marks) for w in ref})
        obs=Counter()
        for w,k in actual.items():
            for z in diagnostics(n,w):
                obs[z]+=k
        assert obs==Counter({x:y*len(marks) for x,y in hist.items()})
        done=len(seen)
        assert S.space>200000 or done==S.space
    else:
        for seed in SEEDS:
            rng=Random(seed)
            for _ in range(8):
                r=rng.randrange(S.space)
                w,aux=S.decode(r,True,True)
                assert S.encode(w,aux)==r
                done+=1
    print(json.dumps(dict(n=n,m=m,ranks=done,profiles=len(intervals),suffix_classes=len(residues),
                          bits=S.bits,h=C.h,L=C.L,all_ranks=done==S.space,passed=True),
                     sort_keys=True),flush=True)


if __name__=='__main__':
    for n in (2,3,4):
        for m in (0,2,4,6):
            check(n,m)
    for n,m in ((6,8),(10,12),(100,20),(2**256,12),(2**1024,6)):
        check(n,m)
