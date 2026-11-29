"""A deterministic mixed-axis voltage and its independent true-relator source."""
from functools import lru_cache
from itertools import combinations
from math import isqrt
from secrets import randbits

import matrix_section_001 as single
import product_section_001 as product
import structural_001 as kernel
import syndrome_001 as dsd
from quotient_001 import prior

I=kernel.INDEX
PAIRS=tuple(combinations(range(5),2))


def nth_root(x,n):
    lo,hi=0,1<<(1+x.bit_length()//n)
    while lo+1<hi:
        mid=(lo+hi)//2
        if mid**n<=x:
            lo=mid
        else:
            hi=mid
    return lo


def parameters(s):
    if s<15:
        raise ValueError("invalid M1 dimension")
    r=(s.bit_length()-1)//4096
    if r<2:
        return None
    window=nth_root(s,16)
    size=1<<(r-1)
    p=nth_root(size,4)
    degree_width=1<<(6*window-1).bit_length()
    if 15+window+r>s or (2*size+2)*degree_width>3*(s-15-window):
        return None
    return r,window,p


def comm(a,b):
    return a+b+a[::-1]+b[::-1]


@lru_cache(maxsize=None)
def open_gate(axis,i,j):
    k=3-i-j
    bs=comm((I[axis,i,j,"B"],),(I[axis,j,k,"B"],))
    wrap=comm(bs,(I[axis,k,j,"A"],))
    return (I[axis,i,j,"B"],)+wrap


def poly_gate(axis,poly):
    result=[]
    for a in dsd.sweep(axis,0,1,poly):
        h,i,j,c=prior.literal.SYMBOLS[a]
        result.extend(open_gate(h,i,j) if c=="B" else (a,))
    return tuple(result)


def menu(pair,r,k):
    if pair not in PAIRS or r<1 or not 0<=k<1<<(r-1):
        raise ValueError("invalid marked menu")
    i,j=pair
    f=(1<<r)|(k<<1)
    name=4*PAIRS.index(pair)
    tag=(name,name)+tuple(a for bit in range(r-1) for a in (4*((k>>bit)&1),)*2)
    w=tag+comm(poly_gate(i,f),open_gate(j,0,1))
    total=224*r+48
    if len(w)>total or len(w)%2:
        raise AssertionError("invalid equal-clock menu")
    return w+(0,)*(total-len(w))


def rows(s,x,start,length):
    return tuple((x>>(i*s+start))&((1<<length)-1) for i in range(3))


def canonical_high(s,x,length):
    data=list(rows(s,x,15,length))
    lead=0
    for col in range(length):
        chosen=next((u for u in range(lead,3) if (data[u]>>col)&1),None)
        if chosen is None:
            continue
        data[lead],data[chosen]=data[chosen],data[lead]
        for u in range(3):
            if u!=lead and ((data[u]>>col)&1):
                data[u]^=data[lead]
        lead+=1
        if lead==3:
            break
    return sum(row<<(i*length) for i,row in enumerate(data))


def point_key(s,x,window,need):
    # Anchor consists of vectors in F2^3, invariantizing the remaining columns.
    coords={0:0}
    k=0
    for j in range(15,15+window):
        v=sum(((x>>(h*s+j))&1)<<h for h in range(3))
        if v not in coords:
            coords.update({a^v:w|(1<<k) for a,w in tuple(coords.items())})
            k+=1
            if k==3:
                break
    if k<3:
        return 0
    if 15+window+(need+2)//3>s:
        raise ValueError("insufficient unused high columns")
    out=0
    for j in range((need+2)//3):
        pos=15+window+j
        v=sum(((x>>(h*s+pos))&1)<<h for h in range(3))
        out|=coords[v]<<(3*j)
    return out&((1<<need)-1)


@lru_cache(maxsize=None)
def trace_one(width):
    return 1 if width==1 else trace_one(width//2)<<(width//2)


def field_product(width,x,y):
    if x==0 or y==0:
        return 0
    if x==1:
        return y
    if y==1:
        return x
    if width==1:
        return x&y
    h=width//2
    mask=(1<<h)-1
    a,b=x&mask,x>>h
    c,d=y&mask,y>>h
    ac=field_product(h,a,c)
    bd=field_product(h,b,d)
    top=field_product(h,a^b,c^d)^ac
    base=ac^field_product(h,trace_one(h),bd)
    return base|(top<<h)


def color(s,point,pair,config=None):
    config=parameters(s) if config is None else config
    if config is None:
        return 0
    r,window,p=config
    width=1<<(6*window-1).bit_length()
    count=2*(1<<(r-1))+2
    key=point_key(s,point[5],window,width*count)
    left=canonical_high(s,point[pair[0]],window)
    right=canonical_high(s,point[pair[1]],window)
    x=left|(right<<(3*window))
    answer=0
    mask=(1<<width)-1
    for j in reversed(range(count)):
        answer=field_product(width,answer,x)^((key>>(j*width))&mask)
    return answer&((1<<p)-1)


def lifted(s,w,point,pair,config=None):
    val=0
    for a in reversed(w):
        changed=prior.native.apply(s,prior.literal.SYMBOLS[a],point)
        if a%4==2 and a//24==pair[0]:
            val^=color(s,point,pair,config)^color(s,changed,pair,config)
        point=changed
    return point,val


def from_challenge(s,h,y,bits=randbits,config=None):
    # config is an optional unscaled menu solely for finite diagnostics.
    l=product.scale(s)
    k=isqrt(l//3)
    if len(h)!=k or any(not 0<=r<1<<(2*k) for r in h) or not 0<=y<1<<k:
        raise ValueError("bad matrix challenge")
    payload=[(row>>j)&1 for row in h for j in range(2*k)]+[(y>>j)&1 for j in range(k)]
    payload.extend(bits(1) for _ in range(l-len(payload)))
    matrices=tuple(product.trace_matrix(3*t,z,18*s,bits) for t,z in zip(range(l,2*l),payload))
    config=parameters(s) if config is None else config
    mixed=[]
    if config:
        r,_,_=config
        width=224*r+48
        for pair in PAIRS:
            for _ in range(s//(10*width)):
                mixed.extend(menu(pair,r,bits(r-1)))
    for _ in range(s):
        mixed.extend(product.triangle(kernel.bounded(6,s,bits),bits(1)))
    first=tuple(a//24 for a in mixed if a%4==2)
    allmarks=product.program_marks(l,matrices,bits(6),first)
    for mark in allmarks[len(first):]:
        mixed.extend(product.triangle(mark,bits(1)))
    w=tuple(mixed)
    if len(w)%2:
        w+=kernel.i_neutral()
    if len(w)>36*s:
        raise AssertionError("exhausted literal clock")
    return w+(0,)*(36*s-len(w))
