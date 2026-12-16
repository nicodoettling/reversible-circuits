"""One connected identity component. Uniform cycle completion and tree jump."""
from math import comb
from itertools import combinations
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(1, str(Path(__file__).resolve().parents[1] /
                       '20261216-114740-reversible-cap-jump'))
sys.path.insert(1, str(Path(__file__).resolve().parents[1] /
                       '20261216-130439-length-refresh'))
from jump import choose, tree_for_product, conjugate


def swap(p,t):
    a,b=t
    q=list(p)
    q[a],q[b]=q[b],q[a]
    return tuple(q)


def cycles(p):
    seen=set()
    sizes=[]
    for i in range(len(p)):
        if i not in seen:
            k=0
            while i not in seen:
                k+=1
                seen.add(i)
                i=p[i]
            sizes.append(k)
    return tuple(sorted(sizes))


@lru_cache(maxsize=16384)
def completions(shape,r):
    """Number of r-gate suffixes finishing in any one-cycle deck."""
    v=sum(shape)
    f=[1]
    for j in shape:
        f=[a-b for a,b in zip(f+[0]*j,[0]*j+f)]
    # Divide by 1-z by prefix summation.
    a=total=0
    for j in range(v):
        a+=f[j]
        total+=a*(comb(v,2)-v*j)**r
    count,rem=divmod(total,v)
    assert rem==0 and count>=0
    return count


def tail(v,r,index):
    labels=tuple(range(v))
    p=labels
    out=[]
    for i in reversed(range(r)):
        for t in combinations(labels,2):
            q=swap(p,t)
            n=completions(cycles(q),i)
            if index<n:
                p=q
                out.append(t)
                break
            index-=n
        else:
            raise IndexError('bad tail index')
    assert index==0 and cycles(p)==(v,)
    return tuple(out),{x:i for i,x in enumerate(p)}


def volume(v,t):
    if v<2 or t%2 or t<2*v-2:
        raise ValueError('infeasible connected parameters')
    return comb(t,v-1)*v**(v-2)*completions((1,)*v,t-v+1)


def decode(v,t,index):
    """One code per (word, arbitrary set of positions of a spanning tree)."""
    if not 0<=index<volume(v,t):
        raise IndexError('bad tree index')
    a,c=divmod(index,v**(v-2))
    b,u=divmod(a,completions((1,)*v,t-v+1))
    w,inverse=tail(v,t-v+1,u)
    T=tree_for_product(tuple(range(v)),inverse,c)
    chosen=choose(tuple(range(t)),v-1,b)
    out=list(T+w)
    for i in reversed(range(v-1)):
        for j in range(i,chosen[i]):
            x,y=out[j:j+2]
            out[j:j+2]=(conjugate(y,x),x)
    return tuple(out),chosen


def multiplicity(v,w):
    """Matrix-tree cofactor via fraction-free symmetric elimination."""
    n=v-1
    a=[[0]*v for _ in range(v)]
    for i,j in w:
        a[i][i]+=1
        a[j][j]+=1
        a[i][j]-=1
        a[j][i]-=1
    old=1
    for i in range(n-1):
        p=a[i][i]
        if not p:
            return 0
        for j in range(i+1,n):
            for k in range(i+1,n):
                x=p*a[j][k]-a[j][i]*a[i][k]
                a[j][k],rem=divmod(x,old)
                assert not rem
        old=p
    return a[n-1][n-1]


def step(v,w,rng):
    """Half-lazy connected independence Metropolis step."""
    if not rng.getrandbits(1):
        return w
    t=len(w)
    z,_=decode(v,t,rng.randrange(volume(v,t)))
    return z if rng.randrange(multiplicity(v,z))<multiplicity(v,w) else w


class Global:
    """Full independence Metropolis proposal of (TC.5). Slow examples exist."""
    def __init__(self,n,m):
        from refresh import count_table
        if n<2 or m<0 or m%2:
            raise ValueError('invalid identity length or degree')
        self.n,self.m=n,m
        self.C,self.Z=count_table(n,m)

    def ratio(self,w):
        from fractions import Fraction
        from jump import groups
        value=Fraction(1)
        for group in groups(w):
            part=tuple(w[i] for i in group)
            labels=sorted({x for t in part for x in t})
            names={x:i for i,x in enumerate(labels)}
            word=tuple((names[a],names[b]) for a,b in part)
            v,t=len(labels),len(part)
            value*=Fraction(self.C[v][t//2]*multiplicity(v,word),volume(v,t))
        return value

    def propose(self,rng):
        pos=tuple(range(self.m))
        labels=tuple(range(self.n))
        out=[None]*self.m
        while pos:
            n,h=len(labels),len(pos)//2
            choices=[]
            for k in range(1,h+1):
                for v in range(2,min(k+1,n)+1):
                    a=comb(2*h-1,2*k-1)*comb(n,v)*self.C[v][k]*self.Z[n-v][h-k]
                    if a:
                        choices.append((a,v,2*k))
            index=rng.randrange(self.Z[n][h])
            for a,v,t in choices:
                if index<a:
                    break
                index-=a
            else:
                raise ArithmeticError('bad component index')
            group=choose(labels,v,rng.randrange(comb(n,v)))
            slots=(pos[0],)+choose(pos[1:],t-1,rng.randrange(comb(2*h-1,t-1)))
            w,_=decode(v,t,rng.randrange(volume(v,t)))
            for j,(a,b) in zip(slots,w,strict=True):
                out[j]=group[a],group[b]
            pos=tuple(j for j in pos if j not in slots)
            labels=tuple(x for x in labels if x not in group)
        return tuple(out)

    def step(self,w,rng):
        if not rng.getrandbits(1):
            return w
        y=self.propose(rng)
        ratio=self.ratio(w)/self.ratio(y)
        return y if rng.randrange(ratio.denominator)<ratio.numerator else w
