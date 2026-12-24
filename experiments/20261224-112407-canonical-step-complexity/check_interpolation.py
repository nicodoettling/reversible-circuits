"""Exact finite checks for the two local proof verifiers and the pilot rule."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
import itertools as it
import json


def log(**fields):
    print(json.dumps(fields, sort_keys=True))


def act(word, z):
    for i, j, k in reversed(word):
        z ^= ((z >> i) & (z >> j) & 1) << k
    return z


def local_proof():
    gates = [(i, j, k) for i, j, k in it.permutations(range(3)) if i < j]
    names = defaultdict(list)
    for word in it.product(gates, repeat=4):
        names[tuple(act(word, z) for z in range(8))].append(word)
    paths = illegal = holds = 0
    for p, q in it.product(names, repeat=2):
        pairs = len(names[p])*len(names[q])
        if p == q:
            for a, b in it.product(names[p], repeat=2):
                paths += 1
                holds += int(a == b)
                for z in range(8):
                    assert act(a, z) == act(b, z)
                    assert act(b[::-1]+a, z) == z
        else:
            assert any(i != j for i, j in zip(p, q))
            illegal += pairs
    assert paths+illegal == 3**8
    assert holds == 3**4
    log(case="complete-one-step", wires=3, products=len(names),
        proof_step_selectors=paths, holds=holds, different=illegal)


def inference():
    """Check guarded gate, guard removal, guarded OR, and clause pairs."""
    count = 0
    for table in it.product(range(2), repeat=4):
        for c, a, b, x, y in it.product(range(2), repeat=5):
            if (not c or a == x) and (not c or b == y):
                assert not c or table[2*a+b] == table[2*x+y]
            if (not a or x == y) and (not b or x == y):
                assert not (a or b) or x == y
            if (not (c and a) or x == y) and (not (c and not a) or x == y):
                assert not c or x == y
            count += 1
    log(case="truth-table-rules", tests=count)


def color(t, n):
    return t % 4


def pick(x, n):
    c = Counter(color(x[i], n) for i in [0, 4, 8])
    return next((a for a in range(4) if c[a] >= 2), 0)


def pilots():
    seen = 0
    rates = []
    for n in list(range(26, 132, 2)) + [200, 202, 1000]:
        bins = Counter(color(x, n) for x in range(n))
        for a in range(4):
            r = bins[a]
            rates.extend([Q(r,n), Q(r*(r-1), n*(n-1))])
    assert min(rates) >= Q(1,64)
    log(case="two-outside", min_q=str(min(rates)), rates=len(rates))
    n = 8
    m = 17
    for i in range(m-3):
        outside = [j for j in (0, 4, 8) if not i <= j < i+4][:2]
        assert len(outside) == 2
        a = i % 4
        for y, z in it.product(range(n), repeat=2):
            x = [0]*m
            x[outside[0]], x[outside[1]] = y, z
            if not (color(y, n) == color(z, n) == a):
                continue
            for other in range(n):
                slot, = [j for j in (0, 4, 8) if j not in outside]
                x[slot] = other
                assert pick(x, n) == a
                seen += 1
        for u, v in ((0, 0), (0, 1)):
            hits = sum(int(color(p[u], n) == color(p[v], n) == a)
                       for p in it.permutations(range(n)))
            assert Q(hits,40320) == (Q(1,4) if u == v else Q(1,28))
    log(case="positions", n=n, m=m, marks=m-3, checks=seen)


def redraw():
    """Stationary toy on pilot colors, masks redraw only pilots hit.
    Directly compare forward and reversed unnormalized expectations
    for all ordered pairs, allowing the selected color to change.
    """
    for m in (9,10,12,17):
        pilots = [0,4,8]
        states = list(it.product(range(4), repeat=3))
        def choice(x):
            z = [0]*m
            z[0],z[4],z[8] = x
            return pick(z,4)
        def row(x, a):
            slots = [j for j,t in enumerate(pilots)
                     if any(i<=t<i+4 for i in range(a,m-3,4))]
            for p in it.product(range(4), repeat=len(slots)):
                y = list(x)
                for j,u in zip(slots,p):
                    y[j] = u
                yield tuple(y), Q(1,4**len(slots))
        fwd = {(x,y):p for x in states for y,p in row(x,choice(x))}
        rev = {(x,y):p for a in range(4) for y in states
               for x,p in row(y,a) if choice(x) == a}
        assert fwd == rev
        changed = sum((p for (x,y),p in fwd.items() if choice(x) != choice(y)),Q())/64
        assert changed > 0
        log(case="state-dependent-schedule", slots=m, pairs=len(fwd),
            changed=str(changed))


if __name__ == "__main__":
    local_proof()
    inference()
    pilots()
    redraw()
