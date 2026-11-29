"""One physical commuting polygon with a simultaneous six-axis row escape."""
from math import comb
from secrets import randbits
import three_row_001 as old
from relative_001 import Relative


def witness(s,rows,y,bits=randbits):
    origin=old.full.witness(s,rows,y,bits)
    if s<10000:
        return origin
    space=Relative(s)
    d=s//200
    sides=tuple(old.side(h,d) for h in range(6))
    order=sides+(sides[2],)+tuple(w[::-1] for w in reversed(sides))+(sides[2][::-1],)
    # Each independent segmentation inserts only true physical returns.
    pieces=[old.shield(origin)]
    for w in order:
        pieces.append(old.weather(s,w,True,bits))
    candidate=old.guarded(space,pieces)
    if len(candidate)%2:
        raise AssertionError("simultaneous six-axis shell must be even")
    return candidate if len(candidate)<=36*s else origin


def sample(s,bits=randbits,planted=True):
    _,k=old.full.clock.active(s)
    rows=tuple(bits(2*k) for _ in range(k))
    if planted:
        t=2*k//16
        e=old.dsd.weight_mask(2*k,t,old.kernel.bounded(comb(2*k,t),s,bits))
        y=old.dsd.syndrome(rows,e)
    else:
        y=bits(k)
    w=witness(s,rows,y,bits)
    return w+(0,)*(36*s-len(w))
