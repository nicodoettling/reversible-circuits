"""Exact checks for the query version and proof-scale inequalities."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import comb

from check_endpoint import report


def moments():
    for k in (32,64,128,256,512):
        L = 1 << k
        delta = Q(1,1 << (k//8))
        balance = 1/(4*L*delta*delta)
        assert L*delta*delta >= (1 << (3*k//4))
        assert balance*8 <= delta
        report("balance loss", k=k, tolerance=str(delta), bound=str(balance))


def transcripts():
    # A balanced coloring defined by hidden translation on the address set.
    # Label the 4 pairs independently. The third distinct query depends
    # on answers to the first two. Count all transcript frequencies.
    m = 8
    for policy in range(8):
        trace = Counter()
        for delta in range(1,m):
            representatives = sorted(i for i in range(m) if i < (i ^ delta))
            for vals in product((0,1), repeat=m//2):
                answers = dict(zip(representatives, vals))
                answers.update({i^delta:1-answers[i] for i in representatives})
                assert sum(answers.values()) == m//2
                seen = []
                indices = []
                for j in range(3):
                    r = (policy+sum((i+2)*(b+1) for i,b in enumerate(seen))) % m
                    while r in indices:
                        r = (r+1) % m
                    seen.append(answers[r])
                    indices.append(r)
                trace[tuple(seen)] += 1
        tv = sum(abs(Q(trace[t],trace.total())-Q(1,8))
                 for t in product((0,1), repeat=3))/2
        assert tv <= Q(comb(3,2),m-1)
        report("adaptive balanced coloring", policy=policy,
               tables=trace.total(), distance=str(tv),
               collision_bound=str(Q(comb(3,2),m-1)))


def without_replacement():
    for a in range(1,7):
        size = 1 << a
        for q in range(1, min(size,6)+1):
            noncollision = Q(1)
            for i in range(q):
                noncollision *= Q(size-i, size)
            assert 1-noncollision <= Q(comb(q,2),size)
        report("one color class", size=size,
               q=min(size,6), bound=str(Q(comb(min(size,6),2),size)))


def intervals():
    tested = 0
    for j,d,r,k in product(range(1,9), range(1,7), range(1,7), range(16,25)):
        theta = Q(1,r)
        kap = min(theta,Q(1,j))/(8*j*d)
        assert 2*j*d*kap < min(theta,Q(1,j))/2
        m = 1 << k
        S = (m+1)**(2*j*d)-1
        for t in (m,m**j):
            assert t**d <= S <= (2*t)**(2*j*d)
            tested += 1
    report("robust interval endpoints", inequalities=tested,
           j_max=8, degree_max=6)


if __name__ == "__main__":
    moments()
    transcripts()
    without_replacement()
    intervals()
