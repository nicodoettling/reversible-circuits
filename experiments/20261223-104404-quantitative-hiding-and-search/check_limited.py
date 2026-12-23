"""Exact low-order marginals and dual weights for the limited-independence lemma."""
from check_prefix import emit
from itertools import product, combinations
from collections import Counter

def mul(a,b,h,poly):
    x = 0
    while b:
        if b&1:
            x ^= a
        b >>= 1
        a <<= 1
        if a >> h:
            a ^= poly
    return x

def code(h,poly,m,t):
    def entry(a,i):
        acc = 0
        for coef in reversed(a):
            acc = mul(i,acc,h,poly)^coef
        return acc & 1
    d = 2**h
    assert all(len({mul(a,b,h,poly) for b in range(d)})==d for a in range(1,d))
    vectors = [tuple(entry(a,i) for i in range(m)) for a in product(range(d),repeat=t)]
    sets = rows = 0
    for r in range(t+1):
        for selected in combinations(range(m),r):
            c = Counter(tuple(v[i] for i in selected) for v in vectors)
            assert len(c)==2**r and max(c.values())==min(c.values())
            # At any fixed observed pair values, an arbitrary signed function
            # of the t true representatives can be evaluated on the indices.
            f = lambda b: sum((2*j+1)*v for j,v in enumerate(b))**2-5
            assert sum(k*f(b) for b,k in c.items())*2**r == len(vectors)*sum(
                f(b) for b in product((0,1), repeat=r))
            zero = sum(all(v[i]==0 for i in selected) for v in vectors)
            assert zero*2**r == len(vectors)
            sets += 1
    for weight in range(1,m+1):
        for sup in combinations(range(m),weight):
            if all(sum(b[i] for i in sup)%2==0 for b in vectors):
                assert weight>t
                rows += 1
    emit("Binary projection of field polynomial and hidden high parities",
         h=h, primitive_polynomial=poly, m=m, t=t, seeds=len(vectors),
         distinct_patterns=len(set(vectors)), restricted_sets=sets, nonzero_dual_words=rows)

if __name__ == "__main__":
    for deg in (1,2,3):
        code(2,7,4,deg)
        code(3,11,8,deg)
