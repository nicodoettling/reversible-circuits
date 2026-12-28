"""Exact finite checks of the reductions in range.tex. No hardness experiment."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product, permutations
import json


def row(test, **fields):
    print(json.dumps(dict(test=test, **fields), sort_keys=True))


def check_prediction():
    domain = range(4)
    doubles = 0
    perms = 0
    for H in product(domain, repeat=4):
        S = set(H)
        if len(S) != 4 and sorted(Counter(H).values()) != [2, 2]:
            continue
        for word in range(16):
            # For each possible H, use every possible dependence on y.
            f = lambda y: (word >> y) & 1
            g = F(sum(f(y)-f(H[y]) for y in domain), 4)
            for tau in (F(1, 4), F(1, 2)):
                yes = (1-tau/2)*(F(1, 2)-g/2)+tau/2
                if len(S) == 4:
                    assert g == 0 and yes >= F(1, 2)+tau/8
                    perms += 1
                else:
                    success = F(sum((1-f(y)) == int(y in S) for y in domain), 4)
                    assert g == success-F(1, 2)
                    if g >= tau:
                        assert 1-yes >= F(1, 2)+tau/8
                    doubles += 1
    row("image_bit", permutations=perms, doubles=doubles)


def check_telescoping():
    # A fully arbitrary predicate can test any subset of the 16 raw value pairs.
    # Test all 16 delta predicates, a basis for these tests by linearity.
    # A fixed A and H may be part of the predicate's auxiliary data.
    domain = range(4)
    seen = 0
    irregular = None
    for A in product(domain, repeat=4):
        if len(set(A)) != 2:
            continue
        left,right = sorted(set(A))
        m = Counter(A)
        for H in product(domain, repeat=4):
            if sorted(Counter(H).values()) != [2, 2]:
                continue
            def table(flags):
                return Counter(tuple(H[a] if flag else a for a,flag in zip(y,flags))
                               for y in product(domain, repeat=2))
            v0, v1, v2 = [table(bits) for bits in [(0,0), (1,0), (1,1)]]
            for arg in product(domain, repeat=2):
                direct = F(v0[arg]-v2[arg], 2*16)
                sampled = F(m[left]*(v0[arg]-v1[arg])+m[right]*(v1[arg]-v2[arg]), 4*16)
                if m[left] == m[right]:
                    assert direct == sampled
                    seen += 1
                elif sampled != direct and irregular is None:
                    irregular = dict(A=A,H=H,predicate=arg,uniform=str(direct),input_weighted=str(sampled))
    assert irregular
    row("one_boundary", cases=seen, unequal_fibers=irregular)


def check_headers():
    for s in (1,2,3,4):
        n = 1 << s
        count = 0
        for k in range(s+1):
            size = 1 << k
            for S in combinations(range(n), size):
                sums = [sum((-1)**((u&p).bit_count()%2) for u in S) for p in range(n)]
                assert sum(x*x for x in sums) == n*size
                assert sum(abs(x) for x in sums)**2 <= n*n*size
                count += 1
        row("masked_bit", width=s, sets=count)


if __name__ == "__main__":
    check_prediction()
    check_telescoping()
    check_headers()
