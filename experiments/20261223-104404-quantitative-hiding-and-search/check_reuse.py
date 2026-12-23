"""Exact second moments of the two kinds of shared randomness."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from check_prefix import emit, subsets
from check_sparse import mean

def check(dims):
    m = len(dims)
    xx = list(product(*(range(d) for d in dims)))
    sets = list(subsets(range(m)))
    def kernel(x,y,q):
        return prod((q*(a==b)+(1-q)/d) for a,b,d in zip(x,y,dims))

    configs = 0
    for z in range(10):
        g = {x: Q((j*j+z*(j+2)+1)%7,6) for j,x in enumerate(xx)}
        reg = {(x,s): mean(g[y] for y in xx if all(x[i]==y[i] for i in s))
               for x,s in product(xx,sets)}
        coeff = {(x,s):sum((-1)**len(s-t)*reg[x,t] for t in subsets(s))
                 for x,s in product(xx,sets)}
        for q in (Q(0), Q(1,m), Q(1,2), Q(1)):
            true = sum(g[x]*g[y]*kernel(x,y,q) for x,y in product(xx,repeat=2))/len(xx)
            prior = mean(g.values())**2
            val = sum(q**len(s)*mean(coeff[x,s]**2 for x in xx) for s in sets[1:])
            assert true-prior == val >= 0
            for x in xx:
                assert sum(kernel(x,y,q)*g[y] for y in xx) == sum(
                    q**len(s)*coeff[x,s] for s in sets)
            if set(dims)=={2} and q>0:
                assert abs(g[(1,)*m]-g[(0,)*m])**2 <= 2**(m+1)*val/q**m
            configs += 1
    emit("Product covariance and thinning", classes=dims, tests=configs)

def distinguish_counts():
    for m in range(2,7):
        # Condition on which bits were copied. The other bits are fresh.
        def signal(S):
            return int({0,1} <= S)
        p = Q(1,m)
        one = mean(signal({i}) for i in range(m))
        independent = sum(signal(s)*p**len(s)*(1-p)**(m-len(s)) for s in subsets(range(m)))
        assert one == 0 and independent == p*p
    emit("Two-bit parity at mean one versus exactly one retention", dimensions=[2,6])

if __name__ == "__main__":
    for d in ((2,), (2,2), (2,2,2,2), (1,2,3), (3,2,2)):
        check(d)
    distinguish_counts()
