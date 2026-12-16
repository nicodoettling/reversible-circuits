"""Uncapped maximum-entropy law, with exact algebraic probability coins.

Rare outputs can be enormous, even at moderate N. Use the bounded
Mean class in refresh.py if an output ceiling is needed.
"""
from fractions import Fraction as F
from math import comb
from refresh import Code, bounds, count_table, direct, jump


def spectrum(n):
    """Lagrange polynomials at 0^2,...,d^2 applied to return counts."""
    d=comb(n,2)
    moments=count_table(n,2*d)[1][n]
    atoms=[]
    for i in range(d+1):
        poly=[1]
        den=1
        for j in range(d+1):
            if i==j:
                continue
            poly=[x-j*j*y for x,y in zip([0]+poly,poly+[0])]
            den*=i*i-j*j
        p=F(sum(x*y for x,y in zip(poly,moments)),den)
        assert p>=0
        if p:
            atoms.append((F(i*i,d*d),p))
    assert sum(p for _,p in atoms)==1 and atoms[-1][0]==1
    return atoms


def pick(atoms,z,u):
    if z==1 or u==1:
        return len(atoms)-1
    parts=[p/(1-z*r) for r,p in atoms]
    t=u*sum(parts)
    for i,w in enumerate(parts):
        if t<w:
            return i
        t-=w
    raise ArithmeticError('bad threshold')


class Unbounded:
    def __init__(self,n,mean):
        if n<2 or mean<0:
            raise ValueError('bad parameters')
        self.n=n
        self.mean=F(mean)
        self.atoms=spectrum(n)

    def residual(self,z):
        return sum(p*(2*z*r/(1-z*r)-self.mean)/(1-z*r) for r,p in self.atoms)

    def narrow(self,lo,hi):
        z=(lo+hi)/2
        sign=self.residual(z)
        return (z if sign<=0 else lo,z if sign>=0 else hi)

    def choose(self,rng,atom=None):
        lo,hi=F(0),F(1)
        u,step=F(0),F(1)
        while True:
            lo,hi=self.narrow(lo,hi)
            step/=2
            u+=rng.getrandbits(1)*step
            if atom is None:
                i=pick(self.atoms,lo,u)
                if i==pick(self.atoms,hi,u+step):
                    return i
            else:
                r=self.atoms[atom][0]
                if u>=hi*r:
                    return False
                if u+step<=lo*r:
                    return True

    def length(self,rng):
        if self.mean==0:
            return 0
        i=self.choose(rng)
        m=0
        while self.choose(rng,i):
            m+=2
        return m

    def at_length(self,m,rng):
        n=self.n
        B=direct.threshold(n)
        if m==0:
            return ()
        if m<=bounds(n)[1]:
            return Code(n,m).sample(rng)
        if m<B:
            return direct.bridge(n,m,tuple(range(n)),rng)
        while True:
            prefix=[]
            for _ in range(m-B):
                x,y=rng.randrange(n),rng.randrange(n-1)
                prefix.append(jump.edge(x,y+(y>=x)))
            goal=direct.inv(direct.product(n,prefix))
            w=direct.trial(direct.Schedule.standard(n),B,goal,rng)
            if w is not None:
                return tuple(prefix)+w

    def sample(self,rng):
        return self.at_length(self.length(rng),rng)

    def step(self,word,rng):
        """One half-lazy independent refresh on the unbounded space."""
        return word if rng.getrandbits(1) else self.sample(rng)
