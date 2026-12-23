"""Finite checks for the implication from a quantitative pair to formulas."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import log2, prod, sqrt
from check import emit


def affine():
    for m in (1,2,3):
        n=1<<m
        for j in (0,1,2,3):
            values=range(1<<j)
            hits=Counter()
            for columns in product(values,repeat=m):
                masks=[0]*n
                for a in range(n):
                    for i,col in enumerate(columns):
                        if (a>>i)&1:
                            masks[a]^=col
                for b in values:
                    hits[sum(1<<a for a,t in enumerate(masks) if t==b)]+=1
            total=sum(hits.values())
            assert total==1<<(j*(m+1))
            for subset in range(1<<n):
                size=subset.bit_count()
                freqs=Counter()
                for pick,count in hits.items():
                    freqs[(pick&subset).bit_count()]+=count
                average=Q(sum(a*c for a,c in freqs.items()),total)
                second=Q(sum(a*a*c for a,c in freqs.items()),total)
                assert average==Q(size,1<<j)
                assert second-average**2==average*(1-Q(1,1<<j))
                assert 1-Q(freqs[0],total)<=average
                if size:
                    assert Q(freqs[0],total)<=1/average
            emit("affine selection", input_bits=m, rank_bound=j, matrices_offsets=total,
                 subsets=1<<n)


def tapes():
    # Every three-symbol distribution on a tape of two fair bits.
    hist=[v for v in product(range(5),repeat=3) if sum(v)==4]
    def H(v):
        return 2-sum(q*log2(q) for q in v if q)/4
    for k in (1,2,4,6):
        cases=0
        for p,q in product(hist,repeat=2):
            if p==q or H(p)>H(q)+1e-14:
                continue
            d=Q(sum(abs(x-y) for x,y in zip(p,q)),8)
            affinity=sum(sqrt(x*y) for x,y in zip(p,q))/4
            assert affinity**2+float(d*d)<=1+1e-14
            vals=Counter()
            for word in product(range(3),repeat=k):
                x=prod(p[i] for i in word)
                y=prod(q[i] for i in word)
                vals[x,y]+=1
            assert sum(x*c for (x,y),c in vals.items())==4**k
            assert sum(y*c for (x,y),c in vals.items())==4**k
            cross=sum(sqrt(x*y)*c for (x,y),c in vals.items())/4**k
            assert abs(cross-affinity**k)<1e-13
            ep=sum(x*log2(x)*c for (x,y),c in vals.items() if x)/4**k
            eq=sum(y*log2(y)*c for (x,y),c in vals.items() if y)/4**k
            assert ep+1e-13>=eq and abs(ep-k*(2-H(p)))<1e-13
            for z in (0,1,3,k,2*k):
                prob=sum(y*c for (x,y),c in vals.items() if x*(1<<z)>y)/4**k
                assert prob<=cross*2**(z/2)+1e-13
            cases+=1
        emit("tuple multiplicity", repetitions=k, laws=len(hist), ordered_pairs=cases,
             tolerance="1e-13")


def lazy_radius():
    from math import comb
    from check_transfer import identity, projection, mm, add, avg, power
    for n in (3,5,7):
        states=list(range(n))
        def partition(a):
            return [(i,i+1) for i in range(a,n-1,2)]+[(j,) for j in states
                    if j<a or (j+1==n and (j-a)%2==0)]
        P=avg([projection(partition(a)) for a in range(2)])
        I=identity(n)
        K=avg([I,P])
        C=[I,P]
        for j in range(2,17):
            C.append(add(mm(P,C[-1]),C[-2],2,-1))
        count=0
        for t in (1,2,3,6,9,16):
            direct=power(K,t)
            acc=add(I,I,0,0)
            for radius in range(t+1):
                weight=Q(comb(2*t,t+radius)*(2 if radius else 1),4**t)
                acc=add(acc,C[radius],1,weight)
                tail=Q(2*sum(comb(2*t,t+k) for k in range(radius+1,t+1)),4**t)
                for x in states:
                    assert all(not acc[x][y] for y in states if abs(x-y)>radius)
                    mass=sum(direct[x][y] for y in states if abs(x-y)>radius)
                    assert mass**2<=n*tail**2
                    count+=1
            assert acc==direct
        emit("lazy Chebyshev expansion", n=n, t=[1,2,3,6,9,16], row_bounds=count)


def pad_contexts():
    # The letters here are abstract involutions. Check every pair change
    # and slide including those using the outermost available slots.
    def setup(prefix,A,B):
        l=len(prefix)
        a,b=len(A),len(B)
        s=a+b
        z=list(prefix)+[0]*(2*s)
        steps=0
        def edit(i,old,new):
            nonlocal steps
            assert z[i:i+len(old)]==old and len(old)==len(new)<=4
            assert 0<=min(i,len(z)-4)<=i and i+len(old)<=min(i,len(z)-4)+4
            z[i:i+len(old)]=new
            steps+=1
        def slide(j):
            x,g,g2=z[j-1:j+2]
            assert g==g2
            edit(j-1,[x,g,g],[g,g,x])
        for i in range(a):
            for j in range(l+2*i,2*i,-1):
                slide(j)
        for start,Q0 in [(0,A[::-1]),(2*a+l,B)]:
            for i,g in enumerate(Q0):
                p=start+2*i
                edit(p,[0,0],[g,g])
                for j in range(p,p-i,-1):
                    slide(j)
        assert tuple(z)==A[::-1]+A+prefix+B+B[::-1]
        assert 2*steps==2*a*l+a*(a+1)+b*(b+1)<=(s+l)*(s+l+1)
        return steps
    for m in (4,5,7,9):
        count=steps=0
        for word in product((0,1),repeat=m):
            for l in range(m+1):
                for a in range(m-l+1):
                    steps+=setup(word[a:a+l],word[:a],word[a+l:])
                    count+=1
        emit("two-sided context padding", length=m, setups=count, moves=steps)


if __name__=="__main__":
    affine()
    tapes()
    lazy_radius()
    pad_contexts()
