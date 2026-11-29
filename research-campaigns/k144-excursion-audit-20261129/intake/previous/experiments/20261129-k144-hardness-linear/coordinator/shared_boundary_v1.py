"""A shared-boundary challenge map and a refuted true-endpoint control."""
from math import comb, isqrt
from secrets import randbits

import clock_fiber_v1 as clock
import core_fiber_v1 as tree


def open_control(s, boundary, bits=randbits):
    if s < 15 or boundary not in (0, 1):
        raise ValueError("expected s>=15 and a binary boundary")
    radius = (36*s-4)//496
    free = 3*radius - 1
    k = isqrt(free//2)
    width = 2*k
    matrix = tuple(bits(width) for _ in range(k))
    weight = width//16
    error = clock.weight_word(width, weight,
        clock.weighted_rank(comb(width, weight), 18*s, bits))
    syndrome = sum(((row & error).bit_count()%2) << i
                   for i, row in enumerate(matrix))
    endpoint = syndrome | (bits(radius+1-k) << k)
    packed = sum(row << (width*i) for i, row in enumerate(matrix))
    masks = (packed | (bits(free-width*k) << (width*k)), bits(free))
    halves = []
    for mask in masks:
        rank = clock.weighted_rank(3**(radius-1), 18*s, bits)
        halves.append(clock.half(clock.clock_path(radius, rank), endpoint, mask))
    u, v = clock.INDEX[0,0,1,"I"], clock.INDEX[0,1,2,"I"]
    suffix = (u,v,u,v) if boundary else (0,)*4
    word = halves[0] + halves[1][::-1] + (0,)*(36*s-496*radius-4) + suffix
    return tree.reduce_word(word)


def sample(s, bits=randbits):
    return tree.inflate(s, open_control(s, 0, bits), bits)


def real_batch(s, q, bits=randbits):
    if q < 1:
        raise ValueError("a batch needs at least one path")
    boundary = bits(1)
    sensor = boundary ^ int(bits(2) == 0)
    return sensor, [open_control(s, boundary, bits) for _ in range(q)]


def signed_test(s, observation, test, bits=randbits):
    sensor, cores = observation
    local = [sample(s, bits) for _ in cores]
    decoded = [tree.inflate(s, core, bits) for core in cores]
    difference = int(test(decoded))-int(test(local))
    # Return a Bernoulli bit of mean 1/2+(3/4 or -1/4)*difference/2.
    threshold = 4 + (3 if sensor == 0 else -1)*difference
    return int(bits(3) < threshold)
