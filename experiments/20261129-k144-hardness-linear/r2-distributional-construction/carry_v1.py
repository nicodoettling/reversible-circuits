"""Literal implementation of the rare motion, conjugate and one-point test."""
from secrets import randbits
import cosets_v2 as c

lit = c.literal


def base_word():
    middle = (("B",("A","B")), (("G","B"),"A"))
    h = lit.shear(0,0,1,middle)
    t = lit.shear(5,0,1,("B","A"))
    return lit.comm(h,t)


def witness(s):
    return (1<<s,1,1,1,1,1<<s)


def conjugator(k, mask):
    if not (k >= 0 and 0 <= mask < (1<<k)):
        raise ValueError("mask must have k bits")
    drive = (lit.ID[5,0,2,"B"],lit.ID[5,2,0,"I"])
    toggle = lit.shear(5,0,1,("B","A"))
    stages = [drive + (toggle if mask>>i & 1 else ()) for i in range(k)]
    return tuple(a for stage in reversed(stages) for a in stage)


def conjugate_word(k, mask):
    left = conjugator(k,mask)
    return left[::-1] + base_word() + left


def hidden_probe_test(s, maximum_probes, word, bits=randbits):
    if maximum_probes < 0:
        raise ValueError("maximum probe count must be nonnegative")
    k = (4*maximum_probes).bit_length()
    if k >= s or 88+12*k > len(word):
        raise ValueError("insufficient room for the stated lower bound")
    left = conjugator(k,bits(k))
    p = c.apply_point(s,left[::-1],witness(s))
    return c.apply_point(s,word,p) != p
