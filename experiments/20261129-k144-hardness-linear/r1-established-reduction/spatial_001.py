"""A macroscopic crossed rectangle and bounded recognizing algorithm on X."""
from secrets import randbits

from conjugacy_001 import cyclic_reps
import mixed_voltage_001 as mixed
import product_section_001 as product
from relative_001 import Relative
from quotient_001 import prior
import structural_001 as kernel


def opposite_axis_word():
    return (kernel.INDEX[2,0,1,"B"],kernel.INDEX[2,1,2,"B"])


def rank_rectangle(rank):
    z=prior.crossing_prefix(rank)
    b=opposite_axis_word()
    return z+b+z[::-1]+b[::-1]


def guard(h):
    return kernel.menu_b(h,0,2)*2


def unpad(w):
    end=len(w)
    while end>=2 and w[end-2:end]==(0,0):
        end-=2
    return w[:end]


def extend(space,prefix,rank):
    rect=rank_rectangle(rank)
    old=space.value(prefix)[0]
    new=space.value(rect)[0]
    if not new:
        raise AssertionError("promised nonlinear rectangle collapsed")
    def axis(edge):
        return space.edges[edge[1]]//24
    left=next(h for h in range(6) if h!=axis(new[0]) and (not old or h!=axis(old[-1])))
    right=next(h for h in range(6) if h!=axis(new[-1]) and h!=(axis(old[0]) if old else left))
    return prefix+guard(left)+rect+guard(right)


def from_challenge(s,h,y,bits=randbits):
    raw=unpad(mixed.from_challenge(s,h,y,bits))
    if s<17:
        return raw+(0,)*(36*s-len(raw))
    space=Relative(s)
    w=extend(space,raw,max(1,s//16))
    if len(w)>36*s or len(w)%2:
        raise AssertionError("macroscopic rectangle budget mismatch")
    return w+(0,)*(36*s-len(w))


def in_ball(space,stack,radius):
    """Check all vertices of this rooted geometric stack within a real X-ball."""
    if radius<0:
        raise ValueError("negative radius")
    reps=[()]
    layer=[()]
    digits=tuple(t for t in space.tops if t is not None)
    def locate(w):
        for k,g in enumerate(reps):
            p=space.find(g[::-1]+w)
            if p is not None:
                return k,p
        return None
    for _ in range(radius):
        future=[]
        for g in layer:
            for t,r in digits:
                candidate=g+space.reps[t]+(space.edges[r],)
                if locate(candidate) is None:
                    future.append(candidate)
                    reps.append(candidate)
        layer=future
    pos,p=0,0
    for t,r in stack:
        candidate=reps[pos]+space.reps[space.mul[p][t]]+(space.edges[r],)
        result=locate(candidate)
        if result is None:
            return False
        pos,p=result
    return True


def bounded_diameter(space,q,radius):
    return all(in_ball(space,rep[0],radius) for rep in cyclic_reps(space,q))
