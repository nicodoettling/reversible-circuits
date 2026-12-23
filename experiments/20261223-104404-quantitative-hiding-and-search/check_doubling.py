"""Two-block information and four-block overlap, deterministic arithmetic."""
from fractions import Fraction as Q
from itertools import product
from math import log, sqrt, exp
from check_prefix import emit

TOL=1e-10


def powers(K,t):
    n=len(K)
    z=[[[Q(i==j) for j in range(n)] for i in range(n)]]
    for _ in range(t):
        z.append([[sum(row[k]*K[k][j] for k in range(n))
                   for j in range(n)] for row in z[-1]])
    return z


def examples():
    yield [[Q(1)]]
    for rates in product(range(3),repeat=3):
        K=[[Q(0) for i in range(3)] for j in range(3)]
        for (i,j),a in zip(((0,1),(1,2),(0,2)),rates):
            K[i][j]=K[j][i]=Q(a,8)
        for i in range(3):
            K[i][i]=1-sum(K[i])
        yield K


def comparisons():
    limits=cases=0
    for K in examples():
        n=len(K)
        m=min(x for row in K for x in row if x)
        R=powers(K,12)
        for L in (1,2,3):
            P=R[L]
            triples=list(product(range(n),repeat=3))
            for C in (Q(1),Q(3,2),Q(2),Q(5)):
                e=sum((P[x][u]*P[x][v]/n for u,x,v in triples
                       if P[x][v]>C*R[2*L][u][v]),Q())
                bad=[[sum(min(a,b) for a,b in zip(P[u],P[v]))*2*C<1
                      for v in range(n)] for u in range(n)]
                ps=[sum(R[t][u][v]*bad[u][v] for u,v in product(range(n),repeat=2))/n
                    for t in range(4*L+1)]
                assert ps[2*L]<=4*e
                for t in range(2*L,4*L+1):
                    last=Q()
                    dz=0.0
                    for u,x,v in triples:
                        q=P[u][x]*R[t-L][x][v]/n
                        if not q:
                            continue
                        r=R[t-L][x][v]/R[t][u][v]
                        assert r*m**L<=1
                        if r>2*C:
                            last+=q
                        if bad[u][v]:
                            dz+=float(q)*log(r)
                    assert last<=2*e
                    if ps[t]:
                        p=ps[t]
                        b=-log(p)
                        D=log(2*C)+float(2*e/p)*L*log(1/m)
                        assert -TOL<=dz/float(p)<=D+TOL
                        assert float(L*abs(p-ps[t-1])/p)<=12*sqrt(max(0,b)*D)+TOL
                        limits+=1
                    cases+=1
    emit("middle likelihood, overlap and partial entropy", cases=cases,
         positive_bad_events=limits,tol=TOL)


def paths():
    # Compute the conditional log ratios under all paths, then via the triple.
    cases=0
    for K in examples():
        n=len(K)
        R=powers(K,4)
        for t,L in ((2,1),(3,1),(4,2)):
            d1=d2=0.
            for path in product(range(n),repeat=t+1):
                q=Q(1,n)
                for i,j in zip(path,path[1:]):
                    q*=K[i][j]
                if not q:
                    continue
                x=path[0]
                G=1 if path[-1]==x else .25
                for s in range(t-L,t):
                    d1+=float(q)*G*log(R[s][x][path[s]]/R[s+1][x][path[s+1]])
            for u,x,v in product(range(n),repeat=3):
                q=R[L][u][x]*R[t-L][x][v]/n
                if q:
                    G=1 if u==v else .25
                    d2+=float(q)*G*log(R[t-L][x][v]/R[t][u][v])
            assert abs(d1-d2)<TOL
            cases+=1
    emit("last-block reverse costs by explicit paths and endpoint triples",cases=cases,tol=TOL)


def clocks():
    for n in (9,10,16):
        K=[[Q(1,2) if i==j else Q(1,4) if (i-j)%n in (1,n-1) else Q()
            for j in range(n)] for i in range(n)]
        R=powers(K,4)
        assert all(min(p for p in row if p)>=Q(1,16) for row in R[2])
        assert all(not min(a,b) for a,b in zip(K[0],K[4]))
        assert R[4][0][4]>=Q(1,256)
    # Large L and zero likelihood error from a projection on two states.
    thresholds=0
    for b in (10000,30000,50000):
        for L in (100000,1000000):
            r=12*sqrt(b*log(2))/L
            assert r<=.5 and 4*L*r<=b/2
            thresholds+=1
    emit("short cycles and logarithmic transfer estimates",cycles=3,thresholds=thresholds)


if __name__=="__main__":
    comparisons()
    paths()
    clocks()
