"""Fixed-time row averaging, sign projection, and entropy identities."""
from check_roots import emit
from fractions import Fraction as F
from itertools import product, permutations
from math import log,sqrt
from collections import defaultdict, Counter
from check_cover import matrix, identity


def entropy(row):
    return sum(-float(q)*log(float(q)) for q in row if q)


def dist(p,q):
    return sum(abs(a-b) for a,b in zip(p,q))/2


def energy(p,K):
    return sum(float(K[i][j])*(sqrt(x)-sqrt(y))**2 for i,x in enumerate(p)
               for j,y in enumerate(p))


def support(K,rou,t):
    n=len(K)
    for i in range(t):
        val=[sum(rou[j]*K[j][r] for j in range(n)) for r in range(n)]
        assert abs(sum(val)-1)==0
        assert energy(rou,K)<=2*(entropy(val)-entropy(rou))+1.e-12
        rou=val
    return rou


def test(K,J,model):
    n=len(K)
    assert K==[list(x) for x in zip(*K)]
    assert all(sum(z)==1 for z in K)
    assert all(K[i][i]>=F(1,2) for i in range(n))
    assert matrix(J,J)==J
    assert J==[list(x) for x in zip(*J)]
    powers=[identity(n)]
    for _ in range(32):
        powers.append(matrix(powers[-1],K))
    h=[[entropy(row) for row in P] for P in powers]
    e=[[dist(row,jrow)**2 for row,jrow in zip(P,matrix(P,J))] for P in powers]
    shifts=cuts=telescopes=0
    worst=0
    for bit in product((0,1),repeat=n):
        if not sum(bit):
            continue
        law=[F(x,sum(bit)) for x in bit]
        A=log(n/sum(bit))
        end=support(K,law,32)
        rows=[matrix([law],P)[0] for P in powers]
        assert end==rows[-1]
        for s in range(32):
            err=dist(rows[s],rows[s+1])
            assert (s+1)**2*float(err)**2<=A+1.e-12
            if A:
                worst=max(worst,(s+1)*float(err)/sqrt(A))
            shifts+=1
        for t in (8,9,16,24,32):
            a=(t+3)//4
            b=t//2
            def H(s,j):
                return sum(float(x)*v for x,v in zip(rows[s],h[j]))
            def E(s,j):
                return sum(x*v for x,v in zip(rows[s],e[j]))
            left=right=0.
            for s in range(a,b+1):
                assert E(0,t)<=E(s,t-s)
                cuts+=1
                left+=H(s,t-s+1)-H(s,t-s)
                if s>a:
                    right+=H(s,t-s+1)-H(s-1,t-s+1)
            right+=H(a,t-a+1)-H(b,t-b)
            assert abs(left-right)<1.e-11
            assert left<=(1+2*sqrt(A))*log(n)+1.e-12
            telescopes+=1
    emit("moving cuts",model=model,shifts=shifts,convexity=cuts,telescopes=telescopes,
         max_shift_ratio=round(worst,10))

    for t in (0,1,3,7):
        total=0.
        predicted=0.
        def residual(f):
            v=matrix([f],J)[0]
            return sum((x-y)**2 for x,y in zip(f,v))/n
        weights=[F(2*i+1,n*n) for i in range(n)]
        vecs=[[sqrt(n*x) for x in p] for p in powers[t]]
        predicted=sum(float(q)*residual(v) for q,v in zip(weights,vecs))
        for i,v in enumerate(vecs):
            assert float(e[t][i])<=2*residual(v)+1.e-12
        for r in product((-1,1),repeat=n):
            f=[sum(a*sqrt(q)*v for a,q,v in zip(r,weights,w)) for w in zip(*vecs)]
            total+=residual(f)/2**n
        assert abs(total-predicted)<1.e-12
        emit("sign test",model=model,t=t,rows=n,squared_norm=round(predicted,10))


def cells(labels,alpha=F(1)):
    N=Counter(labels)
    return [[alpha*F(x==y,N[x])+(1-alpha)*(i==j) for j,y in enumerate(labels)]
            for i,x in enumerate(labels)]


def tos():
    # Restrict the alphabet to commuting gates 0,1 with disjoint triples.
    words=list(product((0,1),repeat=4))
    # Restrict to the product with an odd number of ones. Uniform
    # resampling on four letters is the projected heat bath itself.
    w=[x for x in words if sum(x)%2]
    K=cells([0]*len(w),F(1,2))
    J=cells(list(map(sum,w)))
    test(K,J,"disjoint commuting binary alphabet, odd product")


if __name__=="__main__":
    A=cells([1,1,2,2])
    B=cells([1,2,2,3])
    K=[[F(i==j,2)+(A[i][j]+B[i][j])/4 for j in range(4)] for i in range(4)]
    test(K,B,"two projections")
    tos()
