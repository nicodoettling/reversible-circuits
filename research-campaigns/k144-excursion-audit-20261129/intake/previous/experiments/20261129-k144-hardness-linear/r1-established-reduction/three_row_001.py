"""Polynomial subarc test and independent, guarded three-row replacement."""
from math import comb
from secrets import randbits
import flag_bank_001 as flag
import sorted_mixed_001 as full
import structural_001 as kernel
import syndrome_001 as dsd
import winding_six_001 as fast
from relative_001 import Relative


def formal(w,h):
    rows=[[int(i==j) for j in range(3)] for i in range(3)]
    for a in reversed(w):
        hh,i,j,c=flag.prior.literal.SYMBOLS[a]
        if hh==h and c in ("I","B"):
            rows[i]=[x^(y<<int(c=="B")) for x,y in zip(rows[i],rows[j])]
    return tuple(tuple(row) for row in rows)


def has_low_row(rows,r):
    if r<0:
        raise ValueError("negative row budget")
    width=max(x.bit_length() for row in rows for x in row)+r+1
    basis={}
    for row in rows:
        for k in range(r+1):
            col=sum(((x<<k)>>(r+1))<<(j*width) for j,x in enumerate(row))
            while col:
                high=col.bit_length()-1
                if high not in basis:
                    basis[high]=col
                    break
                col^=basis[high]
            if not col:
                return True
    return False


def side(h,d):
    return sum((fast.fast_sweep(h,i,j,1<<d) for i,j in ((0,1),(1,2),(2,0))),())


def shield(w):
    g=kernel.INDEX[0,1,2,"G"]
    return (g,g)+w+(g,g)


def weather(s,w,coats,bits):
    if not coats:
        return shield(w)
    t=2*max(1,(s.bit_length()-1)//8)
    out=[]
    for i in range(0,len(w),4*t):
        out.extend(shield(w[i:i+4*t]))
        out.extend(flag.guard_cell(s,t,bits))
    return tuple(out)


def guarded(space,pieces):
    def endpoints(piece):
        v=space.value(flag.axis.residual(piece))[0]
        if not v:
            return None
        return (space.edges[v[0][1]]//24,space.edges[v[-1][1]]//24)
    borders=[endpoints(piece) for piece in pieces]
    active=[i for i,p in enumerate(borders) if p is not None]
    if not active:
        return sum(pieces,())
    marks={}
    for i,j in zip(active,active[1:]+active[:1]):
        left,right=borders[i][1],borders[j][0]
        h=next(h for h in range(6) if h not in (left,right))
        marks[i]=shield(kernel.menu_b(h,0,2)*2)
    return tuple(a for i,part in enumerate(pieces) for a in part+marks.get(i,()))


def witness(s,rows,y,bits=randbits):
    origin=full.witness(s,rows,y,bits)
    if s<10000:
        return origin
    space=Relative(s)
    d=s//200
    pieces=[shield(origin)]
    for h in range(6):
        z=side(h,d)
        b=(kernel.INDEX[(h+3)%6,0,1,"B"],)
        for part in (z,b,z[::-1],b):
            pieces.append(weather(s,part,True,bits))
    candidate=guarded(space,pieces)
    if len(candidate)%2:
        raise AssertionError("three-row repair must be even")
    return candidate if len(candidate)<=36*s else origin


def sample(s,bits=randbits,planted=True):
    _,k=full.clock.active(s)
    rows=tuple(bits(2*k) for _ in range(k))
    if planted:
        t=2*k//16
        e=dsd.weight_mask(2*k,t,kernel.bounded(comb(2*k,t),s,bits))
        y=dsd.syndrome(rows,e)
    else:
        y=bits(k)
    w=witness(s,rows,y,bits)
    return w+(0,)*(36*s-len(w))
