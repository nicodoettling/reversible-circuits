"""Exact tests of typical-set thresholds and martingale amplification."""
from fractions import Fraction as F
from itertools import product, combinations
from check_roots import Heat,emit


def matrix(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def identity(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def vec(A,f):
    return [sum(x*y for x,y in zip(row,f)) for row in A]


def sq(f):
    return [x*x for x in f]


def variance(weights,f):
    a=sum(x*y for x,y in zip(weights,f))
    return sum(x*(y-a)**2 for x,y in zip(weights,f))


def exact(K,Rs,b,k,r,scores,name):
    n=len(K)
    assert all(sum(x)==1 for x in K)
    assert K==[list(c) for c in zip(*K)]
    assert all(2*K[x][y]==(x==y)+sum(R[x][y] for R in Rs)/len(Rs)
               for x,y in product(range(n),repeat=2))
    t=r*b
    powers=[identity(n)]
    for j in range(1,max(t+1,2*k*b)+1):
        powers.append(matrix(K,powers[-1]))
    spread=powers[k*b]
    assert matrix([list(col) for col in zip(*spread)],spread)==powers[2*k*b]
    ntests=eqs=pairs=0
    for test in scores:
        for i,R in enumerate(Rs):
            gap=F(0)
            first=F(0)
            increments=[F(0)]*r
            for x in range(n):
                f=test[x]
                g=[vec(H,f) for H in powers]
                gap+=(g[t][x]-vec(R,g[t])[x])/n
                first+=variance(K[x],g[t])/n
                second=[sum(p*v*v for p,v in zip(powers[j*b][x],g[t+1-j*b]))
                        for j in range(r+1)]
                ds=[v-u for u,v in zip(second,second[1:])]
                assert all(d>=0 for d in ds)
                for j,d in enumerate(ds):
                    increments[j]+=d/n
                for j in range(k,r):
                    h=g[t+1-j*b]
                    law=powers[(j-k)*b][x]
                    early=sum(mass*variance(row,h) for mass,row in zip(law,spread))
                    late=sum(weight*variance(row,g[t+1-(j+1)*b])
                             for weight,row in zip(powers[j*b][x],powers[b]))
                    assert early==sum(ds[j-k:j]) and late==ds[j]
                    eqs+=1
                # Check the elementary common-mass variance inequality.
                for u,v in combinations(range(n if n<=5 else 6),2):
                    a,c=powers[b][u],powers[b][v]
                    dist=sum(abs(x-y) for x,y in zip(a,c))/2
                    assert (1-dist)*(g[b][u]-g[b][v])**2<=2*dist*(
                            variance(a,f)+variance(c,f))
                    pairs+=1
            assert gap**2<=4*len(Rs)*first and first<=increments[0]
            assert sum(increments)<=F(1,4)
            ntests+=1
    emit("block variances",model=name,b=b,k=k,r=r,tests=ntests,identities=eqs,
         overlap_pairs=pairs)


def projections():
    Rs=[[[F(1,2),F(1,2),F(0)],[F(1,2),F(1,2),F(0)],[F(0),F(0),F(1)]],
        [[F(1),F(0),F(0)],[F(0),F(1,2),F(1,2)],[F(0),F(1,2),F(1,2)]]]
    K=[[F(x==y,2)+sum(R[x][y] for R in Rs)/4 for y in range(3)] for x in range(3)]
    def scores():
        for vals in product((F(0),F(1)),repeat=9):
            yield [vals[j:j+3] for j in range(0,9,3)]
    for b,k,r in ((1,1,3),(2,2,5)):
        exact(K,Rs,b,k,r,scores(),"two projections")


def toffoli():
    h=Heat(3,5)
    x=(0,0,1,2,2)
    reach={x}
    while True:
        ys={q for p in reach for j in range(h.w) for q in h.lookup[p,j]}
        if ys==reach:
            break
        reach=ys
    z=sorted(reach)
    R=[[[F(v in h.lookup[u,j],len(h.lookup[u,j])) for v in z] for u in z] for j in range(h.w)]
    K=[[F(u==v,2)+sum(A[u][v] for A in R)/(2*h.w) for v in range(len(z))]
       for u in range(len(z))]
    scores=[[[F(u[0]==v[0]) for v in z] for u in z],[[F(u[-1]==v[1]) for v in z] for u in z]]
    exact(K,R,1,2,4,scores,"positive Toffoli 3 wires length 5 component size "+str(len(z)))


def scalar():
    rows=steps=0
    for c,k in ((F(1,2),2),(F(2),5),(F(48),49),(F(48),100),(F(48),200)):
        for eta in (F(0),F(1,50000)):
            for seed in range(10):
                a=[F((seed+j)%3,10000000) for j in range(k)]
                for j in range(k,2*k+9):
                    a.append(max(F(0),(sum(a[j-k:j])-eta)/c)+F((seed*j)%3,100000000))
                scale=max(F(1),4*sum(a))
                a=[v/scale for v in a]
                g=1/c-F(1,k)
                potential=lambda j: sum(F(i+1,k)*v for i,v in enumerate(a[j-k:j]))
                for j in range(k,len(a)):
                    assert sum(a[j-k:j])<=c*a[j]+eta
                    assert potential(j+1)>=(1+g)*potential(j)-eta/c
                    steps+=1
                assert a[0]<=k*F(1,4)*(1+g)**(k-len(a))+k*k*eta/(k-c)
                rows+=1
    emit("amplification",trials=rows,steps=steps)


def graph():
    vertices=range(5)
    cases=0
    for missing in combinations(tuple(combinations(vertices,2)),2):
        if len(set(sum(missing,())))<4:
            continue
        for f in product(range(3),repeat=5):
            direct=sum((f[u]-f[v])**2 for u,v in combinations(vertices,2))
            sparse=direct-sum((f[u]-f[v])**2 for u,v in missing)
            assert direct<=8*sparse
            cases+=1
    emit("available neighbors",checks=cases)


def coarse():
    for m in (24,25,40,67,100):
        p=F(max(m-10,0),m)
        assert (p>=F(3,5))==(m>=25)
        emit("selected subset",support=m,tv=1-F(m,100),minimum=p,valid=m>=25)


if __name__=="__main__":
    projections()
    toffoli()
    scalar()
    graph()
    coarse()
