"""Program the heat observation on a phase-free cyclic source at native 36s."""
from functools import lru_cache
from math import comb,isqrt
from secrets import randbits

import phase_orbit_v1 as orbit
import phase_transport_v1 as wide
import cyclic_field_v1 as field

cyclic=wide.cyclic
am=cyclic.am


class NeutralTransport(wide.SourceTransport):
    def __init__(self,lift):
        super().__init__(lift,True,True)
        self.marks=orbit.Marks(orbit.ONE)
        self.clocks=tuple(range(self.m,self.m+self.m//16000+1,2))

    @lru_cache(maxsize=None)
    def shift(self,r):
        y=super().shift(r)
        if self.space.s<17 or not r:
            return y
        data=self.marks.read_y(self.space,y)
        repair=tuple(a for h in reversed(data) for a in self.marks.menu(h))
        z,p=self.space.value(repair)
        if p:
            raise ArithmeticError("neutral menu has nontrivial formal phase")
        return wide.product(z,y)

    def decode(self,source,bits=randbits):
        m,geo=self.m,self.space
        d=len(geo.alphabet)
        lam=18*geo.s
        tries=(lam+1)*geo.size*len(self.clocks)
        precision=2*lam+tries.bit_length()+3
        last=self.clocks[-1]
        for _ in range(tries):
            rows=[]
            den=0
            for r,chart,scale in self.alternatives(source()):
                num=chart.count(m,r)
                if num:
                    rows.append((scale*num,(r,chart,num)))
                den+=scale*sum(d**(last-n)*chart.count(n,p)
                               for n in self.clocks for p in range(geo.size))
            total=sum(w for w,_ in rows)
            if not total or bits(precision)*den>=(d**(last-m)*total<<precision):
                continue
            (r,chart,num),_=cyclic.whole.Shells.choose(am.lit.choice(total,2*lam+3,bits),rows)
            q=chart.state_at(m,r,am.lit.choice(num,2*lam+3,bits))
            return self.lift.heat.unrank(q,m,am.lit.choice(self.lift.heat.counts(q)[m],2*lam+3,bits))
        return (geo.alphabet[0],)*m

    def degree(self):
        if self.space.s<17:
            return 0
        G=max(len(self.marks.menu(h)) for h in range(6))
        L=sum(2*len(w)+G+5 for w in self.space.reps)
        bound=min((self.m-5)//(29700*G),self.m//((1<<60)*L*144**L))
        return 1<<(bound.bit_length()-1) if bound>=2 else 0

    def observe(self,n,z):
        if not n:
            return ()
        # z can have a nonreduced seam; each listed copy homomorphism remains valid.
        f=field.native_field.Field(n)
        tokens=self.marks.read_y(self.space,z)
        return field.coefficients(f,f.word_left(tokens,field.IDENTITY))

    def encode(self,n,H,z,bits=randbits):
        if not n:
            raw=()
        else:
            a,b=field.encode(n,H,z,bits)
            f=field.native_field.Field(n)
            tokens=f.navigate(field.native_field.companion(a,b))
            raw=tuple(a for h in tokens for a in self.marks.menu(h))
        if len(raw)%2:
            raw+=am.owner.short_menu()[0]
        if len(raw)>self.m:
            raise ArithmeticError("field navigation exceeded budget")
        raw+=(0,)*(self.m-len(raw))
        y,p=self.space.value(raw)
        if p:
            raise ArithmeticError("field source must have phase zero")
        return self.send(y,bits)


def sample(s,planted=True,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    geo=am.Geometry(s)
    decoder=NeutralTransport(cyclic.whole.relative.Lift(geo,36*s))
    n=decoder.degree()
    k=isqrt((2*n)//3)
    def source():
        H=tuple(bits(2*k) for _ in range(k))
        if planted and k:
            t=(2*k)//16
            e=field.src.dsd.weight_mask(2*k,t,am.lit.choice(comb(2*k,t),36*s+3,bits))
            z=field.src.dsd.syndrome(H,e)
        else:
            z=bits(k)
        return decoder.encode(n,H,z,bits)
    return decoder.decode(source,bits)
