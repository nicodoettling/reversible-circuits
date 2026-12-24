"""Exact finite checks of the worst-case sampling-circuit reduction."""
import itertools
import json
from fractions import Fraction as F


def log(**fields):
    print(json.dumps(fields,sort_keys=True))


def mm(x,y):
    return tuple(tuple(dot(row,col) for col in zip(*y)) for row in x)


def dot(a,b):
    return sum(s*t for s,t in zip(a,b))


def square(x):
    return tuple(a*a for a in x)


def avg(matrices):
    return tuple(tuple(sum(vals,F(0))/len(vals) for vals in zip(*rows))
                 for rows in zip(*matrices))


def heat(partition):
    return tuple(tuple(F(a==b,partition.count(a)) for a in partition)
                 for b in partition)


def test(layers,b,k,r):
    n=len(layers[0])
    w=len(layers)
    eye=heat(tuple(range(n)))
    rows=[heat(x) for x in layers]
    K=avg([eye,avg(rows)])
    paths=[eye]
    for _ in range(max(r*b+1, 2*k*b)):
        paths.append(mm(paths[-1],K))
    for j in [k*b,2*k*b,r*b+1]:
        assert all(sum(a)==1 for a in paths[j])
        assert paths[j]==tuple(zip(*paths[j]))
    assert mm(paths[k*b],paths[k*b])==paths[2*k*b]
    # Score that the endpoint matches the root, averaged over the mark.
    gap=abs(sum(paths[r*b][x][x]-dot(R[x],paths[r*b][x])
                for x in range(n) for R in rows)/(n*w))
    d=[]
    for j in range(1,r+1):
        m=paths[(r-j)*b+1]
        a=sum(dot(paths[j*b][x],square(m[x]))
              for x in range(n))/n
        prev=paths[(r-j+1)*b+1]
        v=sum(dot(paths[(j-1)*b][x],square(prev[x]))
              for x in range(n))/n
        d.append(a-v)
    assert min(d)>=0 and sum(d)<=F(1,4) and d[0]>=gap**2/(4*w)
    xi=gap**2/(128*w*k)
    above=0
    for j in range(k+1,r+1):
        sm=0
        freq=0
        for x in range(n):
            f=paths[(r-j)*b+1][x]
            mean=[dot(t,f) for t in paths[b]]
            var=[dot(t,square(f))-a*a for t,a in zip(paths[b],mean)]
            for u,v in itertools.product(range(n),repeat=2):
                mass=sum(paths[(j-k-1)*b][x][z]*paths[k*b][z][u]*
                         paths[k*b][z][v] for z in range(n))/n
                L=(mean[u]-mean[v])**2 - F(k,2)*(var[u]+var[v])
                sm+=mass*L
                freq+=mass*(L>xi)
        assert sm==2*sum(d[j-k-1:j-1])-k*d[j-1]
        above+=freq
    above/=r-k
    condition=F(k,k+1)**(r-k)<=xi
    if condition:
        assert above>xi/r
    log(case="walk",states=n,marks=w,block=b,k=k,r=r,gap=str(gap),
        range_ok=condition,probability=str(above))


def hashes():
    for m in [2,6,9,13]:
        n=2**m
        c=F(1,50)
        # Bound success probabilities at every integer threshold.
        for t in range(1,n+1):
            j=(200*t-1).bit_length()
            x=F(t,2**j)
            assert c/8<x<=c/4
            assert x/(1+x)>(1-c/2)*x>(1-c)*x
        log(case="public thresholds",bits=m,thresholds=n)
    for n in [2,6,16]:
        for a,b in itertools.product(range(n+1),repeat=2):
            assert max(a,b)+max(n-a,n-b)==n+abs(a-b)
        log(case="two outputs",denominator=n,law_pairs=(n+1)**2)
    assert F(1799,1000)>F(3,2) and F(1101,980)<F(9,10)*F(3,2)
    assert F(95,100)*F(79,100)>F(2,3)


def constants():
    for n in [256,512,1024,4096]:
        M=2*n**4+5
        w=M-3
        k=n
        r=M
        eps=F(1,2**n)
        xi=eps**2/(128*w*k)
        p=xi/r
        eta=p/10**6
        N=(12*p.denominator+p.numerator-1)//p.numerator
        zeta=xi/(1000*k)
        assert (r-k)//k > (1/xi).numerator.bit_length()
        assert (4+3*k)*zeta<xi/8 and zeta*zeta<xi/512
        assert F(9,4)*k*xi<eps**2/(4*w)
        assert N*eta<=F(13,10**6)
        assert F(120,1000)+F(32,k)+F(12,1000)<F(1,3)
        log(case="solver constants",width=n,sample_bits=N.bit_length())


def record_projection():
    # A projection that does not commute with the trajectory kernel.
    n=4
    K=avg([heat([0,1,2,3]),avg([heat([0,0,1,2]),heat([0,1,1,2])])])
    J=heat([0,1,2,2])
    assert mm(J,K)!=mm(K,J)
    paths=[heat([0,1,2,3])]
    for _ in range(90):
        paths.append(mm(paths[-1],K))
    for h,k in [(1,1),(2,2),(4,5)]:
        H=paths[h]
        t=4*k*h
        assert mm(mm(H,paths[t]),H)==paths[t+2*h]
        U=mm(H,J)
        P=paths[2*h]
        tv=lambda a,b: sum(abs(x-y) for x,y in zip(a,b))/2
        for i in range(n):
            assert tv(mm(U,U)[i],P[i])<=tv(H[i],U[i])+tv(P[i],mm(P,J)[i])
        log(case="two projections",h=h,k=k,lag=t+2*h)


def clipping():
    for m in [2,3,4]:
        laws=[tuple(F(x,4) for x in row) for row in itertools.product(range(5),repeat=m)
              if sum(row)==4]
        count=0
        for f in itertools.product([F(0),F(1,2),F(1)],repeat=m):
            moments={p:(dot(p,f),dot(p,square(f))-dot(p,f)**2) for p in laws}
            for p,q in itertools.product(laws,repeat=2):
                a,s=moments[p]
                b,t=moments[q]
                if (a-b)**2<=F(9,10)*(s+t):
                    continue
                g=tuple(max(F(0),min(F(1),F(1,2)+F(3,5)*(x-(a+b)/2)/(a-b)))
                        for x in f)
                assert dot(p,g)-dot(q,g)>=F(31,100)
                count+=1
        log(case="clipped score",letters=m,comparisons=count)


if __name__=="__main__":
    clipping()
    record_projection()
    test([[0,0,1,1],[0,1,1,0]],2,2,7)
    test([[0,0,1,1],[0,1,2,3]],3,3,7)
    test([[0,1,2]],1,2,6)
    test([[0,0]]+[[0,1]]*63,1,2,128)
    hashes()
    constants()
