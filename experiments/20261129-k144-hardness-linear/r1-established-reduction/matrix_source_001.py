"""DSD-programmed matrix projection of literal full-length true words."""
from math import comb
from secrets import randbits

import matrix_section_001 as section
import structural_001 as kernel
import syndrome_001 as dsd


def from_challenge(s,mat,y,bits=randbits):
    t=section.target_size(s)
    if not t:
        return section.supplied(s,())
    k=t//4
    if len(mat)!=k:
        raise ValueError("challenge parameter mismatch")
    values=[section.programmed(t,mat,y,18*s,bits)]
    for _ in range(5):
        rows=tuple(bits(2*k) for _ in range(k))
        values.append(section.programmed(t,rows,bits(k),18*s,bits))
    return section.supplied(s,values)


def sample(s,bits=randbits,planted=True):
    t=section.target_size(s)
    if not t:
        return section.supplied(s,())
    k=t//4
    rows=tuple(bits(2*k) for _ in range(k))
    if planted:
        wt=(2*k)//16
        e=dsd.weight_mask(2*k,wt,kernel.bounded(comb(2*k,wt),s,bits))
        y=dsd.syndrome(rows,e)
    else:
        y=bits(k)
    return from_challenge(s,rows,y,bits)
