"""Full Fano-star noise, F-neutral true microcells, and optional genuine winding."""
from collections import deque
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path
from secrets import randbits
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"coordinator"))
import axis_stream_v1 as axis
import ring_sweep_v1 as ring
import clock_parity_002 as source
import clock_shuffle_001 as clock
import necklace_001 as neck
import structural_001 as kernel
import syndrome_001 as dsd
from quotient_001 import prior

FLAGS=tuple((u,v) for u in range(1,8) for v in range(1,8) if (u&v).bit_count()%2==0)


def elementary(i,j,x,dual=False):
    if dual:
        i,j=j,i
    return x^(((x>>j)&1)<<i)


def high(value,word):
    v,p=value
    for a in word:
        h,i,j,c=prior.literal.SYMBOLS[a]
        if c=="I":
            r=tuple(elementary(i,j,x) for x in p[0])
            t=tuple(elementary(i,j,x,True) for x in p[1])
            # p is stored as images on ordered basis vectors; right multiplication
            # adds a source column of p to the target column of the new action.
            r=list(p[0]); t=list(p[1])
            r[j]^=r[i]; t[i]^=t[j]
            p=(tuple(r),tuple(t))
        elif c=="B":
            f=(p[0][i],p[1][j])
            v ^= 1<<FLAGS.index(f)
    return v,p


IDFRAME=((1,2,4),(1,2,4))


def star_mask(value,dual):
    return sum(1<<j for j,flag in enumerate(FLAGS) if flag[int(dual)]==value)


@lru_cache(maxsize=None)
def root_route(value,dual):
    queue=deque([(1,())])
    seen={1}
    while queue:
        x,path=queue.popleft()
        if x==value:
            return path
        for i in range(3):
            for j in range(3):
                if i!=j:
                    y=elementary(i,j,x,dual)
                    if y not in seen:
                        seen.add(y)
                        queue.append((y,((i,j),)+path))
    raise AssertionError("unreachable Fano point")


def stars(h):
    ops=prior.literal
    tri=kernel.menu_b(h,0,2)
    # kernel.menu_b(h,0,2) uses B_01, I_12. Reverse and block-transpose for the dual.
    dualtri=tuple(ops.ID[k,j,i,c] for a in tri[::-1] for k,i,j,c in (ops.SYMBOLS[a],))
    result=[]
    for dual,base in ((False,tri),(True,dualtri)):
        for v in range(1,8):
            frame=tuple(ops.ID[h,i,j,"I"] for i,j in root_route(v,dual))
            result.append((star_mask(v,dual),frame+base+frame[::-1]))
    return result


@lru_cache(maxsize=None)
def basis(h):
    rows=stars(h)
    mask0,word0=rows[0]
    selected=[]
    pivots={}
    for mask,word in rows[1:]:
        image=mask^mask0
        rem=image
        while rem:
            i=rem.bit_length()-1
            if i not in pivots:
                pivots[i]=rem
                selected.append((image,word0+word))
                break
            rem^=pivots[i]
    if len(selected)!=12:
        raise ArithmeticError("wrong Fano line incidence rank")
    return tuple(selected)


def full_bank(bits):
    g=kernel.INDEX[0,1,2,"G"]
    out=[g]
    for h in range(6):
        quiet=kernel.INDEX[h,0,1,"I"]
        for _,word in basis(h):
            out.extend(word if bits(1) else (quiet,)*len(word))
    out.append(g)
    return tuple(out)


def fshadow(w):
    return neck.normal(a//24 for a in axis.residual(w) if a%4==2)


@lru_cache(maxsize=None)
def catalogue(s,length):
    return tuple(w for w in product(range(144),repeat=length) if
                 not fshadow(w) and prior.short.identity(s,w))


def guard_cell(s,t,bits):
    g=kernel.INDEX[0,1,2,"G"]
    length=0
    while length<t and bits(1):
        length+=2
    choices=catalogue(s,length)
    w=choices[kernel.bounded(len(choices),s,bits)]
    return (g,)+w+(0,)*(t-length)+(g,)


def winding(s,h,i,j,mode):
    if mode==0:
        return ()
    if mode not in (1,2):
        raise ValueError("winding mode must be 0, 1, or 2")
    # X^s+1 or X^{s+1}+X vanishes at the genuine cyclic physical B.
    poly=((1<<s)|1)<<(mode-1)
    w=ring.sweep(h,i,j,poly)
    if len(w)%2:
        x,y=kernel.INDEX[h,0,1,"I"],kernel.INDEX[h,1,2,"I"]
        w+=(x,y,x,y,kernel.INDEX[h,0,2,"I"])
    g=kernel.INDEX[0,1,2,"G"]
    return (g,)+w+(g,)


def witness(s,h,y,bits=randbits,wind=None):
    base=source.witness(s,h,y,bits)
    flagged=full_bank(bits)
    if len(flagged)+len(base)>15*s:
        return base
    t=2*max(1,(s.bit_length()-1)//8)
    out=[]
    for i in range(0,len(base),3*t):
        out.extend(base[i:i+3*t])
        out.extend(guard_cell(s,t,bits))
    out.extend(flagged)
    if wind is not None:
        out.extend(winding(s,*wind))
    if len(out)>36*s or len(out)%2:
        raise AssertionError("guarded kernel microcell budget exceeded")
    return tuple(out)


def sample(s,bits=randbits,planted=True,wind=None):
    _,k=clock.active(s)
    rows=tuple(bits(2*k) for _ in range(k))
    if planted:
        t=2*k//16
        e=dsd.weight_mask(2*k,t,kernel.bounded(comb(2*k,t),s,bits))
        y=dsd.syndrome(rows,e)
    else:
        y=bits(k)
    w=witness(s,rows,y,bits,wind)
    return w+(0,)*(36*s-len(w))
