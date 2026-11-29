"""A bounded multiscale schedule of independently presented six-axis true polygons."""
from math import comb
from secrets import randbits
import six_row_002 as outer
from relative_001 import Relative

old=outer.old


def shuffle(vals,s,bits):
    a=list(vals)
    for i in range(len(a)-1,0,-1):
        j=old.kernel.bounded(i+1,s,bits)
        a[i],a[j]=a[j],a[i]
    return tuple(a)


def schedule(s):
    if s<10000:
        return ()
    t=2*max(1,(s.bit_length()-1)//8)
    level=(t-1).bit_length()
    degrees=[s//300]
    while (1<<level)<=s:
        d=1<<level
        n=s//(2048*d*(level+1)**2)
        degrees.extend([d]*n)
        level+=1
    return tuple(degrees)


def witness(s,rows,y,bits=randbits):
    body=old.full.witness(s,rows,y,bits)
    all_d=shuffle(schedule(s),s,bits)
    if not all_d:
        return body
    space=Relative(s)
    pieces=[]
    # Keep the input backbone intact so no preexisting auxiliary cell is re-sorted.
    pieces.append(old.shield(body))
    for d in all_d:
        axes=shuffle(range(6),s,bits)
        shifts=[]
        for h in axes:
            rows3=shuffle(range(3),s,bits)
            by=tuple(zip(rows3,rows3[1:]+rows3[:1]))
            part=sum((old.fast.fast_sweep(h,i,j,1<<d) for i,j in by),())
            shifts.append(part)
        inner=shifts[1+old.kernel.bounded(4,s,bits)]
        pattern=shifts+[inner]+[q[::-1] for q in shifts[::-1]]+[inner[::-1]]
        for q in pattern:
            pieces.append(old.weather(s,q,True,bits))
    w=old.guarded(space,pieces)
    if len(w)%2:
        raise AssertionError("misaligned multiscale true polygon")
    return w if len(w)<=36*s else body


def sample(s,bits=randbits,planted=True):
    _,k=old.full.clock.active(s)
    rows=tuple(bits(2*k) for _ in range(k))
    if planted:
        t=2*k//16
        e=old.dsd.weight_mask(2*k,t,old.kernel.bounded(comb(2*k,t),s,bits))
        y=old.dsd.syndrome(rows,e)
    else:
        y=bits(k)
    w=witness(s,rows,y,bits)
    return w+(0,)*(36*s-len(w))
