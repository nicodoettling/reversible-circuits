"""Linear native allocation across all dyadic physical mask ranks."""
from math import isqrt
from secrets import randbits
import wide_source_v1 as wide

rel,am,src=wide.rel,wide.am,wide.src


def levels(s,C=256):
    if s<1 or C<1:
        raise ValueError("positive dimension and allocation denominator required")
    r=1
    result=[]
    while C*r*r<=s:
        result.append((r.bit_length()-1,s//(C*r*r)))
        r*=2
    return tuple(result)


def glyph(k,z,negative=False):
    w=wide.guard(k,z)
    return w[::-1] if negative else w


def bulk(s,bits=randbits,C=256):
    return tuple(a for k,count in levels(s,C) for _ in range(count)
                 for a in glyph(k,bits(1<<k),bool(bits(1))))


def bulk_length(s,C=256):
    return sum(count*(2*(104*(1<<k)-16)+10) for k,count in levels(s,C))


class Source(wide.Source):
    def __init__(self,s,space):
        super().__init__(s,space)
        self.reserve+=self.gl+bulk_length(s)
        self.t=src.parameter(s,self.reserve)

    def from_rows(self,rows,bits=randbits):
        if not self.t:
            return src.from_rows(self.s,0,())
        start=glyph(self.k,bits(1<<self.k),bool(bits(1)))
        finish=glyph(self.k,bits(1<<self.k),bool(bits(1)))
        scatter=bulk(self.s,bits)
        middle=tuple(a for _ in range(self.slots)
                     for a in self.menu[am.lit.choice(len(self.menu),self.safety,bits)])
        keys=tuple(self.routes)
        l=keys[am.lit.choice(len(keys),self.safety,bits)]
        tail=self.routes[l]
        mids=self.marks(self.space.value(middle))
        ends=self.marks(self.space.value(tail))
        correction=src.multiply(src.multiply(src.image_rows(self.t,mids[::-1]),rows),
                                src.image_rows(self.t,ends[::-1]))
        import matrix_section_001 as matrices
        nav=tuple(a for h in matrices.navigate(self.t,correction) for a in src.rel(h))
        w=start+scatter+middle+nav+tail+finish
        if len(w)%2:
            w+=am.owner.short_menu()[0]
        if len(w)>36*self.s:
            raise ArithmeticError("multiscale schedule exceeds m")
        return w+(0,)*(36*self.s-len(w))


def sample(s,planted=True,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    space=am.Geometry(s)
    source=Source(s,space)
    lifting=rel.Lift(space,36*s)
    return lifting.decode(lambda:space.value(source.draw(planted,bits))[0],bits)
