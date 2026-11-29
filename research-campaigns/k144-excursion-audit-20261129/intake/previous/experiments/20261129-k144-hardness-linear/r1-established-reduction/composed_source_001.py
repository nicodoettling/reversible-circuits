"""Full-pointwise-sound lift of a promised class from two shorter-bulk options."""
from fractions import Fraction
from secrets import randbits

import composed_001 as joint
from conjugacy_001 import normal_class
from relative_001 import Relative
import structural_001 as kernel


def horizon(s,axis=False):
    m=36*s
    # In the fixed alphabet the R3 non-G duplicate rate differs by only 3/4;
    # the conservative common cap has slack for both shortening theorems.
    c=Fraction(1,4000)
    last=int((1+c/4)*m)
    cap=int((1-c/2)*m)
    return tuple(range(m,last+1,2)),cap


def bound(s,word,axis_source=None,c_factor=1):
    """True word -> disclosed canonical class. A missing graph cycle is never supplied."""
    space=Relative(s)
    if axis_source is None:
        k=max(2,c_factor*((s+1).bit_length()-1))
        table=joint.short_table(s,k,space.alphabet)
        residual=joint.erase(word,table,k)
    else:
        residual=axis_source.residual(word)
    return normal_class(space,space.value(residual))


def compile(s,next_class,bits=randbits,axis_source=None,c_factor=1):
    if s<15:
        raise ValueError("s>=15 required")
    space=Relative(s)
    clocks,cap=horizon(s,axis_source is not None)
    if axis_source is None:
        k=max(2,c_factor*((s+1).bit_length()-1))
        table=joint.short_table(s,k,space.alphabet)
    def count(n,prefix,name,allph=False):
        if axis_source is not None:
            source=axis_source.AxisStream(n,prefix=prefix,cap=cap,alphabet=space.alphabet)
        else:
            slots=tuple((a,) for a in prefix)+(space.alphabet,)*(n-len(prefix))
            source=joint.Residual(slots,table,k,cap)
        return joint.Geometric(space,source).count(name,allph)
    m=clocks[0]
    lam=18*s
    tries=2*lam*len(space.reps)*len(clocks)
    precision=2*lam+tries.bit_length()+1
    for _ in range(tries):
        name=next_class()
        num=count(m,(),name)
        if not num:
            continue
        top=clocks[-1]
        den=sum(count(j,(),name,True)*144**(top-j) for j in clocks)
        ratio=Fraction(num*144**(top-m),den)
        threshold=(ratio.numerator*(1<<precision)+ratio.denominator-1)//ratio.denominator
        if bits(precision)>=threshold:
            continue
        rank=kernel.bounded(num,s,bits)
        prefix=()
        for _ in range(m):
            for a in space.alphabet:
                n=count(m,prefix+(a,),name)
                if rank<n:
                    prefix+=(a,)
                    break
                rank-=n
            else:
                raise AssertionError("dishonored class/phase promise")
        return prefix
    return (0,)*m
