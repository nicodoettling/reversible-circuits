"""Algebra and exact toy distributions in the program-security proof."""
from collections import Counter
import itertools as it
import math
from fractions import Fraction as F
from check_selector import log


def maps(d,b):
    for rows in it.product(range(1<<d),repeat=b):
        a=[sum(((m&x).bit_count()%2)<<j for j,m in enumerate(rows)) for x in range(1<<d)]
        for offset in range(1<<b):
            yield tuple(x^offset for x in a)


def affine(d,b):
    N=1<<d
    M=1<<b
    hs=list(maps(d,b))
    for x,y in it.combinations(range(N),2):
        c=Counter((h[x],h[y]) for h in hs)
        assert len(c)==M*M and max(c.values())==min(c.values())
    masks=[[(3*(x+1)**2+x//2)%M for x in range(N)],[0]*N]
    laws=[list(range(N)),[i for i in range(N) for _ in range((i+1)%5)]]
    for mask,law in it.product(masks,laws):
        coll=sum(F(q,len(law))**2 for q in Counter(law).values())
        sums=F(0)
        for h in hs:
            counts=Counter(h[x]^mask[x] for x in law)
            sums+=sum(abs(F(counts[i],len(law))-F(1,M)) for i in range(M))/2
        assert (sums/len(hs))**2<=M*coll/4
    for v in (1,2,3):
        group=[(x*x+x//2)%v for x in range(N)]
        actual=F(0)
        for h in hs:
            c=Counter(zip(group,h))
            actual+=sum(abs(F(c[i,j],N)-F(group.count(i),M*N))
                        for i,j in it.product(range(v),range(M)))/2
        assert (actual/len(hs))**2<=F(M*len(set(group)),4*N)
    log(case="affine",bits=d,out=b,maps=len(hs),laws=4,conditionals=3)


def puncture(depth):
    # Arbitrary deterministic child maps suffice for functional equality.
    def step(v,i):
        return ((v*17+2)**2+v*(13+i)+i*3)%29
    def walk(v,bits):
        for i in bits:
            v=step(v,i)
        return v
    def path(t):
        return [(t>>i)&1 for i in range(depth-1,-1,-1)]
    n=2**depth
    # Sparse images with repeated preimages, and one constant map.
    fs=[[0]*n,[n-1]*n,[(i*i+3*i+2)%n for i in range(n)],list(range(n))]
    total=0
    for key,index in it.product(range(4),range(len(fs))):
        outputs=fs[index]
        mask=lambda u:(u*u+2*u+1)%17
        coin=lambda u:mask(u)^walk(key,path(u))
        S=lambda i,x:(i,x%7)
        seen=-1
        counts=0
        for j in sorted(set(outputs)):
            siblings=[]
            k=key
            for b in path(j):
                siblings.append(step(k,1-b))
                k=step(k,b)
            value=mask(j)^k
            assert value==coin(j)
            def punctured(u,side):
                if u==j:
                    return S(side,value)
                z=path(u)
                pos=next(i for i,b in enumerate(z) if b!=path(j)[i])
                v=walk(siblings[pos],z[pos+1:])
                return S(int(u<=seen),mask(u)^v)
            for x in outputs:
                assert punctured(x,0)==S(int(x<=seen),coin(x))
                assert punctured(x,1)==S(int(x<=j),coin(x))
                counts+=int(x==j)
                total+=2
            seen=j
        assert counts==len(outputs)
    log(case="image thresholds",depth=depth,tapes=n,checks=total)


def parameters():
    for k in (3,8,18,40):
        # n=2^(6k), gamma=1/3, alpha=1/6.
        p=1<<k
        g=p*p
        assert g-p>=p
        d=p*p
        b=3*d//4
        assert 3*(2*b-d)>=d
        assert b+p-d<=-d//8
        log(case="orders",log_width=6*k,log_count=p,remaining_exponent=g-p)


if __name__=="__main__":
    for d,b in [(2,1),(3,2),(4,2)]:
        affine(d,b)
    for depth in (1,2,3,5,7):
        puncture(depth)
    parameters()
