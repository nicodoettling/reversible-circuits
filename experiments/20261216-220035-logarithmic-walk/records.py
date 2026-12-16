"""Sorted transfers, zero-based groups. Right multiplication swaps positions.

The deterministic code below is a reference for a complete trial. It is
not the elementary clock step. A hold (p,p,i) carries the tag i.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb, factorial, prod, ceil


def sizes(groups):
    return tuple(sorted(map(len, groups), reverse=True))


def change(a, i, j):
    b = list(a)
    b[i] += 1
    b[j] -= 1
    return tuple(sorted(b, reverse=True))


def branches(a):
    for j in range(1, len(a)):
        if not a[j]:
            break
        for i in range(j):
            yield i, j, change(a, i, j)


def schedule(n, steps=None):
    """Suffix parameters. A stopped schedule extends by its last entry."""
    H = sum(F(1,j) for j in range(1, n+1))
    D = comb(n,2)+n*n
    z = 1/(16*H)**2
    b = H/z
    slow = 1-(1-1/H)*n/(4*D)
    fast = 1-F(n,3*D)/(1+1/H)
    grid = 64*n**6
    out = [(b,z)]
    while b*n*n > 1 and (steps is None or len(out) <= steps):
        if b*n*H > 1:
            old = b
            b = F(ceil(grid*b*slow),grid)
            z *= (b/old)**2
        else:
            b = F(ceil(grid*b*fast),grid)
        out.append((b,z))
    return out


def potential(a, b, z):
    n, r = sum(a), sum(a)-a[0]
    return (prod((1+b*i)**v for i,v in enumerate(a)) *
            sum(comb(r,k)*comb(n,k)*z**k for k in range(r+1)))


def alphabet(n):
    return (tuple(combinations(range(n),2)) +
            tuple((p,p,i) for p in range(n) for i in range(n)))


class Records:
    def __init__(self, n, m, length=None):
        d = comb(n,2)
        self.n, self.m, self.D = n, m, d+n*n
        self.T = m*self.D//d if length is None else length
        if n<2 or not 0<=m<=self.T:
            raise ValueError('infeasible tape dimensions')
        self.multiplicity = comb(self.T,m)*(n*n)**(self.T-m)
        self.params = schedule(n, self.T)
        self.start = tuple(frozenset([i]) for i in range(n))
        self.size = self.capacity((1,)*n, self.T)
        self.bits = (self.size-1).bit_length()

    @lru_cache(maxsize=256)
    def capacity(self, a, s):
        if not s:
            return 1
        b,z = self.params[min(s,len(self.params)-1)]
        return int(self.D**s*prod(map(factorial,a))*potential(a,b,z)/factorial(self.n))

    def children(self, P, L, s):
        """One record, new position and label sets, child width."""
        n = self.n
        order = sorted(range(n),key=lambda i:(-len(P[i]),i))
        w = self.capacity(sizes(P),s-1)
        for j in order:
            if not P[j]:
                break
            for edge in combinations(sorted(P[j]),2):
                yield edge,P,L,w
            for i in range(n):
                if not P[i] or order.index(i)>=order.index(j):
                    for p in sorted(P[j]):
                        yield (p,p,i),P,L,w
            for i in order[:order.index(j)]:
                for p in sorted(P[j]):
                    Q = list(P)
                    Q[i],Q[j] = P[i]|{p},P[j]-{p}
                    Q = tuple(Q)
                    width = self.capacity(sizes(Q),s-1)
                    for x in sorted(L[j]):
                        R = list(L)
                        R[i],R[j] = L[i]|{x},L[j]-{x}
                        yield (p,x,i,j),Q,tuple(R),width

    def encode(self, tape):
        """Return (endpoint, rank) even for a wrong swap count."""
        if len(tape)!=self.T:
            raise ValueError('wrong length')
        P = L = self.start
        deck = list(range(self.n))
        rank = 0
        for s,t in zip(range(self.T,0,-1),tape):
            for r,Q,R,w in self.children(P,L,s):
                if len(r)==4:
                    p,x,i,j = r
                    if deck[p]==x and (t==(p,p,i) or
                            (len(t)==2 and p in t and sum(t)-p in P[i])):
                        break
                elif t==r:
                    break
                rank += w
            else:
                raise ValueError('invalid symbol')
            P,L = Q,R
            a,b = t[:2]
            deck[a],deck[b] = deck[b],deck[a]
        assert rank < self.size
        return tuple(deck),rank

    def recover(self, g, rank):
        if not 0<=rank<self.size:
            return None
        P = L = self.start
        stack = []
        for s in range(self.T,0,-1):
            for r,Q,R,w in self.children(P,L,s):
                if rank<w:
                    break
                rank -= w
            else:
                return None
            stack.append(r)
            P,L = Q,R
        if any(frozenset(g[p] for p in row)!=labs for row,labs in zip(P,L)):
            return None
        deck = list(g)
        rev = []
        for r in reversed(stack):
            if len(r)==4:
                p,x,i,j = r
                q = deck.index(x)
                r = (p,p,i) if q==p else (min(p,q),max(p,q))
            a,b = r[:2]
            deck[a],deck[b] = deck[b],deck[a]
            rev.append(r)
        assert deck == list(range(self.n))
        return tuple(reversed(rev))

    def decode(self, g, rank):
        tape = self.recover(g,rank)
        if tape is not None:
            word = tuple(t for t in tape if len(t)==2)
            if len(word)==self.m:
                return word
        return None
