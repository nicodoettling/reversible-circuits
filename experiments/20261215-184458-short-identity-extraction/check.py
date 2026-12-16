"""Finite exact checks with a literal enumeration independent of the tail recurrence."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product as words, combinations, permutations
from math import factorial, comb
from pathlib import Path
import json
import random
import platform

from sampler import (Schedule, Tail, bridge, constraints, greedy, inv, mul,
                     product, raw_tape, record, uniform_witness, witness_tables)


def literal(n, w):
    # Evaluate by applying gates rightmost first to each label separately.
    q = list(range(n))
    for a,b in reversed(w):
        q = [a if x == b else b if x == a else x for x in q]
    return tuple(q)


def alphabet(n, colors):
    return [(i,j,c) for i in range(n) for j in range(n)
            for c in (range(colors) if i == j else [-1])]


def emitted(tape):
    return tuple(tuple(sorted((i, j))) for i, j, _ in tape if i != j)


def audit_tapes(s, targets):
    n = s.n
    a,b = s.counts()
    abc = alphabet(n, s.groups)
    xyz = alphabet(n, 1)
    sizes, allocations, images, rates = Counter(), Counter(), defaultdict(set), Counter()
    witnesses = {}
    seen = 0
    for first in words(abc, repeat=s.t):
        x = emitted(first)
        for last in words(xyz, repeat=s.u):
            y = emitted(last)
            rec = record(s, first+last, True)
            assert rec.deck == literal(n, x+y)
            assert rec.recover(rec.deck) == (x,y)
            assert rec.deck not in images[rec.public]
            images[rec.public].add(rec.deck)
            sizes[len(rec.free)] += 1
            if len(x)+len(y) == a+b:
                rates[x+y] += 1
            state = (rec.free, tuple(None if i in rec.free else v for i,v in enumerate(rec.deck)))
            witnesses[state] = rec
            seen += 1
    for public, reachable in images.items():
        fixed = public[-1][1]
        assert len(reachable) == factorial(fixed.count(None))
        assert all(all(x is None or x == y for x,y in zip(fixed,p)) for p in reachable)
        allocations[len(reachable)] += 1
    edges = list(combinations(range(n),2))
    assert len(rates) == len(edges)**(a+b) and len(set(rates.values())) == 1
    outcome = []
    for m,g in targets:
        ell = m-a-b
        tails = list(words(edges,repeat=ell))
        tail_products = [literal(n,w) for w in tails]
        for rec in witnesses.values():
            start, end = constraints(n,g,rec.deck,rec.free)
            dp = Tail(n,ell,start,end)
            k = len(rec.free)
            count = sum(all(mul(g,inv(z))[j] == rec.deck[j] for j in end) for z in tail_products)
            assert count == dp.count
            # The actual acceptance threshold must fit, including in these small examples.
            assert count*factorial(n) <= 4*len(tails)*factorial(k)
            if count:
                z = dp.sample(random.Random(451))
                assert all(mul(g,inv(literal(n,z)))[j] == rec.deck[j] for j in end)
        # Each public record has k! equiprobable tapes. After weighting
        # and uniform compatible-tail selection the denominator k! cancels.
        # Each original good tape and its suffix now carry the same mass.
        mass = Counter()
        for w in words(edges, repeat=m):
            if literal(n,w) == g:
                mass[w] += F(rates[w[:a+b]]*factorial(n), seen*4*len(tails))
        assert len(set(mass.values())) == 1
        assert all(literal(n,w) == product(n,w) == g for w in mass)
        outcome.append(dict(m=m,g=g,tail=ell,words=len(mass),
                            trial_success=str(sum(mass.values())),each=str(min(mass.values()))))
    return dict(schedule=vars(s),counts=[a,b],tapes=seen,records=len(images),k_histogram=sizes,
                multiplicities=allocations,states=len(witnesses),targets=outcome)


def arbitrary_hidden(seed):
    rng = random.Random(seed)
    trials = transfers = changed = 0
    for n in (6, 9, 12):
        # Deliberately more groups than the runtime proof needs, to force transfers.
        s = Schedule(n,3,4,36,22)
        for _ in range(250):
            tape = tuple(raw_tape(s,rng))
            rec = record(s,tape,True)
            f = list(rec.free)
            z = list(rec.deck)
            rng.shuffle(f)
            for i,j in zip(sorted(rec.free),f):
                z[i] = rec.deck[j]
            # Invert to the full ordered, tagged tape with the public data.
            history = [event for event in rec.public if event[0] in ('insert','plain')]
            reverse = []
            p = z.copy()
            colors = {}
            for event in history[:s.t]:
                if event[0] == 'insert':
                    _, c, i, _ = event
                    if i in colors and colors[i] > c:
                        transfers += 1
                    colors[i] = c
                else:
                    _,i,j,_ = event
                    colors[i],colors[j] = colors.get(j,3),colors.get(i,3)
                    colors = {a:v for a,v in colors.items() if v != 3}
            for event in reversed(history):
                if event[0] == 'insert':
                    _,c,i,v = event
                    j = p.index(v)
                    tag = c if i == j else -1
                else:
                    _,i,j,tag = event
                reverse.append((i,j,tag))
                p[i],p[j] = p[j],p[i]
            assert p == list(range(n))
            other = tuple(reversed(reverse))
            true = record(s,other,True)
            assert true.public == rec.public and true.deck == tuple(z)
            assert rec.recover(tuple(z)) == (emitted(other[:s.t]),emitted(other[s.t:]))
            changed += int(tape != other)
            trials += 1
    return dict(seed=seed,trials=trials,changed=changed,transfers=transfers)


def projection_and_bias():
    n,m,M = 3,4,6
    es = tuple(combinations(range(n),2))
    e = tuple(range(n))
    hosts = [w for w in words(es,repeat=M) if literal(n,w) == e]
    target = [w for w in words(es,repeat=m) if literal(n,w) == e]
    by_mask = []
    rng = random.Random(901)
    post = Counter()
    for w in hosts:
        found = [tuple(w[i] for i in ids) for ids in combinations(range(M),m)]
        successes = [z for z in found if literal(n,z) == e]
        assert len(successes)==witness_tables(n,w,m)[-1][m].get(e,0)
        ids=uniform_witness(n,w,m,rng)
        assert (ids is not None)==bool(successes)
        if successes:
            assert len(ids)==m and tuple(sorted(set(ids)))==ids
            assert tuple(w[i] for i in ids) in successes
            for z in successes:
                post[z] += F(1,len(successes))
    for ids in combinations(range(M),m):
        counts = Counter(tuple(w[i] for i in ids) for w in hosts)
        row = [counts[v] for v in target]
        assert min(row) == max(row)
        by_mask.append(sum(row))
    tv = sum(abs(post[v]/sum(post.values())-F(1,len(target))) for v in target)/2
    assert len(set(by_mask)) == 1 and tv>0
    return dict(n=n,m=m,M=M,hosts=len(hosts),witness_seed=901,fixed_mask_success=str(F(by_mask[0],len(hosts))),
                successful_hosts=int(sum(post.values())),uniform_witness_tv=str(tv))


def extract_law():
    # Exhaust all S4, M=8 sources via exact multiplicities of length-three suffixes.
    # B=2, A has two letters and reservoir has three. These toy clocks are
    # shorter than the theorem, so use the precise valid ratio for this fiber.
    n=4
    es=tuple(combinations(range(n),2))
    all_tails = Counter(literal(n,w) for w in words(es,repeat=3))
    bridge_tails = defaultdict(list)
    for w in words(es,repeat=2):
        bridge_tails[literal(n,w)].append(w)
    source_mass=0
    law = Counter()
    uncorrected = Counter()
    for w in words(es,repeat=5):
        h = inv(literal(n,w))
        den = all_tails[h]
        assert den>0
        source_mass += den
        options = bridge_tails[inv(literal(n,w[:2]))]
        coin = F(len(options)*len(es),4*den)
        assert 0<coin<=1
        for z in options:
            hit = greedy(w[2:],z)
            if hit is None:
                continue
            out=w[:2]+tuple(w[2+j] for j in hit)
            assert literal(n,out) == tuple(range(n))
            law[out] += den*coin/len(options)
            uncorrected[out] += F(den,len(options))
    assert len(law)==120 and len(set(law.values()))==1
    total=sum(uncorrected.values())
    tv=sum(abs(p/total-F(1,120)) for p in uncorrected.values())/2
    return dict(n=n,M=8,m=4,hosts=source_mass,outputs=len(law),
                success=str(sum(law.values())/source_mass),uncorrected_tv=str(tv))


def partial_and_support():
    # Keep a nine-position group on ten labels. It reaches 9/10 at
    # the midpoint. The last label is an actual nonempty tuple constraint.
    s = Schedule(10,1,1,1,16)
    tape = [(0,0,0)] + [(i,0,-1) for i in range(1,9)] + [(0,0,0)]*8
    rec = record(s,tape,True)
    assert rec.free == frozenset(range(9))
    n=10
    e=tuple(range(n))
    edges=list(combinations(range(n),2))
    hits=Counter(literal(n,w)[9] for w in words(edges,repeat=3))
    rng=random.Random(3107)
    for j in range(n):
        g = tuple(j if i == 9 else 9 if i == j else i for i in range(n))
        start,target=constraints(n,g,rec.deck,rec.free)
        assert start==(j,) and target==(9,)
        dp=Tail(n,3,start,target)
        assert dp.count==hits[j]  # reversal bijects the two directions
        tail=dp.sample(rng)
        deck=mul(g,inv(literal(n,tail)))
        a,b=rec.recover(deck)
        assert literal(n,a+b+tail)==g
    # Partial tuple DP in both directions for all images of two labels.
    sub=list(permutations(range(5),2))
    es=list(combinations(range(5),2))
    ps=[literal(5,w) for w in words(es,repeat=3)]
    for st in sub:
        counts=Counter(tuple(p[i] for i in st) for p in ps)
        for dest in sub:
            dp=Tail(5,3,st,dest)
            assert dp.count==counts[dest]
            if dp.count:
                q=literal(5,dp.sample(rng))
                assert tuple(q[i] for i in st)==dest
    # Independently test the last-use encoding on every small identity.
    by_size={}
    for n,m in [(2,2),(3,4),(4,4),(4,6),(5,6)]:
        es=list(combinations(range(n),2))
        e=tuple(range(n))
        hist=Counter()
        for w in words(es,repeat=m):
            if literal(n,w)!=e:
                continue
            last={i:t for t,pair in enumerate(w) for i in pair}
            for i,t in last.items():
                a,b=w[t]
                j=b if a==i else a
                assert literal(n,w[:t])[j]==i
            v=len(last)
            assert 2*len(set(last.values()))>=v
            hist[v]+=1
        for v,c in hist.items():
            r=(v+1)//2
            assert c<=comb(n,v)*comb(m,r)*comb(v,2)**(m-r)*v**r
        for v in range(2,n+1):
            assert sum(hist.values())*factorial(v)>=comb(v,2)**m
        by_size[f'{n},{m}']=dict(hist)
    return dict(seed=3107,partial=10,ordered_pairs=400,by_size=by_size)


def boundaries():
    for n in (2,3,4):
        e=tuple(range(n))
        for m in (0,2,4,6):
            w=bridge(n,m,e,random.Random(42))
            assert len(w)==m and literal(n,w)==e
        try:
            bridge(n,3,e,random.Random(42))
        except ValueError:
            pass
        else:
            raise AssertionError('odd identity')
    return 'passed'


if __name__ == '__main__':
    data=[dict(section='environment',python=platform.python_version(),boundaries=boundaries())]
    for n,t,u,ms in [(2,1,1,[2,4]),(3,2,2,[4,5,6]),(4,2,2,[4,5,6]),(3,3,2,[6])]:
        base=tuple(range(n))
        g=(1,0)+base[2:]
        s=Schedule(n,2,2,t,u)
        row=audit_tapes(s,[(m,g if m%2 else base) for m in ms])
        data.append(dict(section='exact_tapes',**row))
    for seed in (71,991,1543):
        data.append(dict(section='inverse',**arbitrary_hidden(seed)))
    data.append(dict(section='witness',**projection_and_bias()))
    data.append(dict(section='extract',**extract_law()))
    data.append(dict(section='partial_and_support',**partial_and_support()))
    for r in data:
        print(r)
    Path('results.jsonl').write_text(''.join(json.dumps(row)+'\n' for row in data))
