"""Full class-to-word transfer given the genuine geometric class oracle."""
from fractions import Fraction
from secrets import randbits

from conjugacy_001 import ClassDecoder


def geometry_count(grammar,n):
    d=grammar.d
    if grammar.trivial:
        return sum(d.green.get((n,0,p),0) for p in d.space.states)
    ans=0
    for layer in grammar.layers:
        for key,mat in layer.items():
            for (l,i,j),v in mat.items():
                if i==0 and l<=n:
                    ans+=v*sum(d.green.get((n-l,j,p),0) for p in d.space.states)
    return ans


def rank(bound,lam,bits):
    if bound<=0:
        raise ValueError("empty interval")
    width=(bound-1).bit_length()
    for _ in range(lam):
        v=bits(width)
        if v<bound:
            return v
    return 0


def sample(space,source,bits=randbits,m=None):
    m=36*space.s if m is None else m
    if not m or m%2:
        raise ValueError("positive even clock required")
    d=ClassDecoder(space,2*m)
    panel=space.panel()
    alphabet_size=len(space.alphabet)
    lam=18*space.s
    tries=lam*len(space.reps)*(m//2+1)
    prec=2*lam+(tries+1).bit_length()
    scale=1<<prec
    for _ in range(tries):
        stack=source()
        q=space.kernel_state(stack,panel)
        gr=d.grammar(q)
        heat=gr.count(m)
        if not heat:
            continue
        den=sum(Fraction(m*geometry_count(gr,j),j*alphabet_size**j) for j in range(m,2*m+1,2))
        a=Fraction(heat,alphabet_size**m)/den
        if bits(prec)>=(a.numerator*scale+a.denominator-1)//a.denominator:
            continue
        target=gr.target(m,rank(heat,lam,bits))
        return d.local.unrank(m,target,rank(d.local.count(m,target),lam,bits))
    return (space.alphabet[0],)*m
