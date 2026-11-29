#!/usr/bin/env python3
"""F2: F1 initialization followed by nonlocal exact pair heat bath.
One substantive follow-up to rejected F1. Security/mixing remain unresolved.
"""
from __future__ import annotations
import random
import candidate_v1 as f1


def span(vectors):
    out = [0]
    for v in vectors:
        if v not in out:
            out += [x ^ v for x in out]
    return out


def rank(a):
    return len(f1.rref(a,len(a))[1])


def label_from_matrix(a):
    d=len(a)
    difference=tuple(row^(1<<i) for i,row in enumerate(a))
    nonzero=[row for row in difference if row]
    if not nonzero or any(row!=nonzero[0] for row in nonzero):
        return None
    c=nonzero[0]
    u=sum(bool(row)<<i for i,row in enumerate(difference))
    if f1.parity(u&c):
        return None
    return u,c


def pair_fiber_description(h):
    """Return a succinct exact description. No large group/fiber enumeration."""
    d=len(h)
    difference=tuple(row^(1<<i) for i,row in enumerate(h))
    r=rank(difference)
    if r==0:
        return 'identity',None
    if r==1:
        label=label_from_matrix(h)
        if label is None:
            raise ValueError('noninvertible input')
        return 'transvection',label
    if r>2:
        return 'empty',[]
    _,pivots=f1.rref(difference,d)
    row_basis=f1.rref(difference,d)[0][:2]
    columns=[sum(((difference[i]>>j)&1)<<i for i in range(d)) for j in range(d)]
    col_basis=[]
    for col in columns:
        if col not in span(col_basis):
            col_basis.append(col)
    out=[]
    for u in span(col_basis)[1:]:
        for c in span(row_basis)[1:]:
            if not f1.parity(u&c):
                a=(u,c)
                b=label_from_matrix(f1.multiply(f1.gate(a,d),h))
                if b is not None:
                    out.append((a,b))
    return 'rank_two',out


def nonzero_perp(v,d,rng,cap=None):
    pivot=(v&-v).bit_length()-1
    z=1+f1.randbelow((1<<(d-1))-1,rng,cap)
    c=(z&((1<<pivot)-1))|((z>>pivot)<<(pivot+1))
    return c|(f1.parity(c&v)<<pivot)


def refresh_pair(a,b,d,rng,cap=None):
    h=f1.multiply(f1.gate(a,d),f1.gate(b,d))
    kind,data=pair_fiber_description(h)
    if kind=='identity':
        t=f1.symbol(d,rng,cap)
        return t,t
    if kind=='transvection':
        w,f=data
        if d==2:
            raise AssertionError('transvection not a GL2 two-step endpoint')
        wing=rng.getrandbits(1)
        trial=0
        while cap is None or trial<cap:
            trial+=1
            x=nonzero_perp(w if wing==0 else f,d,rng,cap)
            if x!=(f if wing==0 else w):
                return ((w,x),(w,x^f)) if wing==0 else ((x,f),(x^w,f))
        raise f1.RandomnessExhausted
    if kind=='rank_two' and data:
        return data[f1.randbelow(len(data),rng,cap)]
    raise AssertionError('input pair missing from computed fiber')


def conjugate_by_gate(a,b):
    """b*a*b in exact transvection labels."""
    u,c=a
    v,e=b
    return u^(v if f1.parity(e&u) else 0),c^(e if f1.parity(c&v) else 0)


def transport(word,i,j):
    out=list(word)
    for k in range(j-1,i,-1):
        a,b=out[k],out[k+1]
        out[k],out[k+1]=b,conjugate_by_gate(a,b)
    return out


def inverse_transport(word,i,j):
    out=list(word)
    for k in range(i+1,j):
        a,b=out[k],out[k+1]
        out[k],out[k+1]=conjugate_by_gate(b,a),a
    return out


def step(word,d,rng,cap=None):
    """Lazy kernel: 1/2 hold, else uniform unordered positions + exact refresh."""
    m=len(word)
    if m<2 or rng.getrandbits(1)==0:
        return list(word)
    i=f1.randbelow(m,rng,cap)
    j=f1.randbelow(m-1,rng,cap)
    if j>=i:
        j+=1
    i,j=sorted((i,j))
    out=transport(word,i,j)
    out[i],out[i+1]=refresh_pair(out[i],out[i+1],d,rng,cap)
    return inverse_transport(out,i,j)


def sample(d,m,rng=None,strict=False,steps=None):
    """Frozen F2 schedule T=d²m². 'steps' is diagnostic-only override."""
    rng=rng or random.SystemRandom()
    word=f1.sample(d,m,rng,strict)
    cap=d*d if strict else None
    count=d*d*m*m if steps is None else steps
    for _ in range(count):
        try:
            word=step(word,d,rng,cap)
        except f1.RandomnessExhausted:
            # Retaining the current valid word gives exact functionality.
            return word
    return word
