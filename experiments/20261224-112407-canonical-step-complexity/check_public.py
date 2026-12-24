"""Exact finite checks for the public circuit reduction."""
import itertools as it
import json
from collections import Counter
from fractions import Fraction as F
from math import comb
from check_converse import maps


def log(**fields):
    print(json.dumps(fields,sort_keys=True))


def mul(x,y,mod):
    z=0
    n=1<<(mod.bit_length()-1)
    while y:
        if y&1:
            z^=x
        x<<=1
        if x&n:
            x^=mod
        y>>=1
    return z


def polynomials(m,mod,out):
    base=1<<(mod.bit_length()-1)
    for cs in it.product(range(base),repeat=m):
        row=[]
        for x in range(base):
            v=0
            for c in cs:
                v=mul(x,v,mod)^c
            row.append(v%out)
        yield tuple(row)


def uniformity(m,mod,out):
    base=1<<(mod.bit_length()-1)
    sample=list(polynomials(m,mod,out))
    total=0
    for inds in it.combinations(range(base),m):
        values=Counter(tuple(r[x] for x in inds) for r in sample)
        assert len(values)==out**m
        assert min(values.values())==max(values.values())
        total+=1
    log(case="field interpolation",mod=mod,out=out,m=m,
        coefficient_vectors=len(sample),checked_subsets=total)


def moments():
    for R,m in [(2,4),(4,6),(8,4),(5,6)]:
        actual=sum(1 for v in it.product(range(R),repeat=m) if min(Counter(v).values())>=2)
        assert actual<=R**(m//2)*m**m
        log(case="repeated indices",R=R,m=m,count=actual)
    # A toy public table on 8 points. Every uniform control is a 3-bit
    # value. The private mask class is all affine binary functions of
    # this control. Check centering and the complete 4th moment for all.
    tables=list(polynomials(4,11,2))
    controls=8
    for h in maps(3,1):
        outcomes=[sum(1-2*(x^y) for x,y in zip(row,h)) for row in tables]
        assert sum(outcomes)==0
        assert sum(v**4 for v in outcomes)==len(tables)*(controls+6*comb(controls,2))
    maxima=[max(abs(sum(1-2*(x^y) for x,y in zip(row,h))) for h in maps(3,1))
            for row in tables]
    assert min(maxima)<max(maxima)
    log(case="simultaneous",masks=len(list(maps(3,1))),tables=len(tables),
        histogram=sorted(Counter(maxima).items()))


def hashes():
    # A finite pair with disjoint supports and nonidentical fiber sizes.
    for Y in [(0,0,1,1,2,2,2,3),(0,0,0,0,1,1,1,1),tuple(range(8))]:
        size=len(Y)
        B=[w>>2 for w in range(8)]
        counts=Counter(Y)
        assert all(len({B[i] for i,y in enumerate(Y) if y==v})==1 for v in counts)
        for width in [1,2]:
            funcs=list(maps(3,width))
            cost=F(0)
            for h in funcs:
                law=Counter((y,h[i]) for i,y in enumerate(Y))
                cost+=sum(abs(F(law[(y,u)],size)-F(counts[y],size*2**width))
                          for y in counts for u in range(2**width))/2
            cost/=len(funcs)
            # Conditional collision probability equals the number
            # of nonempty fibers divided by the domain size.
            coll=sum(F(counts[y],size*counts[y]) for y in counts)
            assert cost**2<=F(2**width,4)*coll
            log(case="conditional hash",width=width,values=len(counts),
                functions=len(funcs),error=str(cost))


def lengths():
    for L in range(1,8):
        m=64*16*(L+1)**2
        checks=0
        for coarse in range(16*L+1):
            guess=F(coarse,16)
            j=max(0,int(m*(L-guess-F(1,4))))
            l=int(m*(guess+F(3,4)))
            assert j+l>=m*L+m//2-2
            for fine in range(max(0,coarse*4-4),min(L*64,coarse*4+4)+1):
                H=F(fine,64)
                if j:
                    assert m*(L-H-F(1,16))-j>=m//8
                assert m*(H+1-F(1,16))-l>=m//8
                checks+=1
        log(case="entropy guesses",L=L,count=checks)


if __name__=="__main__":
    uniformity(2,7,4)
    uniformity(4,11,2)
    uniformity(4,11,8)
    moments()
    hashes()
    lengths()
def overlap():
    # 3-bit sample tapes. Both conditional laws may give positive mass
    # to either symbol. Work with the exact real entropy formula.
    import math
    def entropy(row):
        return sum(-p*math.log2(p) for p in row if p)
    checks=0
    for m in (2,4,8,16):
        for i,j in it.product(range(m+1),repeat=2):
            p,q=F(i,m),F(j,m)
            h=entropy([p/2,(1-p)/2,q/2,(1-q)/2])
            a=(p+q)/2
            diff=1+entropy([a,1-a])-h
            assert diff+1e-12>=float((p-q)**2)/(2*math.log(2))
            if p==q:
                assert abs(diff)<1e-12
            checks+=1
    log(case="overlap",checks=checks)
    for d in (1,2,3):
        g=F(1,4**(2*d+1))
        m=64*4**4*100//(g*g)
        assert m*g/2>10
        for H in (F(0),F(1,5),F(1,2),F(9)):
            guess=(H//(g/16))*g/16
            j=max(0,int(m*(9-guess-g/4)))
            l=int(m*(guess+3*g/4))
            assert j+l>=9*m+m*g/2-2
            assert j==0 or m*(9-H-g/16)-j>=m*g/8
            assert m*(H+g-g/16)-l>=m*g/8
        log(case="small entropy gap",d=d,m=m)


def universal():
    # Check allocations by exact integer roots.
    for e in (24,48,96,192,384,768):
        k=1<<e
        D=(1<<(e//8+1))-1
        total=0
        for j in range(1,e+1):
            lo,hi=0,1<<(e//(2*j)+1)
            while hi-lo>1:
                mid=(lo+hi)//2
                if mid**(2*j)<=k:
                    lo=mid
                else:
                    hi=mid
            total+=D*lo
            assert lo**(2*j)<=k<(lo+1)**(2*j)
        assert total<=k
        log(case="universal",log_k=e,allocated_bits=total.bit_length())


if __name__=="__main__":
    overlap()
    universal()
