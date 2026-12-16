"""One monitored seed, ordered survivor tuple, reverse decoding.

Symbols are (a,b) for swaps with a<b and (i,i,tag) for holds.
The first stage uses K tags, the second stage one. Zero-based labels.
"""
from functools import lru_cache
from itertools import combinations
from math import comb
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(1, str(Path(__file__).resolve().parents[1] /
                       '20261216-114740-reversible-cap-jump'))
from flagged import direct


def flip(x,t):
    a,b=t[:2]
    return b if x==a else a if x==b else x


@lru_cache(maxsize=256)
def alphabet(n,c):
    return tuple(combinations(range(n),2))+tuple((i,i,j) for i in range(n) for j in range(c))


def addition(t,inside,seed,c):
    a,b=t[:2]
    if a==b:
        return a if a not in inside and (c==1 or seed is None or t[2]==seed) else None
    if (a in inside)!=(b in inside):
        return a if a not in inside else b
    return None


def schedule(n,tags,tape,seed):
    marked=set()
    steps=[]
    for c,t in zip(tags,tape,strict=True):
        x=addition(t,marked,seed,c)
        steps.append(int(x is not None))
        if x is not None:
            marked.add(x)
    return tuple(steps),tuple(sorted(set(range(n))-marked))


def orbit(y,x,U):
    # Arrows y_i -> x_i. Only a path's starting vertex can be outside U.
    arcs=dict(zip(y,x,strict=True))
    out=[]
    for a in set(y)-set(x):
        b=a
        j=0
        while b in arcs:
            j+=1
            b=arcs.pop(b)
        out.append((1+(a in U),j))
    while arcs:
        b=next(iter(arcs))
        j=0
        while b in arcs:
            j+=1
            b=arcs.pop(b)
        out.append((0,j))
    return len(U),tuple(sorted(out))


class SurvivorTable:
    """Conditional on times of growth and final exterior, before partner choices."""
    def __init__(self,n,tags,seed,steps,Fset,g,b):
        self.n,self.tags,self.seed=n,tags,seed
        self.labels=frozenset(range(n))
        self.steps=steps
        self.start=tuple(Fset),frozenset(Fset)
        self.g,self.b=g,b
        self.y=tuple(g[i] for i in Fset)
        assert len(steps)==len(tags) and sum(steps)+len(Fset)==n
        self.length=len(steps)+b
        # Forward reachable representatives. Backward continuation counts.
        k=orbit(self.y,*self.start)
        layers=[{k:self.start}]
        rows=[]
        self.total=1
        for i in range(self.length):
            nxt={}
            rr={}
            deg=None
            for key,point in layers[-1].items():
                row=[]
                for _,state in self.moves(i,*point):
                    j=orbit(self.y,*state)
                    row.append(j)
                    nxt[j]=state
                assert row and (deg is None or deg==len(row))
                deg=len(row)
                rr[key]=row
            self.total*=deg
            rows.append(rr)
            layers.append(nxt)
        z={k:int(x==self.y) for k,(x,U) in layers[-1].items()}
        self.counts=[z]
        for rr in reversed(rows):
            z={k:sum(z[j] for j in row) for k,row in rr.items()}
            self.counts.append(z)
        self.counts.reverse()
        self.success=z[k]
        self.q=F(self.success,self.total)

    def moves(self,i,x,U):
        j=len(self.tags)-i-1
        if j>=0 and self.steps[j]:
            for a in sorted(self.labels-U):
                yield a,(x,U|{a})
            return
        c=self.tags[j] if j>=0 else 0
        marked=self.labels-U
        for t in alphabet(self.n,c):
            if j<0 or addition(t,marked,self.seed,c) is None:
                yield t,(tuple(flip(z,t) for z in x),U)

    def decode(self,index):
        if not 0<=index<self.success:
            raise IndexError('bad survivor index')
        x,U=self.start
        T=len(self.tags)
        tape=[None]*T
        after=[]
        hinv=direct.inv(self.g)
        for i in range(self.length):
            for a,state in self.moves(i,x,U):
                count=self.counts[i+1][orbit(self.y,*state)]
                if index<count:
                    x,U=state
                    if i<T:
                        tape[T-1-i]=a
                    else:
                        after.append(tuple(sorted(hinv[z] for z in a)))
                    break
                index-=count
            else:
                raise ArithmeticError('inconsistent continuation table')
        assert x==self.y and index==0
        w=tuple(reversed(after))
        deck=list(range(self.n))
        entering={}
        # Each insertion leaves the unmarked labels independent of its partner.
        for j,t in enumerate(tape):
            if self.steps[j]:
                entering[j]=deck[t]
            else:
                a,b=t[:2]
                deck[a],deck[b]=deck[b],deck[a]
        p=list(direct.mul(self.g,direct.inv(direct.product(self.n,w))))
        for j in reversed(range(T)):
            if self.steps[j]:
                a=tape[j]
                b=p.index(entering[j])
                tape[j]=((a,a,self.seed if self.tags[j]>1 else 0) if a==b
                         else tuple(sorted((a,b))))
            a,b=tape[j][:2]
            p[a],p[b]=p[b],p[a]
        assert p==list(range(self.n))
        assert schedule(self.n,self.tags,tape,self.seed)==(self.steps,self.start[0])
        return tuple(tape),w


def growth(n,s,c,union=False):
    return F((n-s)*(s+(c if union else 1)),comb(n,2)+n*c)


def tilt(n,tags,start,D):
    """Backward expectation of D**(n-final size) for every relevant size."""
    rows=[{s:D**(n-s) for s in range(start,n+1)}]
    for c in reversed(tags):
        prev=rows[-1]
        rows.append({s:prev[s]+growth(n,s,c)*(prev[min(s+1,n)]-prev[s])
                     for s in prev})
    return list(reversed(rows))


def coin(p,rng):
    assert 0<=p<=1
    return rng.randrange(p.denominator)<p.numerator


def late(n,tags,start,D,rng):
    rows=tilt(n,tags,start,D)
    s=start
    path=[]
    for i,c in enumerate(tags):
        p=growth(n,s,c)*rows[i+1][min(n,s+1)]/rows[i][s]
        g=int(coin(p,rng))
        s+=g
        path.append(g)
    return tuple(path),rows[0][start]
