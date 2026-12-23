"""Exact controls for tape binding, actual SAT labels and stream hybrids."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from json import dumps
from pathlib import Path
from math import isqrt
import importlib.util

file = Path(__file__).resolve().parents[1] / '20261221-141808-unmarked-clock' / 'check.py'
spec = importlib.util.spec_from_file_location('clockproof',file)
clockproof = importlib.util.module_from_spec(spec)
spec.loader.exec_module(clockproof)


def emit(case,**data):
    print(dumps(dict(test=case,**data),sort_keys=True))


def maps(d,n):
    b = d+3*n
    m = 1<<b
    u = 1<<d
    all_values = []
    for z in range(1<<(d+b-1)):
        col = [(z>>(d-1-j))&(m-1) for j in range(d)]
        images = [0]
        for c in col:
            images += [x^c for x in images]
        all_values.append(images)
    for v in range(1,u):
        hist = Counter(row[v] for row in all_values)
        assert len(hist)==m and set(hist.values())=={1<<(d-1)}
    emit("Toeplitz difference uniformity",d=d,n=n,matrices=len(all_values),vectors=u-1)
    for images in [(0,)*(1<<n),tuple(i^(i<<2) for i in range(1<<n))]:
        pairs = tuple(product(range(u),range(1<<n)))
        bad = errors = yes = label = total = 0
        for row in all_values:
            # Tiny tape output Y and fair sign B use distinct functions.
            public = defaultdict(list)
            for x,i in pairs:
                public[row[x]^images[i]].append((x,i))
            conflict = any(len({x for x,i in values})>1 for values in public.values())
            bad += int(conflict)
            for x,i in pairs:
                y = x.bit_count()%2
                openings = [(v,j) for v,j in public[row[x]^images[i]] if v.bit_count()%2==y]
                planted = x&1
                sat = [(v,j) for v,j in openings if v&1]
                assert not planted or sat
                if not conflict:
                    assert bool(sat)==planted
                    if len(set(images))==len(images):
                        assert len(openings)==1
                errors += int(bool(sat)!=planted)
                total += 1
                yes += bool(sat)
                label += planted
            # A uniform additive mask is uniform for each fixed input.
            assert all(len({r^c for c in range(m)})==m for r in row)
        assert Q(bad,len(all_values)) <= Q(1,1<<n)
        assert 2*label==total and Q(1,2)<=Q(yes,total)<=Q(1,2)+Q(1,1<<n)
        assert Q(errors,total)<=Q(1,1<<n)
        emit("existential labels",d=d,n=n,injective=len(set(images))==len(images),
             inputs=total,binding_error=str(Q(bad,len(all_values))),
             yes=str(Q(yes,total)),label_error=str(Q(errors,total)))


def gate_clauses():
    checks = 0
    for table in range(16):
        excluded = [(a,b,1-((table>>(2*a+b))&1)) for a,b in product(range(2),repeat=2)]
        for a,b in product(range(2),repeat=2):
            valid = [c for c in (0,1)
                     if all(any(v^w for v,w in zip((a,b,c),z)) for z in excluded)]
            assert valid == [table>>(2*a+b)&1]
            checks += 1
    emit("gate extensions",checks=checks)


def stream():
    for rounds in (1,2,3,4):
        for r in range(rounds+1):
            # One-bit state, two-bit output. The first r rounds are uniform.
            law = Counter()
            for coins in product(range(2),repeat=1+2*r):
                x = coins[0]
                out = 0
                for j in range(rounds):
                    x,z = coins[1+2*j:3+2*j] if j<r else (x,1-x)
                    out = 2*out+z
                law[out,x] += 1
            if r==rounds:
                assert len(law)==2**(rounds+1) and len(set(law.values()))==1
            # At the boundary the prefix and next state are independent.
            boundary = Counter()
            for coins in product(range(2),repeat=1+2*r):
                prefix = coins[2::2]
                last = coins[2*r-1] if r else coins[0]
                boundary[prefix,last]+=1
            assert len(boundary)==2**(r+1) and len(set(boundary.values()))==1
        emit("stream replacement stages",rounds=rounds,stages=rounds+1)
    for d in (1,2,3,4):
        for n in range(1,2001):
            a = isqrt(n)
            t = int(a**(1/d))
            while (t+1)**d<=a:
                t+=1
            assert t**d<=a<(t+1)**d
            assert t**(2*d)<=n<(t+1)**(2*d)
        emit("rescaled runtime",d=d,widths=2000)


def native():
    # One physical update on all 3^4 roots, selector s=0 for a single mark.
    c = clockproof.Chain(4)
    h = max(len(row) for row in c.R[0])
    count = same = 0
    for x,row in enumerate(c.R[0]):
        for head,i,unused in product((0,1),range(2*h),range(2)):
            y = x if not head else row[i%len(row)]
            assert clockproof.signature(c.words[x]) == clockproof.signature(c.words[y])
            same += int(x==y and head==1)
            count += 1
    assert same>0
    emit("legal trajectory including self and unused bit",roots=c.n,cases=count,self_redraws=same)


if __name__=="__main__":
    for d,n in ((2,1),(3,1),(2,2)):
        maps(d,n)
    gate_clauses()
    stream()
    native()
