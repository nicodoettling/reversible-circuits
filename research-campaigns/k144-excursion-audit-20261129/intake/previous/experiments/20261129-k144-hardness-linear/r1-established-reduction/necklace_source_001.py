"""True multi-side source with complete short bridges and a recoverable class code."""
from itertools import product
from math import comb,isqrt
from secrets import randbits

import multi_side_001 as side
import necklace_001 as neck
import structural_001 as kernel
import syndrome_001 as dsd


def continued(h,b):
    a=lambda i,j,c: kernel.INDEX[h,i,j,c]
    u=a(0,1,"B")
    v=a(0,1,"I")
    swap=(v,a(1,0,"I"),v)
    if b:
        return (u,v)+swap+(v,)*4
    x,y=a(0,2,"I"),a(2,1,"I")
    return (u,)+swap+(x,y,x,y,v)


def template(s,bits):
    r=s//100
    if not r:
        return ()
    three=[]
    for h in (0,2,4):
        digits=tuple(a for _ in range(r) for a in continued(h,bits(1)))
        three.append(side.drive(h,h+1,r)+digits)
    a,b,c=three
    return a+b+c+a[::-1]+c[::-1]+b[::-1]


def catalogue(s,t):
    return tuple(w for w in product(range(144),repeat=t) if side.prior.short.identity(s,w))


def make_cells(s,base,t,book):
    if t<2 or t%2 or not book or any(len(w)!=t for w in book):
        raise ValueError("invalid complete bridge duration")
    m=36*s
    number=(m-len(base))//t
    if number<=0:
        raise ValueError("empty genuine noise allocation")
    cells=[]
    for j in range(number):
        lo=j*len(base)//number
        hi=(j+1)*len(base)//number
        if lo<hi:
            cells.append((base[lo:hi],))
        cells.append(book)
    left=m-len(base)-number*t
    if left:
        assert left%2==0
        cells.append(((0,)*left,))
    return tuple(cells)


def orbit_cells(cells):
    def orbit(a):
        return a//24 if a%4==2 else -1
    # Keep duplicate shadow histories (two distinct true physical choices).
    return tuple(tuple(tuple(map(orbit,w)) for w in cell) for cell in cells)


def bins(s):
    k=isqrt((s>>120)//3)
    return k,2*k*k+k


def from_challenge(s,h,y,bits=randbits):
    if s<15:
        raise ValueError("unsupported physical parameter")
    k,width=bins(s)
    if len(h)!=k or not 0<=y<1<<k or any(not 0<=u<1<<(2*k) for u in h):
        raise ValueError("malformed DSD input")
    t=2*max(1,(s.bit_length()-1)//8)
    base=template(s,bits)
    physical=make_cells(s,base,t,catalogue(s,t))
    if not width:
        pick=tuple(kernel.bounded(len(cell),s,bits) for cell in physical)
    else:
        chart=neck.Chart(orbit_cells(physical))
        payload=y
        for row in reversed(h):
            payload=(payload<<(2*k))|row
        # Stratify by consecutive integer ranks; the final bin ends at total.
        lo=(payload*chart.total)>>width
        hi=((payload+1)*chart.total)>>width
        if hi==lo:
            return (0,)*(36*s)
        pick=chart.unrank(lo+kernel.bounded(hi-lo,s,bits))
    return tuple(a for cell,p in zip(physical,pick) for a in cell[p])


def sample(s,bits=randbits,planted=True):
    k,_=bins(s)
    h=tuple(bits(2*k) for _ in range(k))
    if planted:
        wt=2*k//16
        noise=dsd.weight_mask(2*k,wt,kernel.bounded(comb(2*k,wt),s,bits))
        y=dsd.syndrome(h,noise)
    else:
        y=bits(k)
    return from_challenge(s,h,y,bits)
