"""Exact arithmetic checks for the panels reduction, without a B simulation."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb

from check_endpoint import report


def dot(x, y):
    return sum(a*b for a, b in zip(x,y))


def step(K, f):
    return tuple(dot(row,f) for row in K)


def mm(K, H):
    return tuple(tuple(dot(row,col) for col in zip(*H)) for row in K)


def power(K, t):
    V = tuple(tuple(Q(i==j) for j in range(len(K))) for i in range(len(K)))
    for _ in range(t):
        V = mm(V,K)
    return V


def var(v,f):
    return sum(p*x*x for p,x in zip(v,f)) - dot(v,f)**2


def check_chain():
    n = 4
    parts = [(0,0,1,1),(0,1,1,2),(0,1,2,2)]
    rings = [tuple(tuple(Q(int(c==d), part.count(c)) for d in part)
                   for c in part) for part in parts]
    w = len(parts)
    K = tuple(tuple(Q(i==j,2)+sum(R[i][j] for R in rings)/(2*w)
                    for j in range(n)) for i in range(n))
    k = 2
    b = 2
    r = 6
    P = power(K,b)
    Kt = [power(P,t) for t in range(r+1)]
    count = 0
    strict = 0
    for f in product((0,1), repeat=n):
        M = step(K,f)
        for x in range(n):
            conditional = [step(Kt[r-j],M) for j in range(r+1)]
            d = [Q(0)]
            for j in range(1,r+1):
                d.append(dot(Kt[j-1][x],tuple(var(row,conditional[j]) for row in P)))
            for R in rings:
                gap = conditional[0][x] - dot(R[x],conditional[0])
                assert 4*w*d[1] >= gap**2
                strict += gap != 0
            assert sum(d) == var(Kt[r][x],M)
            for j in range(k+1,r+1):
                score = conditional[j]
                means = step(P, score)
                variances = [var(row,score) for row in P]
                lhs = sum(h*pa*pb*((means[a]-means[c])**2 -
                                  Q(k,2)*(variances[a]+variances[c]))
                          for z,h in enumerate(Kt[j-k-1][x])
                          for a,pa in enumerate(Kt[k][z])
                          for c,pb in enumerate(Kt[k][z]))
                assert lhs == 2*sum(d[j-k:j])-k*d[j]
                count += 1
    report("lazy chain", states=n, mark_partitions=parts, k=k, b=b, r=r,
           branch_checks=count, nonzero_mark_gaps=strict)


def check_binary():
    # 3-bit row coins, each side has its correct output except on one
    # coin. L=4 here, h=2 and require 3 good rows.
    L = 4
    vectors = [(0,0,0,0),(1,3,7,2),(0,0,4,0),(1,3,3,2)]
    total = bad = pairs = 0
    for offsets in product(range(8),repeat=L):
        total += 1
        sides = [[tuple(i ^ int((a^b) == i) for a,b in zip(offsets,v))
                  for v in vectors] for i in (0,1)]
        if any(sum(x==i for x in word)<3 for i,side in enumerate(sides)
               for word in side):
            bad += 1
        else:
            for a,b in product(*sides):
                assert sum(x != y for x,y in zip(a,b)) >= 2
                pairs += 1
    tail = sum(comb(L,x)*7**x for x in range(3))
    assert bad <= 2*len(vectors)*tail
    report("finite correction lists", offsets=total, bad=bad,
           union_upper=2*len(vectors)*tail, checked_distances=pairs)
    assert Q(90,100)*2-1 == Q(80,100)
    assert Q(9,10)-Q(1,20)-Q(1,20)>Q(2,3)


def check_rec():
    ncheck = 0
    for k in range(1,6):
        for d in product((Q(0), Q(1,20), Q(1,10)), repeat=k+1):
            W = lambda b: sum(Q(i+1,k)*x for i,x in enumerate(b))
            assert W(d[1:])-W(d[:-1]) == d[-1]-sum(d[:-1])/k
            ncheck += 1
    # log 2 < 1 is already enough for the union estimate.
    assert 2*Q(9,100)**2*1000 > 3
    assert 3*Q(1,32)+Q(1,8)+Q(1,4) < Q(1,2)
    report("recurrence and constants", checks=ncheck)


if __name__ == "__main__":
    check_chain()
    check_binary()
    check_rec()
