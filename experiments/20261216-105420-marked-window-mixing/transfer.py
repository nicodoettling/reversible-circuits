"""Count the transfer, mask bound, and perturbation directly on small fibers."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial
import json
import check as c


def transfer(n, t):
    c.group(n)
    tapes = Counter()
    physical = Counter()
    split = Counter()
    for tape in product(list(product(c.E, repeat=2)), repeat=t):
        entry = c.record(tape)
        if entry:
            r, p, a = entry
            tapes[r, p] += 1
            physical[tuple(c.physical(a))] += 1
    records = {r for r,p in tapes}
    assert tapes and set(tapes.values()) == {1}
    d = len(c.T)
    for r in records:
        for i in range(t):
            possible = set()
            for p in c.D:
                a = c.decode(r, p)[1]
                for q in c.D:
                    b = c.decode(r, q)[1]
                    possible.add((tuple(c.physical(a[:i])),tuple(c.physical(b[i+1:]))))
            for u, v in possible:
                split[i, u, v] += 1
    # Distinct full records, not number of endpoint pairs that realize them.
    ratio = max(F(a*d**(len(u)+len(v)),n**(2*t)) for (i,u,v),a in split.items())
    assert ratio <= 1
    for u,a in physical.items():
        assert a*d**len(u) <= n**(2*t)
    # Condition on one fixed second record. Releasing its uniform endpoint
    # must restore the physical tape sublaw for every filler product.
    for g, w in product(c.D, repeat=2):
        law = Counter()
        for r in records:
            for z in c.D:
                target = c.mul(c.mul(g,c.inv(w)),c.inv(z))
                law[tuple(c.physical(c.decode(r,target)[1]))] += 1
        assert law == physical
    return dict(n=n, t=t, records=len(records), tests=len(c.D)**2,
                completion=str(F(sum(tapes.values()),n**(2*t))),
                max_split_ratio=str(ratio), split_tests=len(split))


def perturb():
    c.group(3)
    words = [w for w in product(c.T, repeat=4) if c.val(w) == c.E]
    n = len(words)
    def prob(a,b):
        x = F(int(a==b),2)
        for k in range(3):
            block = [w for w in words if w[:k]+w[k+2:] == a[:k]+a[k+2:]]
            x += F(int(b in block),6*len(block))
        return x
    p = [[prob(a,b) for b in words] for a in words]
    tests = 0
    for size in (1,2,7,18,26):
        j = [[F(int(min(a,b)<size),n) for b in range(n)] for a in range(n)]
        for a,row in enumerate(j):
            row[a] += 1-sum(row)
        q = [[p[a][b]+(j[a][b]-int(a==b))/4 for b in range(n)] for a in range(n)]
        assert all(min(row)>=0 and sum(row)==1 and row[a]>=F(1,4)
                   for a,row in enumerate(q))
        assert list(zip(*q)) == list(map(tuple,q))
        tv = sum(abs(x-y) for ra,rb in zip(p,q) for x,y in zip(ra,rb))/(2*n)
        assert tv <= F(size,2*n)
        f = [sum(w[0][i]*i for i in c.E)+a%7 for a,w in enumerate(words)]
        var = F(sum((x-y)**2 for x in f for y in f), 2*n*n)
        good = F(sum((x-y)**2 for x in f[size:] for y in f[size:]),2*n*n)
        assert var-good == sum(j[a][b]*(x-y)**2 for a,x in enumerate(f)
                               for b,y in enumerate(f))/(2*n)
        tests += 1
    return tests


if __name__ == '__main__':
    print(json.dumps(dict(transfer=[transfer(n,4) for n in (2,3,4)], perturb=perturb()), indent=2))
