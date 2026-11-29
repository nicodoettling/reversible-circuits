"""Independent actual-word presentations of six macroscopic commuting sides."""
from math import comb, isqrt
from secrets import randbits

import field_section_001 as field
import mixed_voltage_001 as mixed
import product_section_001 as product
import structural_001 as kernel
import syndrome_001 as dsd
from quotient_001 import prior


def drive(h,t,r):
    gates=prior.literal
    tick=(gates.ID[h,0,1,"B"],gates.ID[h,1,0,"I"],gates.ID[t,1,0,"B"],gates.ID[t,0,1,"I"])
    ctrl=gates.controlled(h,0,2,t,1)
    return (tick+ctrl)*r


def four_menu(h,choice):
    i=0 if choice<2 else 1
    j,k=[b for b in range(3) if b!=i]
    a=kernel.INDEX[h,i,j,"B"]
    b=kernel.INDEX[h,i,k,"B"]
    ret=(a,b,a,b)
    return ret if choice%2==0 else ret[::-1]


def coat(word,s,bits=randbits):
    output=[]
    for a in word:
        output.append(a)
        if bits(4):
            output.extend((0,0,0,0))
        else:
            h=kernel.bounded(6,s,bits)
            output.extend(four_menu(h,bits(2)))
    return tuple(output)


def independent_sides(s,bits):
    lo=max(1,s//400)
    hi=max(lo,s//300)
    rs=[lo+kernel.bounded(hi-lo+1,s,bits) for _ in range(3)]
    a,b,c=(drive(h,h+1,r) for h,r in zip((0,2,4),rs))
    return (a,b,c,a[::-1],c[::-1],b[::-1])


def from_challenge(s,h,y,bits=randbits):
    if s<15:
        raise ValueError("invalid M1 parameter")
    if s<1000:
        if h or y:
            raise ValueError("field probe dormant for this finite branch")
        return (0,)*(36*s)
    n=field.degree(s)
    l=product.scale(s)
    a,b=field.challenge_coefficients(s,h,y,bits)
    target=field.companion(a,b) if n else ()
    matrices=tuple(product.trace_matrix(3*t,bits(1),18*s,bits) for t in range(l,2*l))
    base=[]
    for side in independent_sides(s,bits):
        base.extend(side)
    cfg=mixed.parameters(s)
    if cfg:
        r,_,_=cfg
        width=224*r+48
        for pair in mixed.PAIRS:
            for _ in range(s//(100*width)):
                base.extend(mixed.menu(pair,r,bits(r-1)))
    for _ in range(s//4):
        base.extend(product.triangle(kernel.bounded(6,s,bits),bits(1)))
    prefix=tuple(a//24 for a in base if a%4==2)
    allmarks=field.program(n,l,target,matrices,bits(6),prefix)
    for mark in allmarks[len(prefix):]:
        base.extend(product.triangle(mark,bits(1)))
    output=coat(base,s,bits)
    if len(output)%2:
        output+=kernel.i_neutral()
    if len(output)>36*s:
        raise AssertionError("multi-side schedule exceeded 36s")
    return output+(0,)*(36*s-len(output))


def sample(s,bits=randbits,planted=True):
    k=isqrt((2*field.degree(s))//3)
    h=tuple(bits(2*k) for _ in range(k))
    if planted:
        wt=2*k//16
        e=dsd.weight_mask(2*k,wt,kernel.bounded(comb(2*k,wt),s,bits))
        y=dsd.syndrome(h,e)
    else:
        y=bits(k)
    return from_challenge(s,h,y,bits)
