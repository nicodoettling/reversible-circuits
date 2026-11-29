"""Combined unwound DSD clock, mixed voltage, complete local kernels and Fano bank."""
from math import comb
from secrets import randbits
import clock_parity_002 as raw
import clock_shuffle_001 as clock
import flag_bank_001 as flags
import mixed_voltage_001 as mixed
import structural_001 as kernel
import syndrome_001 as dsd


def protected(pair,r,k):
    i,j=pair
    f=(1<<r)|(k<<1)
    name=4*mixed.PAIRS.index(pair)
    tag=(name,name)+tuple(v for b in range(r-1) for v in (4*((k>>b)&1),)*2)
    first=mixed.poly_gate(i,f)
    second=mixed.open_gate(j,0,1)
    base=mixed.menu(pair,r,k)
    pad=(0,)*(len(base)-len(tag)-2*len(first)-2*len(second))
    parts=tag,first,second,first[::-1],second[::-1],pad
    assert sum(parts,())==base
    g=kernel.INDEX[0,1,2,"G"]
    out=[g,g]
    for w in parts:
        out.extend(w)
        out.extend((g,g))
    return tuple(out)


def witness(s,rows,y,bits=randbits):
    cfg=mixed.parameters(s)
    if cfg is None:
        return flags.witness(s,rows,y,bits)
    r,_,_=cfg
    width=224*r+62
    copies=s//(50*width)
    if not copies:
        return flags.witness(s,rows,y,bits)
    base=raw.witness(s,rows,y,bits)
    t=2*max(1,(s.bit_length()-1)//8)
    count=len(mixed.PAIRS)*copies
    result=[]
    for j in range(count):
        # Only the genuine clock/triangle base is split. All auxiliary cells remain intact.
        result.extend(base[j*len(base)//count:(j+1)*len(base)//count])
        pair=mixed.PAIRS[j%len(mixed.PAIRS)]
        result.extend(protected(pair,r,bits(r-1)))
        result.extend(flags.guard_cell(s,t,bits))
    result.extend(flags.full_bank(bits))
    if len(result)>36*s:
        return flags.witness(s,rows,y,bits)
    if len(result)%2:
        raise AssertionError("combined genuine source must be even")
    return tuple(result)


def sample(s,bits=randbits,planted=True):
    _,k=clock.active(s)
    rows=tuple(bits(2*k) for _ in range(k))
    if planted:
        t=2*k//16
        e=dsd.weight_mask(2*k,t,kernel.bounded(comb(2*k,t),s,bits))
        y=dsd.syndrome(rows,e)
    else:
        y=bits(k)
    w=witness(s,rows,y,bits)
    return w+(0,)*(36*s-len(w))
