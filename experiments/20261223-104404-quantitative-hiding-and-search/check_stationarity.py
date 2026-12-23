"""Exact finite operator identities for the stationarity-after-erasure proof."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from check_prefix import emit


# States have left and right private choices and a public middle coordinate.
# Keep the middle coordinate in A. The crossing redraw can change it.
D=8
S=range(D)
I=[[int(x==y) for y in S] for x in S]


def heat(values):
    return [[Q(values[x]==values[y],values.count(values[x])) for y in S] for x in S]


def rowmul(v,m):
    return [sum(v[i]*m[i][j] for i in S) for j in S]


def apply(m,v):
    return [sum(m[i][j]*v[j] for j in S) for i in S]


def mul(m,n):
    return [rowmul(row,n) for row in m]


def sub(u,v):
    return [a-b for a,b in zip(u,v)]


def square(v):
    return [a*a for a in v]


def avg(p,v):
    return sum(a*b for a,b in zip(p,v))


def tv(p,q):
    return sum(map(abs,sub(p,q)))/2


left=heat([x&3 for x in S])
right=heat([x&6 for x in S])
cross=heat([x.bit_count() for x in S])
A=mul(left,right)
assert mul(right,left)==A and mul(A,cross)!=mul(cross,A)
kernels=[left,cross,right]
w=len(kernels)
K=[[Q(I[i][j],2)+sum(a[i][j] for a in kernels)/(2*w)
    for j in S] for i in S]


def estimates():
    checks=crossings=0
    states=I
    for t in range(7):
        for p in states:
            v=rowmul(p,A)
            assert rowmul(v,A)==v
            vk=rowmul(v,K)
            er=tv(v,vk)
            # Exact rowwise local comparison, A0 is the identity here.
            e=max(tv(p,rowmul(p,r)) for r in kernels)
            assert tv(v,rowmul(v,cross))<=5*e
            assert er<=5*e/2
            crossings+=1
            for z in range(0,256,7):
                h=[Q(1 if (z>>x)&1 else -1) for x in S]
                if z%3==0:
                    h[0]=0
                t0=avg(v,square(h))
                t1=avg(v,square(apply(K,h)))
                loss=avg(v,sub(apply(K,square(h)),square(apply(K,h))))
                coord=sum(avg(v,square(sub(h,apply(r,h)))) for r in [left,right])
                projected=avg(v,square(sub(h,apply(A,h))))
                assert 2*w*loss>=coord>=projected
                assert t1<=t0-projected/(2*w)+er
                checks+=1
        states=mul(states,K)
    emit("Exact layer Poincare, local comparison and variance with actual error",
         cases=checks,crossings=crossings,times=7)


def unroll():
    terms=checks=0
    for a in [(1,2,1),(3,1,3),(2,2,2)]:
        for x in S:
            mus=[I[x]]
            for j in range(sum(a)):
                mus.append(rowmul(mus[-1],K))
            residual=[sub([Q((i+x)%4,3) for i in S],
                          apply(A,[Q((i+x)%4,3) for i in S]))]
            cs=[]
            times=[sum(a)]
            for u in a:
                z=residual[-1]
                for step in range(u):
                    z=apply(K,z)
                c=apply(A,z)
                assert apply(A,c)==c
                cs.append(c)
                t=times[-1]
                times.append(t-u)
                residual.append(sub(z,c))
                assert avg(mus[t],residual[-2])==avg(mus[t-u],residual[-1])+avg(
                    rowmul(mus[t-u],A),z)
            for l in range(4):
                part=residual[l]
                for u in range(times[l]):
                    part=apply(K,part)
                for j in range(l,3):
                    c=cs[j]
                    for u in range(times[j+1]):
                        c=apply(K,c)
                    part=sub(part,c)
                    assert avg(mus[0],list(map(abs,c)))<=avg(rowmul(mus[times[j+1]],A),
                                                            list(map(abs,cs[j])))
                    terms+=1
                assert part==residual[-1]
                checks+=1
    emit("Signed mean and absolute-value transfer at each possible split",
         sums=checks,late_terms=terms)


def interpolate():
    # Coefficient verification in the variable K at every monomial.
    cases=0
    for R,b in product(range(1,21),range(1,13)):
        co=[0]*(R+b)
        for j in range(b):
            for i in range(j+1):
                co[R+i]+=comb(R+j-1,j)*comb(j,i)*(-1)**i
        for a in range(R):
            for i in range(b+1):
                co[a+i]+=comb(a+b-1,a)*comb(b,i)*(-1)**i
        assert co==[1]+[0]*(len(co)-1)
        assert sum(comb(a+b-1,a) for a in range(R))==comb(R+b-1,b)
        cases+=1
    emit("Negative binomial interpolation at every coefficient",cases=cases)


if __name__=="__main__":
    estimates()
    unroll()
    interpolate()
