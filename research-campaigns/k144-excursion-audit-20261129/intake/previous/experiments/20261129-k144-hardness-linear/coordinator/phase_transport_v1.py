"""Finite source-phase transport for the based and cut-erased R2 bridge laws."""
from functools import lru_cache
from math import lcm
from secrets import randbits
import syllable_cyclic_v1 as cyclic
import generator_phase_v1 as section

am=cyclic.am


def inverse(y):
    return tuple((c,cyclic.inv(v)) for c,v in reversed(y))


def product(x,y):
    out=list(x)
    for c,v in y:
        if out and out[-1][0]==c:
            joined=cyclic.mul(out.pop()[1],v)
            if joined!=am.DZERO:
                out.append((c,joined))
        else:
            out.append((c,v))
    return tuple(out)


def extent(y):
    return sum(len(w) for _,v in y for w in v)


def rotations(y):
    if not y:
        return ((),)
    return tuple(sorted({y[i:]+y[:i] for i in range(len(y))}))


def reduced(y):
    return all(v!=am.DZERO for _,v in y) and all(a[0]!=b[0] for a,b in zip(y,y[1:]))


class SourceTransport:
    def __init__(self,lift,cyclic_name=True,hide_cut=True):
        self.lift,self.space,self.m=lift,lift.space,lift.m
        self.cyclic=cyclic_name
        self.hide_cut=hide_cut and cyclic_name
        self.short=cyclic.whole.relative.src.sections(self.space)
        self.common=1
        if self.hide_cut:
            for k in range(1,2*self.m*self.space.size+1):
                self.common=lcm(self.common,k)

    @lru_cache(maxsize=None)
    def shift(self,r):
        if r in self.short:
            w=self.short[r]
        else:
            w=tuple(a for j in self.space.reps[r] for a in section.generator_section(self.space.s,j))
        t,p=self.space.value(w)
        if p!=r:
            raise ArithmeticError("section has incorrect J phase")
        return t

    def send(self,y,bits=randbits):
        r=self.lift.kernel_phase(y)
        if self.cyclic:
            u=cyclic.pack(self.lift,y)
            if self.hide_cut:
                choices=cyclic.Frame(self.lift,u).orbit(u)
                u=choices[am.lit.choice(len(choices),36*self.space.s+3,bits)]
        else:
            u=y
        z=product(inverse(self.shift(r)),u)
        return min(rotations(z)) if self.hide_cut else z

    def alternatives(self,payload):
        candidates=rotations(payload) if self.hide_cut else (payload,)
        for z in candidates:
            if not reduced(z):
                continue
            for r in range(self.space.size):
                u=product(self.shift(r),z)
                if extent(u)>2*self.m:
                    continue
                if self.cyclic:
                    frame=cyclic.Frame(self.lift,u)
                    name=frame.pack(u)
                    orbit=frame.orbit(name) if self.hide_cut else (name,)
                    if u not in orbit:
                        continue
                    chart=cyclic.Cyclic(self.lift,name)
                    scale=self.common//len(orbit)
                else:
                    chart=u
                    scale=1
                yield r,chart,scale

    def count(self,chart,n,p):
        if self.cyclic:
            return chart.count(n,p)
        return self.lift.heat.counts((chart,p))[n]

    def decode(self,source,bits=randbits):
        m,geo=self.m,self.space
        d=len(geo.alphabet)
        lam=18*geo.s
        tries=(lam+1)*geo.size*(1+m//2)
        precision=2*lam+tries.bit_length()+3
        for _ in range(tries):
            items=list(self.alternatives(source()))
            rows=[]
            den=0
            for r,chart,scale in items:
                num=self.count(chart,m,r)
                if num:
                    rows.append((scale*num,(r,chart,num)))
                den+=scale*sum(d**(2*m-n)*self.count(chart,n,p)
                               for n in range(m,2*m+1,2) for p in range(geo.size))
            total=sum(x for x,_ in rows)
            if not total or bits(precision)*den>=(d**m*total<<precision):
                continue
            rank=am.lit.choice(total,2*lam+3,bits)
            (r,chart,num),_=cyclic.whole.Shells.choose(rank,rows)
            if self.cyclic:
                q=chart.state_at(m,r,am.lit.choice(num,2*lam+3,bits))
            else:
                q=(chart,r)
            return self.lift.heat.unrank(q,m,am.lit.choice(self.lift.heat.counts(q)[m],2*lam+3,bits))
        return (geo.alphabet[0],)*m


def sample(s,cyclic_name=True,hide_cut=True,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    geo=am.Geometry(s)
    lift=cyclic.whole.relative.Lift(geo,36*s)
    trans=SourceTransport(lift,cyclic_name,hide_cut)
    def source():
        word=cyclic.whole.relative.src.sample(s,True,True,bits)
        return trans.send(geo.value(word)[0],bits)
    return trans.decode(source,bits)
