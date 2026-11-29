"""Hardcore-orbit hidden multiplicity and its exact mixed literal frame."""
from math import isqrt
from secrets import randbits
import currents_v1 as lit


def row_value(row, z):
    a,b,c,d,e = (z >> i & 1 for i in row)
    return a ^ b ^ c ^ (d & e)


def draw_rows(s, bits=randbits):
    t = max(5,isqrt(s))
    safety = 18*s + (10*t).bit_length() + 2
    rows = []
    for _ in range(2*t):
        pool = list(range(t))
        row = tuple(pool.pop(lit.choice(len(pool),safety,bits)) for j in range(5))
        rows.append(row)
    return tuple(rows)


def transcript(s, permutation, real=True, bits=randbits):
    if s < 15:
        raise ValueError("s must be at least 15")
    t = max(5,isqrt(s))
    rows = draw_rows(s,bits)
    x,r,z = bits(s),bits(s),bits(t)
    output = []
    for row in rows:
        output.append(((x&r).bit_count()%2 ^ row_value(row,z)) if real else bits(1))
        x = permutation(s,x)
        if not 0 <= x < 1<<s:
            raise ValueError("permutation image outside declared domain")
    return rows,x,r,tuple(output)


def fields(s,data):
    t=max(5,isqrt(s))
    rows,tail,r,out=data
    if not (len(rows)==len(out)==2*t and 0<=tail<1<<s and 0<=r<1<<s):
        raise ValueError("wrong transcript dimensions")
    for row in rows:
        if len(row)!=5 or len(set(row))!=5 or any(i<0 or i>=t for i in row):
            raise ValueError("illegal five-variable row")
        for i in row:
            yield i,(t-1).bit_length()
    yield tail,s
    yield r,s
    for bit in out:
        if bit not in (0,1):
            raise ValueError("nonbinary output")
        yield bit,1


def frame(s,data):
    bits=[]
    for value,width in fields(s,data):
        bits.extend((value>>i)&1 for i in range(width))
    header=lit.batched(0,0,1)
    w=list(header)
    for i in range(0,len(bits),7):
        tag=sum(b<<j for j,b in enumerate(bits[i:i+7]))
        w.extend((tag,tag))
    if len(w)>36*s:
        raise ValueError("frame does not fit")
    return tuple(w)+(0,)*(36*s-len(w))


def decode(s,w):
    if len(w)!=36*s or w[:174]!=lit.batched(0,0,1):
        raise ValueError("invalid frame")
    t=max(5,isqrt(s))
    width=(t-1).bit_length()
    nbits=10*t*width+2*s+2*t
    ndigits=(nbits+6)//7
    tags=w[174:174+2*ndigits:2]
    if tuple(tags)!=w[175:174+2*ndigits:2] or any(not 0<=v<128 for v in tags):
        raise ValueError("invalid paired symbol")
    if any(w[174+2*ndigits:]):
        raise ValueError("invalid suffix")
    stream=[(tag>>i)&1 for tag in tags for i in range(7)]
    if any(stream[nbits:]):
        raise ValueError("nonzero digit padding")
    index=0
    def take(length):
        nonlocal index
        value=sum(b<<i for i,b in enumerate(stream[index:index+length]))
        index+=length
        return value
    rows=tuple(tuple(take(width) for j in range(5)) for i in range(2*t))
    answer=(rows,take(s),take(s),tuple(take(1) for i in range(2*t)))
    tuple(fields(s,answer))
    return answer


def independent_set_instance(vertices, edges):
    """R3's smaller positive-support exact counting reduction."""
    if not edges or any(not (0<=v<w<vertices) for v,w in edges):
        raise ValueError("supply a nonempty ordered simple edge set")
    t=max(5,vertices+3,(len(edges)+1)//2)
    rows=[(vertices,vertices+1,vertices+2,v,w) for v,w in edges]
    rows.extend([rows[0]]*(2*t-len(rows)))
    return t*t,(tuple(rows),0,0,(0,)*(2*t))


def sample(s,permutation,bits=randbits):
    return frame(s,transcript(s,permutation,True,bits))
