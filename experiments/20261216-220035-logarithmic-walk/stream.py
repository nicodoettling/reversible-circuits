"""Polynomial-space rank source for intermediate-length identity words.

Computations at distinct specializations and partitions are streamed.
Only bounded-size caches are used. See Section 35 for the identities.
"""
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import comb, factorial as fac, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1] /
                      '20261216-133428-gate-edits'))
from fixed import ConnectedRanks, count_table
import refresh


def partitions(n):
    """Descending rows, streamed with polynomial stack space."""
    stack = [(n,n,())]
    while stack:
        m,k,row = stack.pop()
        if not m:
            yield row
        for a in range(1,min(k,m)+1):
            stack.append((m-a,a,row+(a,)))


def det(rows):
    a = [list(map(F,row)) for row in rows]
    d = F(1)
    for i in range(len(a)):
        for j in range(i,len(a)):
            if a[j][i]:
                break
        else:
            return F(0)
        if i!=j:
            a[i],a[j] = a[j],a[i]
            d = -d
        d *= a[i][i]
        for j in range(i+1,len(a)):
            c = a[j][i]/a[i][i]
            if c:
                for k in range(i,len(a)):
                    a[j][k] -= c*a[i][k]
    return d


def box(nu):
    return product(*(range(v+1) for v in nu))


def diff(nu, point):
    return (-1)**(sum(nu)-sum(point))*prod(comb(a,b) for a,b in zip(nu,point))


def integral(x):
    assert x.denominator==1
    return x.numerator


def weight(nu):
    return sum(i*c for i,c in enumerate(nu,1))


def evaluate(n, point, t):
    """All cut-join polynomials at p_i=point[i-1] up through time t."""
    h = [F(1)]
    for k in range(1,2*n):
        h.append(sum(h[k-i]*p for i,p in enumerate(point[:k],1))/k)
    out = [F(0)]*(t+1)
    for lam in partitions(n):
        ell = len(lam)
        rows = [[a-i+j for j in range(ell)] for i,a in enumerate(lam)]
        d = fac(n)*det([[F(1,fac(k)) if k>=0 else 0 for k in row] for row in rows])
        term = d*det([[h[k] if k>=0 else 0 for k in row] for row in rows])
        eigen = sum(a*(a-1)//2-i*a for i,a in enumerate(lam))
        for u in range(t+1):
            out[u] += term
            term *= eigen
    return out


@lru_cache(maxsize=256)
def unrestricted(nu, t):
    """Counts for one specified endpoint of multiplicities nu."""
    n = weight(nu)
    if not n:
        return (1,)+(0,)*t
    ans = [F(0)]*(t+1)
    for p in box(nu):
        f = F(diff(nu,p)*prod(i**k for i,k in enumerate(nu,1)),fac(n))
        for u,a in enumerate(evaluate(n,p,t)):
            ans[u] += f*a
    return tuple(map(integral,ans))


def log_term(nu, t, p):
    n = weight(nu)
    A = [[F(0)]*(t+1) for _ in range(n+1)]
    for b in box(nu):
        c = prod(F(i**k,fac(k)) for i,k in zip(p,b))
        if c:
            k = weight(b)
            for u,a in enumerate(unrestricted(b,t)):
                A[k][u] += c*F(a,fac(u))
    # L[k] is k times the k-th coefficient of log(A) in vertex size.
    L = [[k*a for a in row] for k,row in enumerate(A)]
    for k in range(1,n+1):
        for i in range(1,k):
            for u,a in enumerate(L[i]):
                if a:
                    for s in range(t+1-u):
                        L[k][u+s] -= a*A[k-i][s]
    return L[n][t]/n


@lru_cache(maxsize=256)
def connected(nu,t):
    return integral(fac(t)*sum(diff(nu,p)*log_term(nu,t,p) for p in box(nu)))


def types(shape):
    return tuple(shape.count(i) for i in range(1,max(shape)+1))


class StreamRanks(ConnectedRanks):
    def count(self,shape,t):
        if not self.feasible(shape,t):
            return 0
        return connected(types(shape),t)

    def decode(self,labels,t,rank):
        return super().decode(labels,tuple(range(len(labels))),t,rank)


class Source(refresh.Code):
    """Use the inherited first-slot interleaving with new list widths."""
    def width(self,k,v):
        if v<=self.limit or k<=3:
            return self.C[v][k]
        return refresh.jump.component_size(k,v)

    def __init__(self,n,m,limit=None):
        if n<2 or m<0 or m%2:
            raise ValueError('infeasible identity parameters')
        self.n,self.h = n,m//2
        self.C,Z = count_table(n,m)
        self.total = Z[n][self.h]
        self.small = StreamRanks()
        self.use_full = set()
        for v in (range(2,min(n,self.h+1)+2) if limit is None else [limit]):
            self.limit = v
            self.mass = {(u,0):1 for u in range(n+1)}
            for j in range(1,self.h+1):
                for u in range(n+1):
                    self.mass[u,j] = sum(b for _,_,b in self.choices(u,j))
            self.size = self.mass[n,self.h]
            if self.size<=2*self.total or limit is not None:
                break
        self.bits = (self.size-1).bit_length()
        assert self.total<=self.size and (limit is not None or self.size<=2*self.total)
