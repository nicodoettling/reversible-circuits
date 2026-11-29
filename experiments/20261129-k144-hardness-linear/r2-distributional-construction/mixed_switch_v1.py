"""Mixed-endpoint two-cell slots and an endpoint-preserving challenge map."""
from math import isqrt,prod
from secrets import randbits
import carry_v1
import multiplicity_v1

V=carry_v1.base_word()
Z=(0,)*88
HALVES=(Z,V)
PAIRS={a+b:(i,j) for i,a in enumerate(HALVES) for j,b in enumerate(HALVES)}


def one_positions(word):
    sites=[]
    for pos in range(0,len(word)-175,176):
        q=PAIRS.get(tuple(word[pos:pos+176]))
        if q is not None and q[0]!=q[1]:
            sites.append(pos)
    return sites


def program(word,payload):
    sites=one_positions(word)
    if len(sites)<len(payload):
        return tuple(word)
    result=list(word)
    for pos,bit in zip(sites,payload):
        if bit not in (0,1):
            raise ValueError("programming bits must be binary")
        result[pos:pos+176]=HALVES[bit]+HALVES[bit^1]
    return tuple(result)


def row_seed(a,seed):
    t=max(5,isqrt(a))
    L=2*t
    radix=prod(t-i for i in range(5))
    data=seed%(radix**L)
    rows=[]
    for _ in range(L):
        data,one=divmod(data,radix)
        pool=list(range(t))
        row=[]
        for i in range(5):
            one,pick=divmod(one,len(pool))
            row.append(pool.pop(pick))
        rows.append(tuple(row))
    return tuple(rows)


def word_bits(value,width):
    return tuple((value>>i)&1 for i in range(width))


def payload(s,perm,real,bits=randbits):
    a=max(5,isqrt(s))
    t=max(5,isqrt(a))
    L=2*t
    Hwidth=(prod(t-i for i in range(5))**L-1).bit_length()+a
    seed=bits(Hwidth)
    rows=row_seed(a,seed)
    x,r,z=bits(a),bits(a),bits(t)
    y=[]
    for row in rows:
        h=(x&r).bit_count()%2
        y.append(h^multiplicity_v1.row_value(row,z) if real else bits(1))
        x=perm(a,x)
        if not 0<=x<1<<a:
            raise ValueError("permutation image outside declared width")
    return word_bits(seed,Hwidth)+word_bits(x,a)+word_bits(r,a)+tuple(y)


def carrier(s,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    m=36*s
    n=m//176
    charges=bits(n-1) if n else 0
    if n:
        charges |= (charges.bit_count()%2) << (n-1)
    orientation=bits(n)
    w=[]
    for i in range(n):
        a=orientation>>i & 1
        b=a^(charges>>i & 1)
        w.extend(HALVES[a]+HALVES[b])
    return tuple(w)+(0,)*(m-len(w))


def sample(s,permutation,real=True,bits=randbits):
    word=carrier(s,bits)
    return program(word,payload(s,permutation,real,bits))
