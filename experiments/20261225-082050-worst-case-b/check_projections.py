"""Exact finite checks of field multiplication, projections and entropy accounting."""
from fractions import Fraction as Q
from itertools import product, permutations
from collections import Counter

from check_endpoint import report


def dot(x,y):
    return (x&y).bit_count()%2


def gf(x,y,m):
    modulus = {2:7,4:19}[m]  # x^2+x+1, x^4+x+1
    v=0
    while y:
        if y&1:
            v^=x
        x<<=1
        if x>>m:
            x^=modulus
        y>>=1
    return v


def checks(m):
    n=2**m
    a=[gf(z%n,z//n,m) for z in range(n*n)]
    # Walsh transform of all nonzero characters of the product.
    for l in range(1,n):
        values=[(-1)**dot(l,v) for v in a]
        b=1
        while b<len(a):
            for i in range(len(a)):
                if not i&b:
                    u,v=values[i],values[i+b]
                    values[i],values[i+b]=u+v,u-v
            b*=2
        assert set(map(abs,values))=={n}
    # All affine spaces of codimension at most two via orthogonality masks.
    forms=[sum(1<<z for z in range(n*n) if dot(j,z)) for j in range(n*n)]
    full=(1<<(n*n))-1
    vals=[sum(1<<z for z in range(n*n) if a[z]==j) for j in range(n)]
    spaces={full}
    for l in range(1,n*n):
        for c in (0,full):
            v=forms[l]^c
            spaces.add(v)
            for k in range(1,l):
                h=forms[k]&v
                spaces.add(h)
                spaces.add(v^h)
    counts=Counter()
    for S in spaces:
        width=S.bit_count()
        cod=2*m-(width.bit_length()-1)
        assert 0<=cod<=2
        assert width==1<<(2*m-cod)
        line=[(v&S).bit_count() for v in vals]
        for j in range(m,0,-1):
            t=1<<j
            tv=sum(abs(t*u-width) for u in line)
            assert tv**2*n*n <= 2**(2*cod)*t*(2*t*width)**2
            line=[x+y for x,y in zip(line[::2],line[1::2])]
            counts[cod]+=1
    report("affine field product", degree=m, spaces=len(spaces),
           tests_by_codimension=dict(counts))


def rank_checks():
    # Project an arbitrary difference through every invertible 3 by 3 matrix.
    n=8
    images=[Counter() for x in range(n)]
    count=0
    for a,b,c in permutations(range(1,n),3):
        if a^b==c:
            continue
        count+=1
        for x in range(n):
            images[x][dot(x,a)+2*dot(x,b)+4*dot(x,c)]+=1
    assert count==168
    for x in range(1,n):
        assert set(images[x])==set(range(1,n))
        assert len(set(images[x].values()))==1
        for k in range(1,4):
            assert sum(v for i,v in images[x].items() if i%(1<<k)==0)*(1<<k)<=count
    report("projection collision", invertible=count, differences=n-1)


def coefficients():
    checks=0
    for h in product((-1,0,1),repeat=8):
        c=[sum(x*(-1)**dot(i,z) for z,x in enumerate(h)) for i in range(8)]
        assert sum(x*x for x in c)==8*sum(x*x for x in h)
        for j in range(4):
            for rho in range(1<<j):
                left=sum(x*x for i,x in enumerate(c) if i%(1<<j)==rho)
                right=sum(h[u+(b<<j)]*h[v+(b<<j)]*(-1)**dot(rho,u^v)
                          for b in range(1<<(3-j))
                          for u,v in product(range(1<<j),repeat=2))
                assert left==right*(1<<(3-j))
                checks+=1
    report("prefix Parseval", functions=3**8, identities=checks)


def columns():
    checks=0
    for n in range(1,50):
        h=n+2
        J=4*n*h
        L=2*h**5
        l=(2*n+1)*L//2
        for N in list(range(1,min(100,2**n)+1))+[2**n]:
            d=N.bit_length()+1
            assert 2**(d-1)<=2*N
            assert 2**(d-1)>=N
            assert d<=h
        assert J*l-n*(J+h)*L==n*h*L
        for j in {1,h,J//2,J-h,J}:
            batches=[j-i for i in range(h+1)]
            assert min(batches)>=1-h and max(batches)<=J
            assert len(set(batches))==h+1
            checks+=1
    report("array positions and expansion", widths=49, boundary_columns=checks)


if __name__=="__main__":
    for m in (2,4):
        checks(m)
    rank_checks()
    coefficients()
    columns()
