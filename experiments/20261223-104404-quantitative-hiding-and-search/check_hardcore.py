"""Exact finite Fourier and candidate-selection checks."""
from check_prefix import emit
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb


def char(x):
    return (-1)**x.bit_count()


def mul(A, s):
    return sum((1-char(row & s))//2 << i for i,row in enumerate(A))


def tmul(A, h):
    y = 0
    for i, row in enumerate(A):
        if h >> i & 1:
            y ^= row
    return y


def fourier():
    # A joint probability law with low-weight and high-weight terms.
    n, k = 3, 2
    matrices = list(product(range(1 << k),repeat=n))
    uvals = range(1 << n)
    checks = singles = collisions = 0
    for h in uvals:
        for l in uvals:
            if l != h:
                assert sum(tmul(A,h) == tmul(A,l) for A in matrices) == len(matrices) >> k
                collisions += 1
        for v in range(2):
            weights = [(3+char(z & 2)+char(z & 5)*char(v))*int((z&1) == v)
                       for z in uvals]
            co = [sum(w*char(z & l) for z,w in enumerate(weights)) for l in uvals]
            for s in range(1 << k):
                for A in matrices:
                    mask = mul(A,s)
                    sign = lambda u: char(((u+3)*11 ^ A[0]+A[2]+s+v) & 7)
                    actual = sum(weights[z]*sign(z^mask)*char(tmul(A,h)&s) for z in uvals)
                    regular = 0
                    for l in uvals:
                        if h != l:
                            regular += co[l]*sum(sign(u)*char(l&u)*char(tmul(A,h^l)&s)
                                                 for u in uvals)
                    special = co[h]*sum(sign(u)*char(h&u) for u in uvals)
                    assert actual*len(uvals) == regular+special
                    checks += 1
    for l in range(1,1<<n):
        for r in range(1<<k):
            assert sum(tmul(A,l)==r for A in matrices)==len(matrices)//(1<<k)
            singles += 1
    emit("matrix characters", cases=checks, uniform=singles, collisions=collisions)


def selection():
    tests = changes = 0
    for m in range(1,11):
        for active in range(1,m+1):
            for selected in range(1,active+1):
                for i in range(active):
                    a = sum(i in x for x in combinations(range(active),selected))
                    assert Q(a,comb(active,selected))*Q(active,m) == Q(selected,m)
                    tests += 1
    # Conditional on data, a function of one quartet uses two bits at most.
    for i in range(3):
        for values in product((-1,0,1), repeat=4):
            for h in range(64):
                total = sum(values[z>>(2*i)&3]*char(h&z) for z in range(64))
                assert not total or (h & ~(3 << (2*i))) == 0
                changes += 1
    emit("selection weights and paired degree", selections=tests, characters=changes)


def coset():
    matrices = list(product(range(4),repeat=3))
    checks = ranks = 0
    for A in matrices:
        image = {mul(A,s) for s in range(4)}
        for l in range(8):
            assert sum(char(l & mul(A,s)) for s in range(4)) == 4*(tmul(A,l)==0)
            checks += 1
        if len(image) == 4:
            assert sum(tmul(A,l)==0 for l in range(8)) == 2
            ranks += 1
    emit("coset", character_means=checks, full_rank=ranks)


def positive():
    cases = 0
    # Compare the first two projected moments on an asymmetric true law.
    for n in (2,3):
        q = 1<<n
        x = range(q)
        for t in range(1,n+1):
            sub = [l for l in x if l.bit_count()<=t]
            for f in range(1<<q):
                fn = [(f>>z)&1 for z in x]
                co = [sum(fn[z]*char(z&l) for z in x) for l in x]
                assert sum(co[l]**2 for l in sub)<=q*q
                h = [sum(co[l]*char(z&l) for l in sub) for z in x]
                weights = [3+(z%3)+2*(z==q-1) for z in x]
                freq = [sum(weights[z]*char(z&l) for z in x) for l in x]
                assert sum(weights[z]*h[z] for z in x)==sum(co[l]*freq[l] for l in sub)
                assert sum(weights[z]*h[z]**2 for z in x)==sum(
                    co[l]*co[j]*freq[l^j] for l in sub for j in sub)
                for l in sub:
                    assert sum((h[z]-q*fn[z])*char(z&l) for z in x)==0
                cases+=1
    emit("projected means and squares", cases=cases)


def ties():
    cases = 0
    # Any word and any conditional terminal probability. Ties are imposed
    # off the mark. On acceptance replace their partners and ordering.
    for d in (2,3,4):
        for r in range(1,4):
            for true in product(range(d),repeat=r):
                for i in range(r):
                    rest=[j for j in range(r) if j!=i]
                    # Counts of fresh partner choices for each possible outcome.
                    new = {}
                    for a in product(range(d),repeat=r):
                        if any(a[j]!=true[j] for j in rest):
                            continue
                        for b in product(range(d),repeat=r-1):
                            v = list(a)
                            for j,u in zip(rest,b):
                                v[j] = u
                            new[tuple(v)] = new.get(tuple(v),0)+1
                    assert len(new)==d**r and set(new.values())=={1}
                    for bits in range(1<<r):
                        assert char(bits)*char(bits & ~(1<<i)) == char(bits & (1<<i))
                        cases += 1
    emit("ties and resampled partner names", cases=cases)


if __name__ == "__main__":
    fourier()
    selection()
    coset()
    positive()
    ties()
