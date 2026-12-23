"""Exact finite checks of the likelihood criterion and the coupling."""
from fractions import Fraction as Q
from itertools import permutations, product

from check_prefix import emit
from check_scales import powers


def mul(a,b):
    s = range(len(a))
    return [[sum(a[x][y]*b[y][z] for y in s) for z in s] for x in s]


def cycle(n):
    return [[Q(2*(x==y)+((y-x)%n in (1,n-1)),4)
             for y in range(n)] for x in range(n)]


def probability(p,c,a,all_permutations):
    s = range(len(p))
    n = len(s)
    p2 = mul(p,p)
    p4 = mul(p2,p2)
    pairs = list(product(s,repeat=2))
    overlap = {(u,v):sum(min(p[u][j],p[v][j]) for j in s) for u,v in pairs}
    e = sum((p[x][u]*p[x][v] for x,u,v in product(s,repeat=3)
             if p[x][v]>c*p2[u][v]),Q(0))/n
    b = sum((p4[u][v] for u,v in pairs if overlap[u,v]<a),Q(0))/n
    b2 = sum((p2[u][v] for u,v in pairs if overlap[u,v]<1/(2*c)),Q(0))/n
    assert b2 <= 4*e
    if 1<c<2:
        r = (2-c)/4
        assert sum((p4[u][v] for u,v in pairs
                    if overlap[u,v]<2*(1-r)/c-1),Q(0))/n <= 4*e/r
    for d in (1,2,7):
        loss = sum(max(0,p4[u][v]-d*p2[u][v]) for u,v in pairs)/n
        if a<=1/(2*c):
            assert b<=4*d*e+loss
    sizes = 0
    for m in (1,max(1,n//2),n):
        top = [set(sorted(s,key=lambda j:-p2[v][j])[:m]) for v in s]
        e1 = sum((p[x][v] for x,v in pairs if m*p[x][v]>1),Q(0))/n
        e2 = sum((p2[x][v] for x,v in pairs if x not in top[v]),Q(0))/n
        assert e<=e1+e2+1/c
        sizes += 1
    exits = {}
    charges = 0
    for x,y in pairs:
        exits[x,y] = 0
        if x==y or overlap[x,y]<a:
            continue
        common = [min(p[x][j],p[y][j]) for j in s]
        pay = [a*v/(2*overlap[x,y]) for v in common]
        nextpair = [[(p[x][u]-pay[u])*(p[y][v]-pay[v])/(1-a/2)
                     +pay[u]*(u==v) for v in s] for u in s]
        assert list(map(sum,nextpair))==p[x]
        assert list(map(sum,zip(*nextpair)))==p[y]
        assert sum(nextpair[j][j] for j in s)>=a/2
        for u,v in pairs:
            if overlap[u,v] < a:
                exits[x,y] += nextpair[u][v]
            retained = sum(common[j] for j in s if p[x][j]<=c*p2[u][j]
                           and p[y][v]<=c*p2[j][v])
            if retained>=a/2:
                assert p4[u][v]>=a*p[y][v]/(2*c*c)
                charges += 1
    count = 0
    for perm in permutations(s) if all_permutations else [
            [(x+j)%n for x in s] for j in s]:
        assert sum(exits[x,perm[x]] for x in s)/n <= 4*(e+c*c*b)/a
        count += 1
    return e,b,count,charges,sizes


def main():
    cases = tests = bounds = sizes = 0
    blocks = [[Q((x//2)==(y//2),2) for y in range(4)] for x in range(4)]
    for p in [powers()[i] for i in (1,2,5,10)]+[blocks,cycle(5)]:
        for c,a in product([Q(1),Q(3,2),Q(19,10),Q(2),Q(10)],
                           [Q(1,8),Q(1,2),Q(2,3)]):
            e,b,count,charges,total = probability(p,c,a,True)
            if p==blocks:
                assert e==b==0
            cases += 1
            tests += count
            bounds += charges
            sizes += total
    emit("stationary permutation couplings, three-point heat baths, "
         "disconnected redraw and cycle", parameter_sets=cases,
         couplings=tests, retained_bounds=bounds, size_bounds=sizes)
    e,b,count,charges,total = probability(cycle(9),Q(16),Q(1,8),False)
    assert e==0 and b>=Q(1,256)
    emit("nine-cycle boundary", e16=str(e), b=str(b), rotations=count)


if __name__ == "__main__":
    main()
