"""Positive split-midpoint ranks for the cyclic relative-amalgam statistic."""
from functools import lru_cache
from secrets import randbits
import syllable_excursion_v1 as whole

am=whole.am


def inv(x):
    return tuple(am.hx.canonical(w[::-1]) for w in x)


def mul(x,y):
    return tuple(am.hx.canonical(a+b) for a,b in zip(x,y))


class Frame(whole.Shells):
    def __init__(self,lift,y):
        self.geo=lift.space
        self.phase=lift.kernel_phase(y)

    def forward(self,c,x):
        return self.back(c,inv(x))

    def orbit(self,y):
        if not y:
            return ((),)
        seen=set()
        while y not in seen:
            seen.add(y)
            y=y[1:]+(self.forward(*y[0]),)
        return tuple(sorted(seen))

    def pack(self,y):
        y=self.peel(y)
        if len(y)>=2 and self.back_color(y[0][0])==y[-1][0]:
            c,v=self.forward(*y[0])
            joined=mul(y[-1][1],v)
            if joined==am.DZERO:
                raise ArithmeticError("unremoved complete shell")
            y=y[1:-1]+((c,joined),)
        return self.orbit(y)[0]


def pack(lift,y):
    return Frame(lift,y).pack(y)


class Split(whole.Shells):
    def __init__(self,direct,c,d):
        # The direct chart already installed the common factor/phase series.
        self.__dict__.update(direct.__dict__)
        self.cut,self.d=c,d
        self.mid=self.core[:-1]
        M=self.unit
        for h,x in self.mid:
            M=self.heat.smul(M,self.heat.passage(h,x),self.limit)
        self.middle=M
        base=self.nil
        for i in range(1,self.limit):
            left=self.heat.smul(self.powers[c][i],M,self.limit)
            for j in range(1,self.limit-i+1):
                scalar=self.seam(i,j)
                if scalar:
                    image=self.heat.smul(left,self.powers[self.back_color(c)][j],self.limit)
                    base=[am.add(x,y,scalar) for x,y in zip(base,image)]
        self.layers=[{None:base}]
        for _ in range(self.limit//2):
            layer={}
            for color in self.colors:
                inner=self.nil
                for k,series in self.layers[-1].items():
                    if self.admissible(color,k):
                        inner=self.plus(inner,series)
                if any(x!=self.heat.z for x in inner):
                    s=self.wrap(color,inner)
                    if any(x!=self.heat.z for x in s):
                        layer[color]=s
            if not layer:
                break
            self.layers.append(layer)

    def admissible(self,c,k):
        prev=self.cut if k is None else k
        return c!=prev and self.back_color(c)!=self.back_color(prev)

    @lru_cache(maxsize=None)
    def seam(self,i,j):
        hs=self.heat.inv
        raw=self.heat.dcounts(self.d)
        return sum(hs[i-u]*hs[j-v]*raw[u+v]
                   for u in range(i+1) for v in range(j+1))

    @lru_cache(maxsize=None)
    def surviving(self,u,j,x):
        hs=self.heat.inv
        offset=mul(self.d,inv(x))
        free=self.heat.dcounts(offset)
        bad=self.first(inv(x))
        from_root=self.heat.dcounts(self.d)
        return sum(hs[j-k]*(free[u+k]-sum(bad[t]*from_root[u-t+k]
                       for t in range(1,u+1))) for k in range(j+1))

    def split_midpoint(self,i,j,rank):
        x=am.DZERO
        for step in range(1,i+1):
            def options():
                for a in self.geo.bs:
                    h=a//24
                    v=x[:h]+(am.hx.canonical((am.hx.tag(a),)+x[h]),)+x[h+1:]
                    if v!=am.DZERO:
                        w=self.surviving(i-step,j,v)
                        if w:
                            yield w,v
            x,rank=self.choose(rank,options())
        return x

    def seam_entries(self,n,p,q):
        c=self.cut
        for i in range(1,n):
            for j in range(1,n-i+1):
                scalar=self.seam(i,j)
                if not scalar:
                    continue
                A=self.powers[c][i]
                B=self.powers[self.back_color(c)][j]
                for u in range(i,n-j+1):
                    for v in range(j,n-u+1):
                        for a in range(self.geo.size):
                            for b in range(self.geo.size):
                                coef=A[u][p][a]*self.middle[n-u-v][a][b]*B[v][b][q]
                                if coef:
                                    yield coef*scalar,(i,j,coef)

    def state_at(self,n,phase,rank):
        (depth,c,t,q,tail),rank=self.choose(rank,self.closing(n,phase))
        rank//=tail
        p=0
        left,right=[],[]
        while depth:
            (k,rem,a,b,outside,inside,i,j),rank=self.choose(rank,self.interior(depth,c,t,p,q))
            midrank,rank=divmod(rank//outside,inside)
            v=self.midpoint(i+j,i,midrank)
            left.append((c,v))
            right.append(self.back(c,v))
            depth,c,t,p,q=depth-1,k,rem,a,b
        (i,j,mult),rank=self.choose(rank,self.seam_entries(t,p,q))
        v=self.split_midpoint(i,j,rank//mult)
        last=mul(self.d,inv(v))
        # back(c,inv(last)) transports last by the phase without inverting it.
        base=((self.cut,v),)+self.mid+(self.back(self.cut,inv(last)),)
        return tuple(left)+base+tuple(reversed(right)),phase


class Cyclic:
    def __init__(self,lift,name):
        frame=Frame(lift,name)
        self.phase=frame.phase
        if frame.pack(name)!=name:
            raise ValueError("noncanonical cyclic input")
        self.parts=[]
        for r in frame.orbit(name):
            direct=whole.Shells(lift,r)
            self.parts.append(direct)
            if not r:
                continue
            lastcolor,last=r[-1]
            c=next(k for k in direct.colors if direct.back_color(k)==lastcolor)
            if len(r)==1 and c==lastcolor:
                continue
            if len(r)>1 and (r[0][0]==c or r[-2][0]==lastcolor):
                raise ArithmeticError("nonreduced rotated seam")
            inv_phase=0
            for a in lift.space.reps[frame.phase][::-1]:
                inv_phase=lift.space.right[inv_phase,a]
            f=object.__new__(Frame)
            f.geo,f.phase=lift.space,inv_phase
            c0,d=f.forward(lastcolor,last)
            if c0!=c:
                raise ArithmeticError("inverse color twist failed")
            self.parts.append(Split(direct,c,d))

    def count(self,n,j):
        return sum(z.count(n,j) for z in self.parts)

    def state_at(self,n,j,rank):
        z,r=whole.Shells.choose(rank,((z.count(n,j),z) for z in self.parts))
        return z.state_at(n,j,r)


def compile_from_cyclic(lift,source,bits=randbits):
    m,s=lift.m,lift.space.s
    d=len(lift.space.alphabet)
    tries=(18*s+1)*lift.space.size*(1+m//2)
    prec=36*s+tries.bit_length()+3
    for _ in range(tries):
        chart=Cyclic(lift,source())
        num=chart.count(m,chart.phase)
        if not num:
            continue
        den=sum(d**(2*m-n)*chart.count(n,j) for n in range(m,2*m+1,2)
                for j in range(lift.space.size))
        if bits(prec)*den>=(num*d**m<<prec):
            continue
        q=chart.state_at(m,chart.phase,am.lit.choice(num,36*s+3,bits))
        return lift.heat.unrank(q,m,am.lit.choice(lift.heat.counts(q)[m],36*s+3,bits))
    return (lift.space.alphabet[0],)*m


def sample(s,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    geo=am.Geometry(s)
    lift=whole.relative.Lift(geo,36*s)
    def real():
        w=whole.relative.src.sample(s,True,True,bits)
        return pack(lift,geo.value(w)[0])
    return compile_from_cyclic(lift,real,bits)
