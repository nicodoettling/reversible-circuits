"""A latent-flux flat-network control, with a single shared batch measurement."""
from math import comb
from secrets import randbits
import clock_fiber_v1 as clock
import core_fiber_v1 as tree


def charge(s, bits):
    r, _, _ = clock.sizes(s)
    width = clock.weighted_rank(r+2, 18*s, bits)
    return bits(width)


def row(s, c, bits):
    r, k, columns = clock.sizes(s)
    if not 0 <= c < (1 << (r+1)):
        raise ValueError("charge outside the mixed clock family")
    n = 18*s
    free = 3*r-1
    matrix = tuple(bits(columns) for _ in range(k))
    weight = columns//16
    rank = clock.weighted_rank(comb(columns,weight),18*s,bits)
    error = clock.weight_word(columns,weight,rank)
    y = sum(((h & error).bit_count()%2)<<i for i,h in enumerate(matrix))
    common = y | (bits(r+1-k)<<k)
    hm = sum(h<<(i*columns) for i,h in enumerate(matrix))
    masks = (hm | (bits(free-k*columns)<<(k*columns)), bits(free))
    legs = []
    for mask in masks:
        z = clock.weighted_rank(3**(r-1),18*s,bits)
        leg = clock.half(clock.clock_path(r,z),common,mask)
        legs.append(leg + (0,)*(n-len(leg)))
    hrep = clock.half(clock.clock_path(r,0),c,0)
    face = clock.commutator(legs[0],hrep)
    return tuple(tree.reduce_word(w) for w in (*legs,face))


def real_batch(s,q,bits=randbits):
    if q < 1:
        raise ValueError("empty challenge")
    r,_,_ = clock.sizes(s)
    c = charge(s,bits)
    # Only the measurement bit is supplied. A random linear functional
    # of the independent displacement coordinates has this exact law.
    b = ((bits(r+1)&c).bit_count()%2) ^ int(bits(2)==0)
    return b,[row(s,c,bits) for _ in range(q)]


def lift(s,record,bits):
    x,y,_ = record
    a = tree.inflate(s,x,bits,length=18*s)
    b = tree.inflate(s,y,bits,length=18*s)
    return a+b[::-1]


def sample(s,bits=randbits):
    return lift(s,row(s,0,bits),bits)


def signed_test(s,observation,test,bits=randbits):
    b, records = observation
    decoded = [lift(s,record,bits) for record in records]
    local = [sample(s,bits) for _ in records]
    delta = int(test(decoded))-int(test(local))
    # Mean 1/2 + (-1)^b * delta/2.
    return int(bits(1)<(1+(1-2*b)*delta))
