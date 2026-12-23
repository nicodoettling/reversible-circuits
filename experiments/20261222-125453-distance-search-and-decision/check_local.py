"""Exact schedule factorization and rearrangement tests for local.tex."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from itertools import product
from check import emit, gate, apply


def prepare():
    letters = [gate(a, b, j) for j in range(3)
               for a, b in [tuple(k for k in range(3) if k != j)]]
    classes = defaultdict(list)
    for u in product(letters, repeat=4):
        classes[tuple(apply(u,z) for z in range(8))].append(u)
    lookup = {u: group for group in classes.values() for u in group}
    for u, candidates in lookup.items():
        assert all(lookup[v] == candidates for v in candidates)
        assert set(lookup[u[::-1]]) == {v[::-1] for v in candidates}
    return letters, lookup


LETTERS, LOOKUP = prepare()


def update(word, ix, coin):
    if ix == -1:
        return word
    group = LOOKUP[word[ix:ix+4]]
    return word[:ix]+group[coin % len(group)]+word[ix+4:]


def execute(word, shots):
    for (ix,coin) in shots:
        word = update(word,ix,coin)
    return word


def law(length, lo, hi, sides, h, t):
    w = length-3
    v = 3*len(sides)
    assert h>0 and hi-lo>=4
    cases = Counter()
    types = []
    left, right = lo, hi
    for _ in range(h):
        inside = set(range(left,right-3))
        crossing = {i for i in range(w) if i+4>left and i<right} - inside
        assert len(crossing)==v
        types.append((inside,crossing))
        if "l" in sides:
            left-=3
        if "r" in sides:
            right+=3
        assert 0<=left and right<=length
    assert (len(types)==h)
    # A hold has weight w, all other symbols have unit weight.
    total = 0
    overflow = 0
    for sched in product(range(-1,w),repeat=t):
        m0 = w**sched.count(-1)
        total += m0
        kept, skipped, step = [], [], 0
        count = [0]*h
        for j in reversed(range(t)):
            pos = sched[j]
            a,b = types[step]
            if pos not in a|b:
                skipped.append(j)
                continue
            kept.append(j)
            if pos in b:
                step+=1
                if step==h:
                    break
            else:
                count[step]+=1
        if step!=h:
            overflow+=m0
            continue
        cases["completed"]+=1
        # Compare probability of this entire ordered schedule with the
        # independent geometric counts, types, gaps and earlier iid prefix.
        lprob = Q(1)
        outside = Q(1)
        j = t
        for (u,c),g in zip(types,count):
            a = len(u)
            lprob *= Q(a,a+v)**g * Q(v,a+v) * Q(1,a)**g * Q(1,v)
            for _ in range(g+1):
                j-=1
                while j in skipped:
                    outside *= Q(2*w-a-v,2*w)
                    outside *= Q(w if sched[j]==-1 else 1,2*w-a-v)
                    j-=1
                assert j in kept
                outside *= Q(a+v,2*w)
        assert j==min(kept)
        outside *= Q(w**sched[:j].count(-1),(2*w)**j)
        assert outside*lprob==Q(m0,(2*w)**t)
        # Reordering uses only disjoint swaps and no independence of
        # successive product classes.
        for x in skipped:
            for y in kept:
                if x<y and sched[x]!=-1:
                    assert abs(sched[x]-sched[y])>=4
                    cases["commutations"]+=1
            if sched[x]!=-1:
                assert all(abs(sched[x]-mark)>=4 for mark in range(lo,hi-3))
        first = list(range(j))+kept[::-1]
        assert sorted(first+skipped)==list(range(t))
        shots = [(s,i*i+3*s+1) for i,s in enumerate(sched)]
        # Vary the initial word with the schedule as an additional
        # deterministic control on the word identities.
        word = tuple(LETTERS[(i*i+2*i+sum(sched[:i]))%3] for i in range(length))
        end = execute(word,shots)
        local = execute(word,[shots[i] for i in first])
        remainder = [shots[i] for i in reversed(skipped)]
        assert execute(local,remainder)==end
        for mark in range(lo,hi-3):
            assert execute(update(local,mark,29),remainder)==update(end,mark,29)
            cases["marked"]+=1
        assert all(apply(word,x)==apply(end,x) for x in range(8))
    assert total==(2*w)**t
    p=Q(v,2*w)
    from math import comb
    assert Q(overflow,total)==sum(comb(t,i)*p**i*(1-p)**(t-i) for i in range(h))
    emit("local embedding", slots=length, start=lo, stop=hi, sides=sides, h=h,
         time=t, schedules=(w+1)**t, overflow=str(Q(overflow,total)), **cases)


if __name__=="__main__":
    for arg in ((10,0,4,"r",1,4),(10,6,10,"l",1,4),
                (11,0,5,"r",2,4),(12,4,8,"lr",1,4),
                (17,6,11,"lr",2,3),(18,0,9,"r",3,3)):
        law(*arg)
