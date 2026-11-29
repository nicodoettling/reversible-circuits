"""True-loop geometry sources and the capped geometry-to-literal transducer."""
from secrets import randbits

import matrix_section_001 as matrix
from relative_001 import Relative, Decoder
import structural_001 as kernel


def triangle_geometry(space,compressed_marks,random_frame=False,bits=randbits):
    """Each mark uses an actual triangle on its own physical axis."""
    state=((),0)
    for a in compressed_marks:
        if not 0<=a<6:
            raise ValueError("invalid compressed mark")
        phase=kernel.bounded(len(space.reps),space.s,bits) if random_frame else 0
        frame=space.reps[phase]
        loop=frame+kernel.menu_b(a,0,2)+frame[::-1]
        for literal in loop:
            state=space.append(state,literal)
    return state[0]


def sample_from_geometry(space,dec,source,m=None,bits=randbits):
    m=36*space.s if m is None else m
    if m<0 or m%2:
        raise ValueError("even target required")
    panel=space.panel()
    lam=18*space.s
    tries=lam*len(space.reps)*(m//2+1)
    precision=2*lam+(tries+1).bit_length()
    scale=1<<precision
    for _ in range(tries):
        stack=source()
        u,v,q=dec.geometry_ratio(stack,m,panel)
        if not u or not v:
            continue
        if bits(precision)>=(u*scale+v-1)//v:
            continue
        count=dec.count(m,q)
        width=(count-1).bit_length()
        for _ in range(lam):
            rank=bits(width)
            if rank<count:
                return dec.unrank(m,q,rank)
        return dec.unrank(m,q,0)
    return (space.alphabet[0],)*m
