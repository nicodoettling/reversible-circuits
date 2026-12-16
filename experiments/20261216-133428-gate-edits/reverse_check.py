"""Audit deterministic witnesses and the one-label reverse-particle charge."""
from collections import Counter
from itertools import product
from fractions import Fraction as F
from release import spellings, free, labelset, collision_counts, decision_tail
from check import identities, emit, evaluate
from carrier import conj


def deterministic(w,a):
    # Stay at a or follow every swap. The forced choices agree on the
    # unordered carrier even with nonconsecutive original slots.
    start=next(i for i,t in enumerate(w) if a in t)
    t=w[start]
    b=next(x for x in t if x!=a)
    bits=[]
    for j in range(start+1,len(w)):
        u=w[j]
        if u==t:
            return start,j,bits
        if b in u:
            bits.append((1,))
            b=next(x for x in u if x!=b)
            t=tuple(sorted((a,b)))
        elif a in u:
            bits.append((0,))
        else:
            bits.append((0,1))
    raise AssertionError('no return')


def check(n,m):
    totals=Counter()
    for w in sorted(identities(n,m)):
        active=tuple(x for x in w if x not in free(w))
        if not active:
            continue
        v=len(labelset(active))
        candidates={}
        for i,j,bits,y in spellings(w):
            z=y[j]
            rem=y[:j-1]+y[j+1:]
            lost=set(z)-labelset(rem)
            assert len(lost)<=1
            keep=tuple(t for t in rem if t not in free(rem))
            vp=len(labelset(keep))
            assert vp<=v<=vp+5
            totals['lose' if lost else 'retain']+=1
            x=w[i]
            h=0
            for b,t in zip(bits,w[i+1:j]):
                h+=len(set(t)&set(x))==1
                if b:
                    x=conj(t,x)
            assert x==z
            candidates[i,j,bits]=h
            if lost:
                a=next(iter(lost))
                h0=0
                x=z
                for bit,u in reversed(list(zip(bits,y[i:j-1]))):
                    assert a not in u and a in x
                    b=next(j for j in x if j!=a)
                    if b in u:
                        h0+=1
                        if bit:
                            b=next(j for j in u if j!=b)
                    if bit:
                        x=conj(u,x)
                    assert x==tuple(sorted((a,b)))
                assert h==h0 and x==w[i]
                if z not in free(rem) and not (set(z)&labelset(keep)):
                    assert h<=2
        total=Counter()
        for a in labelset(active):
            i,j,rule=deterministic(w,a)
            h=sum(len(x)==1 for x in rule)
            totals['trajectory']+=1
            for tape in product(*rule):
                assert candidates[i,j,tape]==h
                total[i,j,tape]+=F(1,v*2**(j-i-1-h))
        assert sum(total.values())==1
        for (i,j,tape),p in total.items():
            assert p*2**(j-i-1)*v<=2*2**candidates[i,j,tape]
    emit('lost_reverse',n=n,m=m,totals=totals)


def tail(n,r):
    E=[(i,j) for i in range(n) for j in range(i+1,n)]
    checks=0
    for w in product(E,repeat=r):
        R=collision_counts(w)
        assert R==collision_counts(w[::-1])
        q=decision_tail(w[::-1],{i:F(1,n) for i in range(n)})
        for h,a in enumerate(q):
            assert a*a<=a*n/2**h+R
            checks+=1
    emit('reverse_list',n=n,r=r,checks=checks)


if __name__=='__main__':
    for n,m in [(2,4),(3,4),(3,6),(4,4),(4,6),(5,6)]:
        check(n,m)
    for n,r in [(3,6),(4,4)]:
        tail(n,r)
