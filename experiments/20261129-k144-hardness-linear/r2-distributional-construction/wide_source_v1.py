"""Wide silent actual guard, finite-frame master menu and DSD matrix/phase compensation."""
from itertools import product
from math import isqrt,comb
from secrets import randbits
import relative_amalgam_v1 as rel
import carry_bank_v1 as bank

am,src=rel.am,rel.src


def reflected_length(word):
    """Minimum deletions to an identity in a free product of marked C2 factors."""
    n=len(word)
    dp=[[0]*(n+1) for _ in range(n+1)]
    for i in reversed(range(n)):
        for j in range(i+1,n+1):
            best=1+dp[i+1][j]
            for k in range(i+1,j):
                if word[k]==word[i]:
                    best=min(best,dp[i+1][k]+dp[k+1][j])
            dp[i][j]=best
    return dp[0][n]


def guard(k,z):
    w=bank.bank(k,z)
    return w+src.rel(2)*2+w[::-1]


def master(space):
    """Literal-uniform choices with a fixed global length; group multiplicities are allowed."""
    base=set()
    for r in space.reps:
        for b in space.bs:
            T=am.owner.short_menu()[b]
            w=r+T+r[::-1]
            base.update((w,w[::-1]))
    words={()}
    single=tuple(sorted(base))
    for k in (1,2,3):
        words.update(tuple(a for part in chosen for a in part) for chosen in product(single,repeat=k))
    odd=am.owner.short_menu()[0]
    even=tuple(w+(odd if len(w)%2 else ()) for w in words)
    length=max(map(len,even))
    return tuple(sorted(set(w+(0,)*(length-len(w)) for w in even)))


class Source:
    def __init__(self,s,space):
        self.s,self.space=s,space
        self.routes=src.sections(space)
        self.marks=src.observable(space)
        self.menu=master(space)
        self.k=max(0,isqrt(s).bit_length()-1)
        while self.k and 2*(104*(1<<self.k)-16)+10>6*s:
            self.k-=1
        self.gl=2*(104*(1<<self.k)-16)+10
        self.slots=(6*s)//len(self.menu[0])
        self.reserve=self.gl+self.slots*len(self.menu[0])+max(map(len,self.routes.values()))
        self.t=src.parameter(s,self.reserve)
        self.safety=54*s+(self.slots+1).bit_length()+3

    def from_rows(self,rows,bits=randbits):
        if not self.t:
            return src.from_rows(self.s,0,())
        middle=tuple(a for _ in range(self.slots)
                     for a in self.menu[am.lit.choice(len(self.menu),self.safety,bits)])
        keys=tuple(self.routes)
        phase=keys[am.lit.choice(len(keys),self.safety,bits)]
        tail=self.routes[phase]
        mid_marks=self.marks(self.space.value(middle))
        tail_marks=self.marks(self.space.value(tail))
        correction=src.multiply(src.multiply(src.image_rows(self.t,mid_marks[::-1]),rows),
                                src.image_rows(self.t,tail_marks[::-1]))
        import matrix_section_001 as sections
        navigate=tuple(a for h in sections.navigate(self.t,correction) for a in src.rel(h))
        w=guard(self.k,bits(1<<self.k))+middle+navigate+tail
        if len(w)%2:
            w+=am.owner.short_menu()[0]
        if len(w)>36*self.s:
            raise ArithmeticError("wide section violated its branch's length budget")
        return w+(0,)*(36*self.s-len(w))

    def challenge(self,mat,y,bits=randbits):
        if not self.t:
            return self.from_rows((),bits)
        if len(mat)!=self.t//4:
            raise ValueError("wrong DSD dimension")
        import matrix_section_001 as section
        return self.from_rows(section.programmed(self.t,mat,y,18*self.s,bits),bits)

    def draw(self,planted,bits):
        if not self.t:
            return self.from_rows((),bits)
        k=self.t//4
        mat=tuple(bits(2*k) for _ in range(k))
        if planted:
            r=(2*k)//16
            e=src.dsd.weight_mask(2*k,r,src.kernel.bounded(comb(2*k,r),self.s,bits))
            y=src.dsd.syndrome(mat,e)
        else:
            y=bits(k)
        return self.challenge(mat,y,bits)


def sample(s,planted=True,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    space=am.Geometry(s)
    source=Source(s,space)
    lift=rel.Lift(space,36*s)
    return lift.decode(lambda:space.value(source.draw(planted,bits))[0],bits)
