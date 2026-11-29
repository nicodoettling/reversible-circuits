"""Pointwise kernel seeds with a decodable DSD label and independent walk repairs."""
from math import comb, prod
from secrets import randbits

import syndrome_001 as dsd

INDEX=dsd.INDEX
ROOTS=tuple((i,j) for i in range(3) for j in range(3) if i!=j)
PAIRS=tuple((a,b) for a in range(6) for b in range(6) if a!=b)


def bounded(count,s,bits):
    if count<1:
        raise ValueError("empty rank")
    return bits((count-1).bit_length()+18*s)%count if count>1 else 0


def menu_b(axis,target,source):
    middle=3-target-source
    x=INDEX[axis,target,middle,"B"]
    y=INDEX[axis,middle,source,"I"]
    return (x,y,x,y,INDEX[axis,target,source,"B"])


def i_neutral():
    x=INDEX[0,0,1,"I"]
    y=INDEX[0,1,2,"I"]
    return (x,y,x,y,INDEX[0,0,2,"I"])


def stack_sphere(radius,rank):
    size=6*5**(radius-1)
    if radius<1 or not 0<=rank<size:
        raise ValueError("bad sphere rank")
    stack=[]
    for pos in range(radius):
        step=5**(radius-1-pos)
        digit,rank=divmod(rank,step)
        choices=[x for x in range(6) if not stack or x!=stack[-1]]
        stack.append(choices[digit])
    return tuple(stack)


def payload(s,matrix,y,radii,offset):
    k,n,_=dsd.sizes(s)
    if len(matrix)!=k or not 0<=y<1<<k or any(not 0<=row<1<<n for row in matrix):
        raise ValueError("bad DSD instance")
    if len(radii)!=6 or any(r<1 for r in radii):
        raise ValueError("six nonempty stacks required")
    widths=tuple(6*5**(r-1) for r in radii)
    cell=prod(widths)//(1<<(n*k+k))
    if not 0<=offset<cell:
        raise ValueError("bad rank offset")
    packed=y
    for row in reversed(matrix):
        packed=(packed<<n)|row
    rank=packed*cell+offset
    words=[]
    for axis,(width,radius) in enumerate(zip(widths,radii)):
        rank,local=divmod(rank,width)
        for root in stack_sphere(radius,local):
            words.extend(menu_b(axis,*ROOTS[root]))
    if rank:
        raise AssertionError("rank overflow")
    return tuple(words)


def wrap_correction(s,bits):
    # B^s=I. The commutator of a zero shear with any A/G shear is identity.
    typ=bounded(3,s,bits)
    if typ==0:
        return ()
    axis=bounded(6,s,bits)
    i,j=ROOTS[bounded(6,s,bits)]
    k=3-i-j
    zero=dsd.sweep(axis,k,j,(1<<s)|1)
    if typ==1:
        return zero
    x=INDEX[axis,i,k,"A" if bits(1)==0 else "G"]
    return (x,)+zero+(x,)+zero[::-1]


def cross_block(i,j,s,bits):
    b=INDEX[i,*ROOTS[bounded(6,s,bits)],"B"]
    h=bounded(3,s,bits)
    if not h:
        return (b,b,b,b)
    a=INDEX[j,0,h,"I"]
    return (a,b,a,b)


def low_block(s,bits):
    axis=bounded(6,s,bits)
    i,j=ROOTS[bounded(6,s,bits)]
    # Even G is constant on this line while only axis h changes.
    c="A" if bits(1)==0 else "G"
    b=INDEX[axis,i,j,"B"]
    a=INDEX[axis,i,j,c]
    return (a,b,a,b)


def emit(s,matrix,y,bits=randbits,level=2):
    if level not in (0,1,2):
        raise ValueError("unknown repair level")
    k,n,_=dsd.sizes(s)
    lo=max(1,s//12)
    hi=max(lo,s//6)
    rs=tuple(lo+bounded(hi-lo+1,s,bits) for _ in range(6))
    cells=prod(6*5**(r-1) for r in rs)//(1<<(k*n+k))
    base=payload(s,matrix,y,rs,bounded(cells,s,bits))
    blocks=[]
    if level>=1:
        for i,j in PAIRS:
            for _ in range(s//15):
                blocks.append(cross_block(i,j,s,bits))
    if level>=2:
        blocks.extend(low_block(s,bits) for _ in range(s//2))
    for h in range(len(blocks)-1,0,-1):
        p=bounded(h+1,s,bits)
        blocks[p],blocks[h]=blocks[h],blocks[p]
    word=base+tuple(a for b in blocks for a in b)+wrap_correction(s,bits)
    if len(word)%2:
        word+=i_neutral()
    if len(word)>36*s:
        raise AssertionError("linear schedule overflow")
    return word+(0,)*(36*s-len(word))


def source(s,bits=randbits,planted=True,level=2):
    k,n,t=dsd.sizes(s)
    mat=tuple(bits(n) for _ in range(k))
    if planted:
        e=dsd.weight_mask(n,t,bounded(comb(n,t),s,bits))
        y=dsd.syndrome(mat,e)
    else:
        y=bits(k)
    return emit(s,mat,y,bits,level)
