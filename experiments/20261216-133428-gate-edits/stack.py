"""Uniform bounded identity words. Rightmost factor acts first.

A state is a mutable list of sorted transpositions on range(n).
Preallocate R slots and carry a separate size for fixed worst-case RAM cost.
This reference uses a Python list, with amortized constant-time append.
"""


def pair_options(a,b):
    if a==b:
        raise ValueError('the equal-pair branch draws an edge directly')
    common=set(a).intersection(b)
    if not common:
        return ((a,b),(b,a))
    c=tuple(sorted(set(a).symmetric_difference(b)))
    return ((a,b),(b,c),(c,a))


def index_bits(count):
    return max(0,(count-1).bit_length())


def stack_step(w,n,cap,rng,*,fixed=False):
    """Update w in place and return the same list. No retry loop."""
    if n<2 or cap<0 or cap%2 or len(w)>cap or len(w)%2:
        raise ValueError('require n>=2, even cap, feasible even length')
    branch=rng.getrandbits(3)
    if branch<4 or (fixed and branch>=6):
        return w
    bits=index_bits(n)
    if branch==7:
        if len(w)>=2 and w[-1]==w[-2] and not rng.getrandbits(2*bits):
            w.pop()
            w.pop()
        return w
    if branch==6:
        if len(w)<cap:
            a,b=rng.getrandbits(bits),rng.getrandbits(bits)
            if a<b<n:
                w.extend(((a,b),(a,b)))
        return w
    i=rng.getrandbits(index_bits(len(w)-1))
    if i+1>=len(w):
        return w
    a,b=w[i],w[i+1]
    if a==b:
        x,y=rng.getrandbits(bits),rng.getrandbits(bits)
        if x<y<n:
            w[i]=w[i+1]=(x,y)
        return w
    choices=pair_options(a,b)
    j=rng.getrandbits(index_bits(len(choices)))
    if j<len(choices):
        w[i],w[i+1]=choices[j]
    return w
