"""Inject binary challenge coordinates in dispersed genuine square colors."""
from math import comb, isqrt
from secrets import randbits

import clock_fiber_v1 as clock
import shared_boundary_v1 as control


def rows(s):
    if s < 15:
        raise ValueError("s outside M1")
    return max(1, isqrt(18*s//288))


def program(s, word, matrix, syndrome):
    k = rows(s)
    if len(word) != 36*s or len(matrix) != k or not 0 <= syndrome < (1<<k):
        raise ValueError("wrong schedule or challenge shape")
    if any(not 0 <= row < 1<<(2*k) for row in matrix):
        raise ValueError("wrong matrix width")
    payload = sum(row << (2*k*i) for i,row in enumerate(matrix))
    payload |= syndrome << (2*k*k)
    width = 2*k*k+k
    cells = [i for i in range(0,len(word),2) if word[i] == word[i+1]]
    if len(cells) < (width+3)//4:
        return tuple(word)
    changed = list(word)
    for offset, i in enumerate(cells[:(width+3)//4]):
        mask = (1 << min(4, width-4*offset))-1
        color = (word[i] & ~mask) | ((payload >> (4*offset)) & mask)
        changed[i] = changed[i+1] = color
    return tuple(changed)


def sample(s, planted=True, bits=randbits):
    word = control.sample(s,bits)
    k = rows(s)
    matrix = tuple(bits(2*k) for _ in range(k))
    if planted:
        weight = (2*k)//16
        rank = clock.weighted_rank(comb(2*k,weight), 18*s, bits)
        error = clock.weight_word(2*k,weight,rank)
        syndrome = sum(((row & error).bit_count()%2) << i for i,row in enumerate(matrix))
    else:
        syndrome = bits(k)
    return program(s,word,matrix,syndrome)
