"""Fixed-degree valid-chart vs short-word equality. Full dimensions are impractical."""
from itertools import combinations,product
import intertwining_v1 as it

short,c=it.short,it.c


def unpack(s,x):
    mask=(1<<(3*s))-1
    return tuple(x>>(3*s*h)&mask for h in range(6))


def packed(s,p):
    return sum(v<<(3*s*h) for h,v in enumerate(p))


def cube_origin(s,pins):
    return sum(1<<(h*3*s+i) for h,i in enumerate(pins))


def derivative_formula(s,word,pins,directions,outputs=None):
    """directions are distinct packed coordinate bit indices off the six pins."""
    f=short.Formula()
    n=18*s
    fields=[[f.var(i%s) for i in range(3*s)] for h in range(6)]
    for h,pin in enumerate(pins):
        f.require(fields[h][pin])
    bound={3*s*h+j for h,j in enumerate(pins)}
    if len(set(directions))!=len(directions) or any(i in bound or not 0<=i<n for i in directions):
        raise ValueError("directions must be distinct free packed bits")
    indices=tuple(range(n)) if outputs is None else tuple(outputs)
    parity=[-1]*len(indices)
    for mask in range(1<<len(directions)):
        inputs=[field.copy() for field in fields]
        for j,d in enumerate(directions):
            if mask>>j&1:
                h,i=divmod(d,3*s)
                inputs[h][i]=-inputs[h][i]
        out=it.literal_path(f,s,word,inputs)
        for a,d in enumerate(indices):
            h,i=divmod(d,3*s)
            parity[a]=f.xor(d%s,parity[a],out[h][i])
    # Sorting by the true column before a running OR keeps output-specific
    # small subsets narrow as well as the default complete output set.
    value=-1
    for _,(d,bit) in sorted(enumerate(zip(indices,parity)),key=lambda item:item[1][0]%s):
        value=-f.both(d%s,-value,-bit)
    f.require(value)
    return f


def chart_equal(s,word,target,degree,pins):
    if len(pins)!=6 or any(not 0<=i<3*s for i in pins):
        raise ValueError("one in-field pinned bit per axis is required")
    origin=cube_origin(s,pins)
    free=tuple(i for i in range(18*s) if origin>>i&1==0)
    for size in range(min(degree,len(free))+1):
        for indices in combinations(free,size):
            x=origin
            for i in indices:
                x^=1<<i
            p=unpack(s,x)
            if c.apply_point(s,word,p)!=target(p):
                return False
    for directions in combinations(free,degree+1):
        if short.satisfiable(derivative_formula(s,word,pins,directions)):
            return False
    return True


def equal(s,word,target,degree):
    if degree<0:
        raise ValueError("nonnegative certified degree required")
    return all(chart_equal(s,word,target,degree,pins)
               for pins in product(range(3*s),repeat=6))
