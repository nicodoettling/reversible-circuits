"""Open-semantic variable-clock y challenge, finite-phase correction and full literal lift."""
from functools import lru_cache
from secrets import randbits
import amalgam_source_v1 as src
import relative_001 as prior

am=src.am


class Lift:
    def __init__(self,space,m):
        self.space,self.m=space,m
        self.heat=am.Heat(space,2*m)
        self.panel=prior.Relative.panel(space)
        self.lookup={
            tuple(am.cos.apply_point(space.s,w[::-1],x) for x in self.panel):i
            for i,w in enumerate(space.reps)
        }
        if len(self.lookup)!=space.size:
            raise ArithmeticError("J separating panel did not distinguish inverses")

    def spelling(self,y):
        output=[]
        for c,d in y:
            rep=self.space.reps[self.space.trans[c]]
            output.extend(rep)
            for h,w in enumerate(d):
                for x in w:
                    i,j=am.hx.ROOTS[x]
                    output.append(am.lit.ID[h,i,j,"B"])
            output.extend(rep[::-1])
        return tuple(output)

    @lru_cache(maxsize=None)
    def kernel_phase(self,y):
        w=self.spelling(y)
        signatures=tuple(am.cos.apply_point(self.space.s,w,x) for x in self.panel)
        if signatures not in self.lookup:
            raise ValueError("input fails its actual J membership promise")
        return self.lookup[signatures]

    @lru_cache(maxsize=None)
    def weights(self,y):
        s,m=self.space,self.m
        d=len(s.alphabet)
        j=self.kernel_phase(y)
        num=self.heat.counts((y,j))[m]*d**m
        den=sum(self.heat.counts((y,h))[n]*d**(2*m-n)
                for n in range(m,2*m+1,2) for h in range(s.size))
        return num,den,j

    def decode(self,source,bits=randbits):
        m=self.m
        lam=18*self.space.s
        attempts=(lam+1)*self.space.size*(m//2+1)
        precision=2*lam+attempts.bit_length()+3
        for _ in range(attempts):
            y=source()
            num,den,j=self.weights(y)
            if not num:
                continue
            threshold=((num<<precision)+den-1)//den
            if bits(precision)<threshold:
                total=self.heat.counts((y,j))[m]
                rank=am.lit.choice(total,2*lam+3,bits)
                return self.heat.unrank((y,j),m,rank)
        return (self.space.alphabet[0],)*m


def sample(s,planted=True,low_phase=True,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    space=am.Geometry(s)
    lift=Lift(space,36*s)
    # Every source sample is a genuine physical identity, hence its y satisfies the promise.
    def source():
        raw=src.sample(s,planted,low_phase,bits)
        return space.value(raw)[0]
    return lift.decode(source,bits)
