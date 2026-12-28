"""Exhaustive exact order audit without ranking-based trace pruning. No numeric hashing."""
import eleven,extras
from functools import lru_cache
import sys
sys.path.insert(0,"../20261226-192101-spreading-and-hiding")
import island

@lru_cache(None)
def cube(n):
    v=island.start(n)
    full=(1<<(1<<n))-1
    return v,tuple((full^m,1<<j) for j,m in enumerate(v))

@lru_cache(32768)
def terms(code,n):
    # The binary subset transform is its own inverse.
    x=code
    for m,d in cube(n)[1]:
        x^=(x&m)<<d
    res=[]
    while x:
        b=x&-x
        m=b.bit_length()-1
        res.append(tuple(j for j in range(n) if (m>>j)&1))
        x-=b
    return tuple(res)

def truth_polynomial(w,n):
    seed=cube(n)[0]
    out=island.truth(w,n)
    return tuple((j,s) for j,(x,y) in enumerate(zip(seed,out)) if x!=y
                 for s in terms(x^y,n))

if __name__=="__main__":
    assert __debug__
    # All reduced words are compared, and recovery of a representative
    # at each collision is still checked using the original symbolic product.
    eleven.simple=lambda w,n:True
    assert eleven.align is extras.align
    extras.forms=truth_polynomial
    eleven.search(*map(int,sys.argv[1:]))

