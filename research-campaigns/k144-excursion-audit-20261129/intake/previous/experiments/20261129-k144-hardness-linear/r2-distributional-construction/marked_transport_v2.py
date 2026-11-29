"""Exact fixed-tape inverse-I rejection using R3's common denominator."""
from functools import lru_cache
from math import lcm
from secrets import randbits
import marked_transport_v1 as old

@lru_cache(maxsize=None)
def envelope(m):
    upper=(m+1)**2
    denominator=1
    for j in range(2,upper+1):
        denominator=lcm(denominator,j)
    return denominator,(denominator-1).bit_length()


def decode(s,graph_source,bits=randbits):
    m,lam=36*s,18*s
    denominator,width=envelope(m)
    for _ in range(2*(m+1)**2*(2*lam+1)):
        rows,ends,mark=graph_source()
        weight=old.intersection(rows,ends)
        if not 1<=weight<=(m+1)**2:
            raise ValueError("invalid visit multiplicity")
        if bits(width)<denominator//weight:
            if ends==(0,0):
                return old.lit.euler_word(old.lit.canonical(0,rows[0]),s,bits)
            break
    return (0,)*m


def sample(s,permutation,bits=randbits):
    return decode(s,lambda:old.real_source(s,permutation,True,bits),bits)
