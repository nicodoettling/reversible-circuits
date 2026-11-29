"""An actual DSD payload in the similarity-class projection of a genuine cyclic core."""
from math import comb,isqrt
from pathlib import Path
from secrets import randbits
import sys

import relative_amalgam_v1 as rel
import field_section_001 as native_field
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"coordinator"))
import syllable_cyclic_v1 as cyclic

am,src=rel.am,rel.src
IDENTITY=((1,0,0),(0,1,0),(0,0,1))


def degree_from_length(s,length):
    if s<15 or length<1:
        raise ValueError("bad physical dimension or menu length")
    bound=min((36*s-5)//(5*29700),(36*s)//((1<<60)*length*144**length))
    return 1<<(bound.bit_length()-1) if bound>=2 else 0


def degree(s,space):
    return degree_from_length(s,sum(2*len(r)+10 for r in space.reps))


def coefficients(field,rows):
    a=rows[0][0]^rows[1][1]^rows[2][2]
    b=0
    for i,j in ((0,1),(0,2),(1,2)):
        b^=field.mul(rows[i][i],rows[j][j])^field.mul(rows[i][j],rows[j][i])
    return a,b


def encode(n,H,y,bits=randbits):
    k=isqrt((2*n)//3)
    if len(H)!=k or any(not 0<=r<1<<(2*k) for r in H) or not 0<=y<1<<k:
        raise ValueError("invalid fixed-weight syndrome transcript")
    value=y
    for row in reversed(H):
        value=(value<<(2*k))|row
    used=2*k*k+k
    value|=bits(2*n-used)<<used
    return value&((1<<n)-1),value>>n


def decode(n,pair):
    k=isqrt((2*n)//3)
    value=pair[0]|(pair[1]<<n)
    H=[]
    for _ in range(k):
        H.append(value&((1<<(2*k))-1))
        value>>=2*k
    return tuple(H),value&((1<<k)-1)


def literal(s,space,pair):
    n=degree(s,space)
    if not n:
        # Trivial finite branch still uses a genuine mixed native loop; its
        # corrected phase erases to e, as every B-bearing header loses a B factor.
        w=am.lit.batched(0,0,1)
    else:
        field=native_field.Field(n)
        marks=field.navigate(native_field.companion(*pair))
        w=tuple(a for h in marks for a in src.rel(h))
        if len(w)%2:
            w+=am.owner.short_menu()[0]
    if len(w)>36*s:
        raise ArithmeticError("field section exceeds native length")
    return w+(0,)*(36*s-len(w))


def observed(s,space,lift,core):
    n=degree(s,space)
    if lift.kernel_phase(core)!=0:
        return None
    if not n:
        return ()
    marks=src.observable(space)((core,0))
    field=native_field.Field(n)
    return coefficients(field,field.word_left(marks,IDENTITY))


def challenge(s,space,lift,H,y,bits=randbits):
    n=degree(s,space)
    pair=encode(n,H,y,bits) if n else ()
    w=literal(s,space,pair)
    core=cyclic.pack(lift,space.value(w)[0])
    return core


def sample(s,planted=True,bits=randbits):
    """Strict full-word sampler; assumption theorem covers only its input projection."""
    if s<15:
        raise ValueError("s must be at least 15")
    space=am.Geometry(s)
    lift=rel.Lift(space,36*s)
    n=degree(s,space)
    k=isqrt((2*n)//3)
    def source():
        H=tuple(bits(2*k) for _ in range(k))
        if planted and k:
            r=(2*k)//16
            e=src.dsd.weight_mask(2*k,r,src.kernel.bounded(comb(2*k,r),s,bits))
            y=src.dsd.syndrome(H,e)
        else:
            y=bits(k)
        return challenge(s,space,lift,H,y,bits)
    return cyclic.compile_from_cyclic(lift,source,bits)
