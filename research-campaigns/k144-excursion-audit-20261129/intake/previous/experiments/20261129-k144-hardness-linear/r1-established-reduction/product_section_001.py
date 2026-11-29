"""Simultaneous GL trace programming with selector marks and true triangles."""
from functools import lru_cache
from math import comb, isqrt
from secrets import randbits

import matrix_section_001 as one
import structural_001 as kernel
import syndrome_001 as dsd


@lru_cache(maxsize=None)
def selector(t):
    # E01(A B^(t+1) A) = [E02(A), [E20(B^(t+1)), E01(A)]].
    return one.comm(one.compressed(0,2,"A"),one.comm(one.cyclic(2,0,1<<(t+1)),one.compressed(0,1,"A")))


def selected(t,rows):
    a=selector(t)
    result=[]
    for mark in one.navigate(t,rows):
        if mark==3:
            result.extend(a)
        else:
            result.append(mark)
    return tuple(result)


def left_matrix(t,marks,rows):
    n=3*t
    columns=tuple(sum(((rows[i]>>j)&1)<<i for i in range(n)) for j in range(n))
    changed=tuple(one.image(t,marks,col) for col in columns)
    return tuple(sum(((col>>i)&1)<<j for j,col in enumerate(changed)) for i in range(n))


def trace(rows):
    return sum((row>>i)&1 for i,row in enumerate(rows))&1


def trace_matrix(n,bit,budget,bits=randbits):
    if n<2 or bit not in (0,1):
        raise ValueError("bits and at least two rows required")
    for _ in range(budget):
        rows=tuple(bits(n) for _ in range(n))
        if trace(rows)==bit:
            basis={}
            if all(one.independent(basis,v) for v in rows):
                return rows
    rows=[1<<i for i in range(n)]
    if trace(rows)!=bit:
        rows[:2]=[2,3]
    return tuple(rows)


def scale(s):
    if s<15:
        raise ValueError("s must be at least fifteen")
    lo,hi=0,1<<(1+s.bit_length()//3)
    while lo+1<hi:
        mid=(lo+hi)//2
        if mid**3<=s:
            lo=mid
        else:
            hi=mid
    l=lo>>100
    return l if l>=15 else 0


def program_marks(l,matrices,parity,cloud):
    if len(matrices)!=l or not 0<=parity<64:
        raise ValueError("wrong projected target")
    prefix=list(cloud)
    got=0
    for a in prefix:
        if not 0<=a<6:
            raise ValueError("bad mark")
        got^=1<<a
    prefix.extend(i for i in range(6) if ((got^parity)>>i)&1)
    prefix=tuple(prefix)
    correction=[]
    for t,rows in zip(range(l,2*l),matrices):
        corrected=left_matrix(t,prefix[::-1],rows)
        correction.extend(selected(t,corrected))
    return prefix+tuple(correction)


def triangle(axis,orient):
    # Both candidate B sources in R=e01(B),e12(I),e01(B),e12(I),e02(B)
    # receive a genuine G-dependent low bit in the chosen nonlinear frame.
    g=() if not orient else (kernel.INDEX[axis,1,0,"G"],kernel.INDEX[axis,2,0,"G"])
    return g+kernel.menu_b(axis,0,2)+g[::-1]


def from_challenge(s,h,y,bits=randbits,cloud=True):
    l=scale(s)
    k=isqrt(l//3)
    if len(h)!=k or any(not 0<=r<1<<(2*k) for r in h) or not 0<=y<1<<k:
        raise ValueError("incorrect challenge parameter")
    payload=[(row>>j)&1 for row in h for j in range(2*k)]+[(y>>i)&1 for i in range(k)]
    payload.extend(bits(1) for _ in range(l-len(payload)))
    matrices=tuple(trace_matrix(3*t,z,18*s,bits) for t,z in zip(range(l,2*l),payload))
    noise=tuple(kernel.bounded(6,s,bits) for _ in range(s)) if cloud else ()
    marks=program_marks(l,matrices,bits(6),noise)
    w=tuple(a for mark in marks for a in triangle(mark,bits(1)))
    if len(w)%2:
        w+=kernel.i_neutral()
    if len(w)>36*s:
        raise AssertionError("physical word budget exceeded")
    return w+(0,)*(36*s-len(w))


def sample(s,bits=randbits,planted=True,cloud=True):
    k=isqrt(scale(s)//3)
    h=tuple(bits(2*k) for _ in range(k))
    if planted:
        wt=(2*k)//16
        e=dsd.weight_mask(2*k,wt,kernel.bounded(comb(2*k,wt),s,bits))
        y=dsd.syndrome(h,e)
    else:
        y=bits(k)
    return from_challenge(s,h,y,bits,cloud)
