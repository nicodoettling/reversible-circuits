"""Sum and sample whole conjugating syllables in the R2 normal amalgam."""
from functools import lru_cache
from pathlib import Path
from secrets import randbits
import sys

ROLE = Path(__file__).resolve().parents[1] / "r2-distributional-construction"
sys.path.insert(0, str(ROLE))
import relative_amalgam_v1 as relative

am = relative.am


class Shells:
    def __init__(self, lift, core):
        self.lift, self.heat = lift, lift.heat
        self.geo, self.limit = lift.space, self.heat.l
        self.core = core
        self.phase = lift.kernel_phase(core)
        if self.peel(core) != core:
            raise ValueError("noncanonical shell core")
        self.colors = tuple(range(len(self.geo.trans)))
        self.unit = [self.heat.id] + [self.heat.z] * self.limit
        self.nil = [self.heat.z] * (self.limit+1)
        self.exc = (0,) + tuple(-v for v in self.heat.inv[1:])
        self.powers = {}
        for c in self.colors:
            slot = self.heat.after_slot(c,self.limit)
            row = [self.unit]
            for _ in range(self.limit):
                row.append(self.heat.smul(row[-1],slot,self.limit))
            self.powers[c] = row
        base = self.unit
        for c,v in core:
            base = self.heat.smul(base,self.heat.passage(c,v),self.limit)
        self.layers = [{None:base}]
        if core:
            for depth in range(1,self.limit//2+1):
                layer={}
                for c in self.colors:
                    inner = self.nil
                    for k,series in self.layers[-1].items():
                        if self.admissible(c,k):
                            inner = self.plus(inner,series)
                    if not any(x!=self.heat.z for x in inner):
                        continue
                    outer = self.wrap(c,inner)
                    if any(x!=self.heat.z for x in outer):
                        layer[c]=outer
                if not layer:
                    break
                self.layers.append(layer)

    def plus(self,a,b):
        return [am.add(x,y) for x,y in zip(a,b)]

    @lru_cache(maxsize=None)
    def source_phase(self,c):
        phase = self.phase
        for a in self.geo.reps[self.geo.trans[c]]:
            phase = self.geo.right[phase,a]
        return phase

    def back_color(self,c):
        return self.geo.coord[self.source_phase(c)][0]

    @lru_cache(maxsize=None)
    def back(self,c,value):
        phase = self.source_phase(c)
        parts=[]
        for h,word in enumerate(value):
            letters=[]
            for root in reversed(word):
                i,j=am.hx.ROOTS[root]
                a=am.lit.ID[h,i,j,"B"]
                letters.append(am.hx.tag(self.geo.twist[phase,a]))
            parts.append(am.hx.canonical(tuple(letters)))
        return self.back_color(c),tuple(parts)

    def peel(self,y):
        while len(y)>=2 and y[-1]==self.back(*y[0]):
            y=y[1:-1]
        return y

    def admissible(self,c,k):
        left,right=(self.core[0][0],self.core[-1][0]) if k is None else (k,self.back_color(k))
        return c!=left and self.back_color(c)!=right

    def wrap(self,c,inner):
        h,L=self.heat,self.limit
        result=self.nil
        for i in range(1,L):
            first=h.smul(self.powers[c][i],inner,L)
            if not any(x!=h.z for x in first):
                continue
            for j in range(1,L-i+1):
                if self.exc[i+j]:
                    last=h.smul(first,self.powers[self.back_color(c)][j],L)
                    result=[am.add(x,y,self.exc[i+j]) for x,y in zip(result,last)]
        return result

    def closing(self,n,phase):
        for depth,layer in enumerate(self.layers):
            for c,series in layer.items():
                for k in range(n+1):
                    for p in range(self.geo.size):
                        tail=self.heat.G[n-k][p][phase]
                        mass=series[k][0][p]*tail
                        if mass:
                            yield mass,(depth,c,k,p,tail)

    def count(self,n,phase):
        return sum(w for w,_ in self.closing(n,phase))

    @staticmethod
    def choose(rank, menu):
        for mass,entry in menu:
            if rank<mass:
                return entry,rank
            rank-=mass
        raise ValueError("rank exceeds positive integer mass")

    @lru_cache(maxsize=None)
    def first(self,v):
        return am.old.convolution(self.heat.dcounts(v),self.heat.inv,self.limit)

    def factor_step(self,v,a):
        h=a//24
        return v[:h]+(am.hx.canonical(v[h]+(am.hx.tag(a),)),)+v[h+1:]

    def midpoint(self,total,cut,rank):
        v=am.DZERO
        result=None
        for step in range(1,total+1):
            def menu():
                for a in self.geo.bs:
                    dest=self.factor_step(v,a)
                    if dest==am.DZERO:
                        w=int(step==total)
                    else:
                        w=self.first(dest)[total-step]
                    if w:
                        yield w,dest
            v,rank=self.choose(rank,menu())
            if step==cut:
                result=v
        if v!=am.DZERO or result in (None,am.DZERO):
            raise ArithmeticError("first-return factor rank failed")
        return result

    def interior(self,depth,c,n,p,q):
        for k,series in self.layers[depth-1].items():
            if not self.admissible(c,k):
                continue
            for i in range(1,n):
                for j in range(1,n-i+1):
                    excursion=self.exc[i+j]
                    if not excursion:
                        continue
                    left=self.powers[c][i]
                    right=self.powers[self.back_color(c)][j]
                    for u in range(i,n-j+1):
                        for v in range(j,n-u+1):
                            t=n-u-v
                            for a in range(self.geo.size):
                                if not left[u][p][a]:
                                    continue
                                for b in range(self.geo.size):
                                    outside=left[u][p][a]*right[v][b][q]
                                    inside=series[t][a][b]
                                    if outside and inside:
                                        yield outside*inside*excursion,(k,t,a,b,outside,inside,i,j)

    def state_at(self,n,phase,rank):
        (depth,c,t,q,tail),rank=self.choose(rank,self.closing(n,phase))
        rank//=tail
        p=0
        left,right=[],[]
        while depth:
            (k,rem,a,b,outside,inside,i,j),rank=self.choose(rank,self.interior(depth,c,t,p,q))
            excursion_rank,rank=divmod(rank//outside,inside)
            v=self.midpoint(i+j,i,excursion_rank)
            left.append((c,v))
            right.append(self.back(c,v))
            depth,c,t,p,q=depth-1,k,rem,a,b
        return tuple(left)+self.core+tuple(reversed(right)),phase


def compress(lift,y):
    # Peeling uses only the corrected phase; no heat or shell tables are built.
    obj=object.__new__(Shells)
    obj.geo=lift.space
    obj.phase=lift.kernel_phase(y)
    return obj.peel(y)


def compile_from_core(lift,source,bits=randbits):
    m,s=lift.m,lift.space.s
    d=len(lift.space.alphabet)
    tries=(18*s+1)*lift.space.size*(m//2+1)
    precision=36*s+tries.bit_length()+3
    for _ in range(tries):
        chart=Shells(lift,source())
        num=chart.count(m,chart.phase)
        if not num:
            continue
        den=sum(d**(2*m-n)*chart.count(n,j) for n in range(m,2*m+1,2)
                for j in range(lift.space.size))
        top=num*d**m
        if bits(precision)*den>=(top<<precision):
            continue
        r=am.lit.choice(num,36*s+3,bits)
        q=chart.state_at(m,chart.phase,r)
        size=lift.heat.counts(q)[m]
        return lift.heat.unrank(q,m,am.lit.choice(size,36*s+3,bits))
    return (lift.space.alphabet[0],)*m


def sample(s,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    space=am.Geometry(s)
    lift=relative.Lift(space,36*s)
    def real():
        w=relative.src.sample(s,True,True,bits)
        return compress(lift,space.value(w)[0])
    return compile_from_core(lift,real,bits)
