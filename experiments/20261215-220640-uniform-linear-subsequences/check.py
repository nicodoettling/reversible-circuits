"""Finite exact tests. Enumerate position laws and auxiliary letter weights."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial
from pathlib import Path
import json
import platform
import random

from positions import (BridgeCounts,Certified,edges,emissions,exact,insertions,
                       light_trial,short,top_bound)


def literal(n,w):
    p=list(range(n))
    for a,b in reversed(w):
        p=[b if i==a else a if i==b else i for i in p]
    return tuple(p)


def long_host(n,M,rng):
    # A short last block suffices. The prefix must be reweighted by
    # its actual completion count before drawing that block.
    b=2*n*n.bit_length()
    if M<b:
        return BridgeCounts(n,M).word(rng)
    abc=edges(n)
    e=tuple(range(n))
    while True:
        pref=tuple(rng.choice(abc) for _ in range(M-b))
        tail=short.Tail(n,b,short.product(n,pref),e)
        den=4*len(abc)**b
        num=factorial(n)*tail.count
        assert num<=den
        if rng.randrange(den)<num:
            w=pref+tail.sample(rng)
            assert literal(n,w)==e
            return w


def words(n,m):
    e=tuple(range(n))
    return [w for w in product(edges(n),repeat=m) if literal(n,w)==e]


def witnesses(n,H,m):
    e=tuple(range(n))
    return {js for js in combinations(range(len(H)),m)
            if literal(n,[H[i] for i in js])==e}


def emission_check(n,r):
    totals=Counter()
    d=len(edges(n))
    M=0
    worst=F()
    for w in product(edges(n),repeat=r):
        outgoing=Counter()
        p=literal(n,w)
        for a,t,v in emissions(n,w):
            assert p==literal(n,(t,)+v)
            totals[t,v]+=a
            outgoing[t]+=a
            M+=1
        if r<=d:
            assert sum(outgoing.values())<=F(d,d-r+2) if r>=2 else sum(outgoing.values())==1
            assert max(outgoing.values(),default=0)<=F(1,r)+F(1,max(1,d-r+2))
        worst=max(worst,sum(outgoing.values()))
    assert len(totals)==d**r and set(totals.values())=={1}
    return dict(test='emissions',n=n,r=r,words=len(totals),paths=M,max_out=str(worst))


def count_check(n,m):
    T=BridgeCounts(n,m)
    abc=T.abc
    prev=Counter({T.e:1})
    c=0
    for r in range(1,m+1):
        layer=Counter()
        rows=defaultdict(Counter)
        for w in product(abc,repeat=r):
            x=literal(n,w)
            layer[x]+=1
            rows[x][w[0]]+=1
        for g,den in layer.items():
            p=short.inv(g)
            table={t:a for a,t,q in T.weights(p,r)}
            assert table=={t:F(u,den) for t,u in rows[g].items()}
            assert max(table.values())<=top_bound({(0,1):[0]},r,T.d)
            c+=1
        prev=layer
    return dict(test='endpoint',n=n,m=m,rows=c,identities=prev[T.e])


def certified_distribution(C):
    n,H,m=C.n,C.host,C.m
    T=C.table
    law=Counter()
    paths=0
    work=[(0,(),T.e,F(1))]
    while work:
        level,prefix,p,mass=work.pop()
        if level==len(C.layers):
            paths+=1
            assert p==T.e
            law[prefix]+=mass
            continue
        lo=prefix[-1]+1 if prefix else 0
        opts=C.layers[level][lo]
        total=sum(v[0] for v in opts)
        for u,end,caps in opts:
            inner=[(frozenset(),p,mass*u/total)]
            while inner:
                used,x,prob=inner.pop()
                k=len(used)
                if k==len(caps):
                    work.append((level+1,prefix+tuple(sorted(used)),x,prob))
                    continue
                choices=({H[end]:[end]} if k==len(caps)-1 else
                         insertions(n,H,used,lo,end))
                actual=F(0)
                for a,t,y in T.weights(x,m-len(prefix)-k):
                    for j in choices.get(t,[]):
                        next_set=used|{j}
                        assert literal(n,[H[i] for i in prefix+tuple(sorted(next_set))])==y
                        inner.append((next_set,y,prob*a/caps[k]))
                        actual+=a
                assert actual<=caps[k]
    valid=witnesses(n,H,m)
    assert set(law)==valid
    assert paths==len(valid)*prod_fac(C.parts)
    assert all(value==1/(T.mass*C.bound) for value in law.values())
    return paths,len(valid),sum(law.values())


def prod_fac(sizes):
    out=1
    for b in sizes:
        out*=factorial(b-1)
    return out


def cert_check(n,m,M,blocks,subset=None):
    T=BridgeCounts(n,m)
    Hs=words(n,M)
    rng=random.Random(3107)
    if subset and subset<len(Hs):
        Hs=rng.sample(Hs,subset)
    tests=paths=hits=miss=0
    mins=F(1)
    for H in Hs:
        for b in blocks:
            c=Certified(n,H,m,b,T)
            p,h,s=certified_distribution(c)
            mask=c.sample(rng,attempts=2)
            if h:
                assert mask in witnesses(n,H,m)
                mins=min(mins,s)
            else:
                assert mask is None
            tests+=1
            paths+=p
            hits+=h
            miss+=int(h==0)
    return dict(test='certified',n=n,m=m,M=M,blocks=blocks,seed=3107,
                hosts=len(Hs),host_blocks=tests,paths=paths,witnesses=hits,
                empty=miss,min_nonempty_success=str(mins))


def light_distribution(n,H,m,W):
    M=len(H)
    d=len(edges(n))
    law=Counter()
    small=Counter()
    peak=F(0)
    paths=0
    stack=[(w,frozenset(),F(1,len(W)),F(1)) for w in W]
    while stack:
        w,I,p,z=stack.pop()
        if not w:
            js=tuple(sorted(I))
            law[js]+=p*z
            small[js]+=p*min(1,z)
            peak=max(peak,z)
            paths+=1
            continue
        groups=insertions(n,H,I)
        row=[(a,j,v) for a,t,v in emissions(n,w) for j in groups.get(t,[])]
        u=sum(x[0] for x in row)
        for a,j,v in row:
            stack.append((v,I|{j},p*a/u,z*u*F(d,M-len(I))))
    valid=witnesses(n,H,m)
    assert set(law)==valid
    assert all(q==F(d**m,comb(M,m)*len(W)) for q in law.values())
    return paths,peak,len(set(small.values()))>1


def light_check(n,m,M,k):
    rng=random.Random(77)
    W=words(n,m)
    if M<=6:
        Hs=words(n,M)
        Hs=rng.sample(Hs,min(k,len(Hs)))
    else:
        tb=BridgeCounts(n,M)
        Hs=[tb.word(rng) for _ in range(k)]
    paths=biased=0
    peak=F()
    for H in Hs:
        p,z,b=light_distribution(n,H,m,W)
        paths+=p
        biased+=b
        peak=max(peak,z)
    return dict(test='light',n=n,m=m,M=M,seed=77,hosts=len(Hs),paths=paths,
                max_weight=str(peak),biased_if_cap_one=biased)


def boundary():
    rng=random.Random(106)
    for n in (2,3,4):
        H=BridgeCounts(n,6).word(rng)
        assert exact(n,H,0,rng)==()
        assert exact(n,H,3,rng) is None
        assert exact(n,H,8,rng) is None
        for m in (2,4,6):
            valid=witnesses(n,H,m)
            out=exact(n,H,m,rng,b=3)
            assert (out in valid if valid else out is None)
    H=edges(4)
    assert exact(4,H,2,rng) is None
    return dict(test='boundaries',seed=106,python=platform.python_version(),status='passed')


if __name__=='__main__':
    rows=[boundary()]
    for n,r in [(2,2),(3,2),(3,3),(4,2),(4,3),(4,4),(4,5),(5,4)]:
        rows.append(emission_check(n,r))
    for n,m in [(3,4),(4,6),(5,4)]:
        rows.append(count_check(n,m))
    for args in [(3,4,6,[1,2,3,4]),(4,4,6,[2,3,4],150),(4,6,6,[3,4,6],160),
                 (3,6,8,[3,5],40)]:
        rows.append(cert_check(*args))
    for args in [(3,2,4,27),(3,4,6,30),(4,4,6,12),(4,4,8,6)]:
        rows.append(light_check(*args))
    for row in rows:
        print(row)
    Path('results.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in rows))
