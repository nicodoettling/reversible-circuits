"""Constructive O(t^2) navigation of the five-mark GL(3t,2) factor."""
from functools import lru_cache
from math import isqrt
from secrets import randbits

import structural_001 as kernel
import syndrome_001 as dsd

ROOTS=kernel.ROOTS
CYCLE=((0,1),(1,2),(2,0))
MARKS=tuple((i,j,"I") for i,j in CYCLE)+((0,1,"A"),(0,1,"B"))


def comm(a,b):
    return a+b+a[::-1]+b[::-1]


def iconstant(i,j):
    if (i,j) in CYCLE:
        return (CYCLE.index((i,j)),)
    k=3-i-j
    return comm((CYCLE.index((i,k)),),(CYCLE.index((k,j)),))


@lru_cache(maxsize=None)
def compressed(i,j,c):
    if c=="I":
        return iconstant(i,j)
    target=(i,j,3-i-j)
    where=[0,1,2]
    p=()
    for h,b in enumerate(target):
        a=where[h]
        if a!=b:
            swap=iconstant(a,b)+iconstant(b,a)+iconstant(a,b)
            p=swap+p
            where=[b if v==a else a if v==b else v for v in where]
    assert tuple(where)==target
    return p+(3 if c=="A" else 4,)+p[::-1]


def cyclic(i,j,mask):
    w=dsd.sweep(0,i,j,mask)
    marks=[]
    for a in w:
        x,y=ROOTS[a//4]
        marks.extend(compressed(x,y,"IABG"[a%4]))
    return tuple(marks)


def rank_one(t,i,j,w,col):
    """Return off-block I+(w e_col^T)_(i,j)."""
    if not w:
        return ()
    if not 0<=w<1<<t or not 0<=col<t or i==j:
        raise ValueError("invalid rank-one entry")
    k=3-i-j
    f=sum(((w>>((1-power)%t))&1)<<power for power in range(t))
    ab=comm(compressed(k,i,"A"),cyclic(i,j,1<<col))
    return comm(cyclic(i,k,f),ab)


def star(t,column,targets):
    """The column vector targets must exclude its own pivot."""
    if targets>>column&1:
        raise ValueError("pivot changed itself")
    block,sub=divmod(column,t)
    out=[]
    for i in range(3):
        w=(targets>>(i*t))&((1<<t)-1)
        if not w:
            continue
        if i!=block:
            out.extend(rank_one(t,i,block,w,sub))
            continue
        scratch=(i+1)%3
        left=rank_one(t,i,scratch,w,0)
        right=rank_one(t,scratch,i,1,sub)
        out.extend(comm(left,right))
    return tuple(out)


def navigate(t,rows):
    """Return marks whose rightmost-first matrix is the supplied invertible matrix."""
    if t<2:
        raise ValueError("t must be at least two")
    n=3*t
    data=list(rows)
    if len(data)!=n or any(type(v)!=int or not 0<=v<1<<n for v in data):
        raise ValueError("bad binary matrix")
    answer=[]
    for i in range(n):
        if not (data[i]>>i)&1:
            j=next((j for j in range(i+1,n) if (data[j]>>i)&1),None)
            if j is None:
                raise ValueError("matrix is singular")
            first=star(t,i,1<<j)
            second=star(t,j,1<<i)
            answer.extend(first+second+first)
            data[i],data[j]=data[j],data[i]
        targets=0
        for row in range(n):
            if row!=i and (data[row]>>i)&1:
                targets|=1<<row
                data[row]^=data[i]
        answer.extend(star(t,i,targets))
    assert data==[1<<i for i in range(n)]
    return tuple(answer)


def image(t,word,point):
    mask=(1<<t)-1
    for index in reversed(word):
        if index==5:
            continue
        i,j,c=MARKS[index]
        v=(point>>(j*t))&mask
        if c=="A":
            v=(v&1)<<1
        elif c=="B":
            v=(v>>1)|((v&1)<<(t-1))
        point^=v<<(i*t)
    return point


def physical(axis,marks):
    return tuple(a for x in marks for a in kernel.menu_b(axis,*ROOTS[x]))


def independent(basis,value):
    while value:
        pivot=value.bit_length()-1
        if pivot not in basis:
            basis[pivot]=value
            return True
        value^=basis[pivot]
    return False


def programmed(t,mat,y,security,bits=randbits):
    """Invertible 3t-bit matrices with supplied k by (2k+1) top-left entries."""
    k=len(mat)
    if k<1 or 3*k+1>3*t or not 0<=y<1<<k or any(not 0<=row<1<<(2*k) for row in mat):
        raise ValueError("bad payload")
    n=3*t
    count=2*k+1
    cols=[]
    for j in range(count):
        fixed=(y if j==2*k else sum(((row>>j)&1)<<i for i,row in enumerate(mat)))
        cols.append(fixed|(bits(n-k)<<k))
    basis={}
    if not all(independent(basis,col) for col in cols):
        cols=[(col&((1<<k)-1))|(1<<(k+j)) for j,col in enumerate(cols)]
        basis={}
        assert all(independent(basis,col) for col in cols)
    for j in range(count,n):
        for _ in range(security):
            v=bits(n)
            if independent(basis,v):
                break
        else:
            v=next(1<<a for a in range(n) if a not in basis)
            assert independent(basis,v)
        cols.append(v)
    return tuple(sum(((c>>i)&1)<<j for j,c in enumerate(cols)) for i in range(n))


def target_size(s):
    if type(s)!=int or s<15:
        raise ValueError("s must be at least fifteen")
    t=isqrt(s)>>100
    return t if t>=15 else 0


def supplied(s,matrices):
    t=target_size(s)
    if not t:
        if matrices:
            raise ValueError("projection is trivial in this range")
        return (0,)*(36*s)
    if len(matrices)!=6:
        raise ValueError("six supplied matrices required")
    w=tuple(a for h,mat in enumerate(matrices) for a in physical(h,navigate(t,mat)))
    if len(w)%2:
        w+=kernel.i_neutral()
    if len(w)>36*s:
        raise AssertionError("projection section exceeded literal budget")
    return w+(0,)*(36*s-len(w))
