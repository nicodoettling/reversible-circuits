"""R1.W/X sorted active-clock shell with all six parity modes and coded necklace."""
from math import comb
from secrets import randbits

import clock_shuffle_001 as base
import necklace_001 as necklace
from composed_001 import Geometric
import structural_001 as kernel
import syndrome_001 as dsd


class SilentFree(base.Free):
    def step(self,p,top,a):
        return (0,None,0) if a<0 else super().step(p,top,a)


class Decorated(base.RegularNecklace):
    def __init__(self,r,d,prefix=()):
        self.r=r
        self.size=d
        self.alphabet=tuple(range(d))
        self.prefix=tuple(prefix)
        root=2*r*d
        self.degree=root+d
        source=base.Shuffle(r,d,prefix[:root])
        old=dict(source.finals)
        source.finals={}
        for j in range(d):
            future={}
            for node in old:
                child=len(source.edges)
                source.edges.append([])
                allowed=(prefix[root+j],) if root+j<len(prefix) else (-1,j)
                for a in allowed:
                    if a in (-1,j):
                        source.edges[node].append((a,child,1))
                future[child]=1
            old=future
        source.finals=old
        source.cap=self.degree
        self.source=source
        self.transfer=Geometric(SilentFree(d),source)
        self.identity=self.transfer.eye
        self.F=self.transfer.F
        self.G=self.transfer.G
        self.end=max(old,default=0)
        counts=[0]*len(source.edges)
        counts[source.start]=1
        for i,row in enumerate(source.edges):
            for _,j,w in row:
                counts[j]+=counts[i]*w
        self.total=sum(counts[j]*w for j,w in old.items())

    def unrank(self,rank):
        k,neck,within=self.locate(rank)
        fixed=self.prefix
        for i in range(len(fixed),self.degree):
            opts=self.alphabet if i<2*self.r*self.size else (-1,i-2*self.r*self.size)
            for a in opts:
                child=Decorated(self.r,self.size,fixed+(a,))
                mass=child.exact(k,neck)
                if within<mass:
                    fixed+=(a,)
                    break
                within-=mass
            else:
                raise AssertionError("missing decorated class history")
        return fixed


def parity_tail(h):
    p=kernel.INDEX
    x,y=p[h,0,1,"I"],p[h,1,2,"I"]
    odd=x,y,x,y,p[h,0,2,"I"]
    return kernel.menu_b(h,0,2)+odd


def witness(s,h,y,bits=randbits):
    r,k=base.active(s)
    width=2*k*k+k
    if len(h)!=k or not 0<=y<1<<k or any(not 0<=row<1<<(2*k) for row in h):
        raise ValueError("malformed DSD instance")
    if not width:
        w=base.from_challenge(s,h,y,bits)
        return w+tuple(a for j in range(6) if bits(1) for a in parity_tail(j))
    chart=Decorated(r,6)
    payload=y
    for row in reversed(h):
        payload=(payload<<(2*k))|row
    lo=payload*chart.total>>width
    hi=(payload+1)*chart.total>>width
    if hi<=lo:
        return ()
    seq=chart.unrank(lo+kernel.bounded(hi-lo,s,bits))
    bank=tuple(tuple(bits(1) for _ in range(r)) for j in range(6))
    def side(indices,back):
        out=[]
        local=[0]*6
        for j in indices:
            i=r-1-local[j] if back else local[j]
            tick=base.clock(s,j,bank[j][i])
            out.extend(tick[::-1] if back else tick)
            local[j]+=1
        return tuple(out)
    return side(seq[:6*r],False)+side(seq[6*r:12*r],True)+tuple(a for j in seq[12*r:] if j>=0 for a in parity_tail(j))


def sample(s,bits=randbits,planted=True):
    r,k=base.active(s)
    h=tuple(bits(2*k) for _ in range(k))
    if planted:
        t=2*k//16
        e=dsd.weight_mask(2*k,t,kernel.bounded(comb(2*k,t),s,bits))
        y=dsd.syndrome(h,e)
    else:
        y=bits(k)
    w=witness(s,h,y,bits)
    if len(w)%2 or len(w)>36*s:
        raise AssertionError("active clock length mismatch")
    return w+(0,)*(36*s-len(w))
