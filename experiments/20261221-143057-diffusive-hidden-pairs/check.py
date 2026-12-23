"""Exhaustive controls for the algebra and reversible two-hole comparison."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '20261221-141808-unmarked-clock'))
from check import signature


def report(**data):
    print(json.dumps(data, sort_keys=True, default=str), flush=True)


def anf(gates):
    # A polynomial is a set of monomials, each a bit mask.
    out = [{1 << i} for i in range(12)]
    for x, y, z in reversed(gates):
        for a in out[x]:
            for b in out[y]:
                out[z].symmetric_difference_update({a | b})
    return tuple(frozenset(v ^ {1 << i}) for i, v in enumerate(out))


def algebra(q):
    pairs = [(i, j) for i, j in combinations(range(3*q), 2) if i//3 != j//3]
    words = groups = inserted = 0
    for p in [None] + pairs:
        wires = list(range(3*q))
        if p:
            wires[p[1]] = p[0]
        gates = tuple(tuple(wires[i:i+3]) for i in range(0, 3*q, 3))
        fibers = defaultdict(list)
        for word in permutations(gates):
            value = anf(word)
            fibers[value].append(word)
            recovered = {(m, i) for i, v in enumerate(value) for m in v if m.bit_count()==2}
            assert recovered == {(1<<x | 1<<y, z) for x, y, z in gates}
            used = set()
            for i, v in enumerate(value):
                if v:
                    used.add(i)
                for m in v:
                    used.update(k for k in range(12) if m >> k & 1)
            assert used == set(wires)
            words += 1
        groups += len(fibers)
        if q != 4:
            continue
        for g in gates:
            if any(set(g)&set(y) for y in gates if y!=g):
                continue
            for block in fibers.values():
                reduced = {tuple(x for x in row if x!=g) for row in block}
                assert len(set(map(anf, reduced))) == 1
                assert len(block) == 4*len(reduced)
                assert {r[:k]+(g,)+r[k:] for k in range(4) for r in reduced} == set(block)
                inserted += 1
    report(test='algebra', q=q, patterns=len(pairs)+1, words=words,
           classes=groups, insertion_fibers=inserted)


def hole_chain(b, h):
    # Middle h slots constitute the admissible band.
    start = (b-h)//2
    band = tuple(range(start, start+h))
    ids = list(range(b))
    fibers = defaultdict(list)
    for k in (3, 4):
        for x in product(range(3), repeat=k):
            fibers[k, signature(x)].append(x)
    states = []
    for holes in combinations(band, 2):
        for word in product(range(3), repeat=b-2):
            it = iter(word)
            states.append(tuple(-1 if i in holes else next(it) for i in ids))
    rows = {}
    counts = Counter()
    for x in states:
        row = Counter()
        for i in range(b-3):
            block = x[i:i+4]
            r = block.count(-1)
            step = Q(1, b-3)
            if r==2:
                counts['double'] += 1
                row[x] += step
                continue
            plain = tuple(z for z in block if z!=-1)
            options = fibers[len(plain), signature(plain)]
            for k in (range(4) if r else (None,)):
                if k is not None and i+k not in band:
                    counts['rejection'] += 1
                    row[x] += step/4
                    continue
                counts['single' if r else 'ordinary'] += 1
                for new in options:
                    part = new if k is None else new[:k]+(-1,)+new[k:]
                    row[x[:i]+part+x[i+4:]] += step/len(options)/(4 if r else 1)
        assert sum(row.values()) == 1
        rows[x] = row
    assert all(rows[y][x] == p for x in states for y, p in rows[x].items())

    # Compute E max F^2 by exact recursion on the running maximum.
    score = {x:sum((i+1)*(v==1) for i,v in enumerate(x)) for x in states}
    init = Q(sum(a*a for a in score.values()),len(states))
    energy = sum(p*(score[y]-score[x])**2 for x in states
                 for y, p in rows[x].items())/len(states)
    dist = {(x,score[x]):Q(1,len(states)) for x in states}
    for t in range(4):
        moment = sum(a*a*p for (_,a),p in dist.items())
        assert moment <= 60*(init+t*energy)
        if t==3:
            break
        nxt = Counter()
        for (x,a), mass in dist.items():
            for y, p in rows[x].items():
                nxt[y,max(a,score[y])] += mass*p
        dist = nxt
    report(test='reversibility', length=b, band=h, states=len(states),
           entries=sum(map(len,rows.values())), types=dict(counts), lag=t,
           initial_second=init, energy=energy, maximal_second=moment)


def contacts(b, h, m):
    band = range((b-h)//2,(b+h)//2)
    pairs = list(combinations(band, 2))
    live = {x:Q(1,len(pairs)) for x in pairs if x[1]-x[0]>1}
    initial = sum(live.values())
    hit = reject = Q(0)
    for _ in range(m):
        nxt = Counter()
        for (a,c), p in live.items():
            for i in range(b-3):
                window = range(i,i+4)
                mass = p/(b-3)
                if a in window and c in window:
                    hit += mass
                elif a in window or c in window:
                    other = a if c in window else c
                    for y in window:
                        if y in band:
                            nxt[tuple(sorted((y,other)))] += mass/4
                        else:
                            reject += mass/4
                else:
                    nxt[a,c] += mass
        live = nxt
    assert hit+reject+sum(live.values()) == initial and hit>0 and reject>0
    report(test='first_contact', length=b, band=h, steps=m, nonadjacent=initial,
           hit=hit, exit=reject, still_live=sum(live.values()))


def increments():
    b=20
    a,c=5,12
    jumps=Counter()
    for i in range(b-3):
        for j in range(i,i+4):
            x = j if i<=a<i+4 else a
            y = j if i<=c<i+4 else c
            jumps[y-x-c+a] += Q(1, 4*(b-3))
    assert sum(jumps.values())==1
    assert all(jumps[k]==jumps[-k] for k in jumps)
    assert sum(p*k*k for k,p in jumps.items())==Q(20,b-3)
    report(test='gap', length=b, positions=[a,c], increments=dict(jumps))


if __name__ == '__main__':
    for q in range(1,5):
        algebra(q)
    for b,h in ((5,3),(6,4),(7,3),(7,5)):
        hole_chain(b,h)
    for b,h,m in ((10,4,4),(16,8,7),(23,11,12)):
        contacts(b,h,m)
    increments()
