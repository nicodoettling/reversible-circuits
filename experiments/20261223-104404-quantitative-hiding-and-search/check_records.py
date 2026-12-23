"""Exact coefficient, summation, and contraction checks for the one-time transfer."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from collections import defaultdict
from check_prefix import emit


def terms(r,b):
    for i in range(r):
        for a in range(b//2,b):
            d=[a+16*b*j*j for j in range(r)]
            q=prod((Q(x,x-d[i]) for j,x in enumerate(d) if i!=j),start=Q(1))
            yield i,a,d[i],q


def coefficients():
    checks=moments=0
    for b in (4,8,18):
        for r in range(1,21):
            upper=[Q(6,5)]+[Q(3,20*i*i) for i in range(1,r)]
            assert sum(upper)<=2
            weights=list(terms(r,b))
            for i,a,d,q in weights:
                assert abs(q)<=upper[i]
                checks+=1
            for k in range(r):
                assert sum(2*q*d**k for _,_,d,q in weights)==b*(k==0)
                moments+=1
    emit("square nodes and total weights",terms=checks,
         exact_moments=moments,node_counts=[1,20])


def grouping():
    total=ranges=0
    for b,r in product((4,6,8),range(2,7)):
        D=b+16*b*r*r
        T=50
        for j in range(r//2,r):
            end=T+(r-j-1)*D
            for i in range(r):
                v=16*b*i*i
                times=defaultdict(set)
                for s in range(T,end+1):
                    for a in range(b//2,b):
                        t=s+a
                        assert t-b>=0 and t-b+1<=s<=t
                        assert T<=t+v<=end+D
                        assert s not in times[t]
                        times[t].add(s)
                        total+=1
                assert len(times)==len({t+v for t in times})
                assert sum(map(len,times.values()))==(end+1-T)*(b//2)
                ranges+=1
    emit("summation over the shrinking time interval",pairs=total,
         shifted_intervals=ranges,rounds=[2,6])


def proof_norms():
    # The fiber projection centers on each two-state set.
    h0=(1,-1,2,-2)
    checks=0
    for rate in (0,1,2):
        K=[[Q(0) for i in range(4)] for j in range(4)]
        for x,y,r in ((0,1,2),(1,2,rate),(2,3,2)):
            K[x][y]=K[y][x]=Q(r,8)
        for i in range(4):
            K[i][i]=1-sum(K[i])
        def advance(x):
            return [sum(a*b for a,b in zip(row,x)) for row in K]
        def norm(x):
            return sum(a*a for a in x)/4
        def center(x):
            return [(a-x[i^1])/2 for i,a in enumerate(x)]
        for b,r in ((4,2),(8,3),(16,2)):
            nodes=list(terms(r,b))
            v=[list(h0)]
            for k in range(max(x[2] for x in nodes)):
                v.append(advance(v[-1]))
            Y=[sum(2*q*v[d][k]/b for i,a,d,q in nodes) for k in range(4)]
            assert norm(center(Y))<=32*norm(h0)/b
            assert norm(center(Y))<=4*max(sum(2*norm(center(v[d]))/b
                                  for i,a,d,q in nodes if i==u) for u in range(r))
            checks+=1
    emit("centered smoothing with exact signed weights",matrix_cases=checks,
         states=4,step_denominator=8)


if __name__=="__main__":
    coefficients()
    grouping()
    proof_norms()
