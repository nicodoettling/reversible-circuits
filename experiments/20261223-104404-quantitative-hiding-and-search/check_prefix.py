"""Exact rational checks for the positive part of the fixed-horizon kernel."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product, combinations
import json
from math import comb, factorial

def emit(name, **args):
    print(json.dumps(dict(check=name, **args), sort_keys=True))

def counts():
    tests = 0
    for M in (4, 5, 6, 8):
        T, u = M**3, Q(M-3, 16)
        # a_j = q_j * 2^T * e^(-u), so the exponential factors cancel.
        a = [Q(1)]
        for j in range(3*T//4):
            a.append(((T-u-j)*a[j]-u*(a[j-1] if j else 0))/(j+1))
            assert 5*a[-1] >= a[-2] > 0
        b = [u**j/factorial(j) for j in range(len(a))]
        for k in range(len(a)):
            full = sum(a[j]*b[k-j] for j in range(k+1))
            part = sum(a[j]*b[k-j] for j in range(k+1)
                       if T <= 3*j <= 2*T and k-j <= M)
            assert full == comb(T, k) and 0 <= part <= full
            tests += 1
    emit("Exact binomial convolution, central subprobability", cases=tests, M=[4,5,6,8])

def subsets(items):
    for k in range(len(items)+1):
        for s in combinations(items, k):
            yield frozenset(s)

def components():
    # r is the number of proposals starting at the first crossing.
    # Formula factors common to the specified remaining proposals cancel.
    t = Q(1,16)
    checks = insertions = fronts = 0
    for m in range(5):
        sets = list(subsets(range(m)))
        for cap in range(4):
            for r in range(cap+1):
                # use small caps at every admissible remainder and H=64
                H = 64
                a = t/(4*H)
                rho = 1/(1+a)
                b = defaultdict(Q)
                for k in range(m+cap-r+1):
                    for word in product(range(m), repeat=k):
                        A = frozenset(word)
                        if k+r-len(A) <= cap:
                            b[A] += t**(k+r)/factorial(k+r)
                            fronts += 1
                c = {}
                for A in sets:
                    for i in A:
                        assert b[A] >= len(A)*t/H*b[A-{i}]
                        insertions += 1
                    c[A] = (1+a)**(m-len(A))*sum(
                        (-a)**len(J)*b[A-J] for J in subsets(A))
                    assert c[A] >= 0
                assert sum(c.values()) == sum(b.values())
                out = defaultdict(Q)
                for A, J in product(sets, repeat=2):
                    out[A|J] += c[A]*rho**(m-len(J))*(1-rho)**len(J)
                assert all(out[A] == b[A] for A in sets)
                checks += len(sets)
    emit("Front sets, positive coefficients and restoration by union",
         coefficients=checks, insertions=insertions, retained_fronts=fronts,
         maximum_cells=4, maximum_extra_proposals=3)

def cells():
    checked = 0
    for M in range(8, 201):
        for offset in range(4):
            starts = set(range(offset, M-3, 4))
            cuts = sorted({v for i in starts for v in (i,i+4)}-{0,M})
            for i in range(M-3):
                assert sum(i<t<i+4 for t in cuts) == (0 if i in starts else 1)
                checked += 1
    emit("Each proposal belongs to one cell or crosses one boundary",
         widths=[8,200], windows=checked)

if __name__ == "__main__":
    counts()
    components()
    cells()
