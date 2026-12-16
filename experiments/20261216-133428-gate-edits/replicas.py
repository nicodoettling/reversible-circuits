"""Local work for a prescribed mean. Displayed words are read-only views."""
from fractions import Fraction
from stack import stack_step, index_bits


class Flag:
    """Reversible path of dyadic weights. No long comparison after setup."""
    def __init__(self,q,p):
        if not (0<=p<=q and q>0):
            raise ValueError('bad probability')
        entries=[(i,color) for total,color in ((p,True),(q-p,False))
                 for i in range(total.bit_length()) if total>>i&1]
        power,color=max(entries)
        entries.remove((power,color))
        # Split one largest entry down to singletons, keeping its color.
        entries.extend((i,color) for i in range(power))
        entries.append((0,color))
        self.path=tuple(sorted(entries))
        self.where=0

    def less(self):
        return self.path[self.where][1]

    def move(self,b):
        i=self.where
        if b<2 and i+1<len(self.path):
            self.where=i+1
        elif i and 2<=b<4:
            if b==2 or self.path[i-1][0]==self.path[i][0]:
                self.where=i-1

    def step(self,rng):
        self.move(rng.getrandbits(3))


def select(qflag,i,fair,j,a,V,r):
    """0 is empty, 1 low, 2 top, 3 stack."""
    if not qflag:
        return 1
    if i<a:
        return 2
    if fair:
        return 3
    return 2 if j>=r else 0


def options(mu,a,V):
    mu=Fraction(mu)
    if a<0 or a%2 or V<=a or V%2 or not a<mu<=V/2:
        raise ValueError('require even 0<=a<mean<=V/2')
    return 2*(mu-a)/(V-a)


class ReplicaWalk:
    """Independent random-scan factors. Explicit a=0,2 fast modes.

    For larger even low lengths use fixed=True pair steps as a baseline
    with no general sparse guarantee. The optional rank-circuit construction
    in the paper replaces just this low chain. A small V is for tests only.
    """
    def __init__(self,n,mean,V=None,a=None):
        mu=Fraction(mean)
        if n<2 or mu<=0:
            raise ValueError('require n>=2 and positive mean, mean zero is trivial')
        self.n=n
        if V is None:
            V=max(32768*n*n.bit_length(),2*(-(-mu.numerator//mu.denominator)))
        if a is None:
            a=2 if mu>2 else 0
        q=options(mu,a,V)
        self.coin=Flag(q.denominator,q.numerator)
        self.V,self.a=V,a
        self.top=[(0,1)]*V
        self.low=[(0,1)]*a
        self.stack=[]
        self.empty=[]
        self.words=[self.empty,self.low,self.top,self.stack]
        self.i=self.j=self.fair=0
        self.view()

    def _draw(self,old,rng):
        x=rng.getrandbits(index_bits(self.V))
        return x if x<self.V else old

    def view(self):
        self.index=select(self.coin.less(),self.i,self.fair,self.j,
                          self.a,self.V,len(self.stack))
        return self.words[self.index]

    def step(self,rng):
        # The branch index is uniform on eight, with an explicit half hold.
        if rng.getrandbits(1):
            b=rng.getrandbits(3)
            if b==0:
                stack_step(self.top,self.n,self.V,rng,fixed=True)
            elif b==1:
                stack_step(self.stack,self.n,self.V,rng)
            elif b==2:
                stack_step(self.low,self.n,self.a,rng,fixed=True)
            elif b==3:
                self.coin.step(rng)
            elif b==4:
                self.i=self._draw(self.i,rng)
            elif b==5:
                self.j=self._draw(self.j,rng)
            elif b==6:
                self.fair=rng.getrandbits(1)
        return self.view()
