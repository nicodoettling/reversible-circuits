"""Early proposal count. Exact finite identities and numerical angle checks."""
import cmath
from fractions import Fraction as Q
import itertools as it
import json
import math
from erasure import eye, linear, mult, product, projects

def emit(**info):
    print(json.dumps(info))

def periods():
    R=projects([[0,1],[2,3]])
    S=projects([[0],[1,2],[3]])
    I=eye(4)
    K=linear((Q(1,2),I),(Q(1,4),R),(Q(1,4),S))
    A=linear((Q(1,4),R),(-Q(1,4),S))
    assert product(K,A)!=product(A,K)
    W=[I]
    for _ in range(32):
        W.append(product(W[-1],K))
    N=0
    for T in (1,2,7,17,30):
        D=[mult(W[j],A,W[T-1-j]) for j in range(T)]
        for h in range(1,T+1):
            # A hidden index can be shifted by postprocessing opposite endpoints.
            tests=[]
            for j in range(T-h+1):
                M=linear(*[(Q(1,h),mult(W[r],A,W[T-j-r-1])) for r in range(h)])
                tests.append(product(W[j],M))
                assert tests[-1]==linear(*[(Q(1,h),x) for x in D[j:j+h]])
                if j:
                    assert linear((h,tests[j]),(-h,tests[j-1]))==linear((1,D[j+h-1]),(-1,D[j-1]))
                N+=1
    emit(check="noncommuting moving averages and signed period differences",exact=True,
         clocks=[1,2,7,17,30],comparisons=N)
    # Exact count polynomial and derivative in a 4-state kernel.
    N=0
    for h in range(1,10):
        weights=[[] for _ in range(h+1)]
        for eta in it.product([-1,1],repeat=h):
            weight=mult(*[linear((1,K),(e,A)) for e in eta],W[3])
            weights[eta.count(1)].append((Q(1,2**h),weight))
        probs=[linear(*w) for w in weights]
        assert linear(*[(1,u) for u in probs])==W[h+3]
        assert linear(*[(2*j-h,u) for j,u in enumerate(probs)])==linear(
               *[(1,mult(W[j],A,W[h+2-j])) for j in range(h)])
        for z in [Q(-3,4),Q(1,11),Q(7,3)]:
            tilted=linear((1,K),(z,A))
            assert mult(*([tilted]*h),W[3])==linear(*[
                  ((1+z)**j*(1-z)**(h-j),u) for j,u in enumerate(probs)])
            N+=1
        for q in range(2,h+4):
            rows=[[(p%q,p) for p in range(h+1) if p%q==v] for v in range(q)]
            assert sum(sum(math.comb(h,p) for _,p in row) for row in rows)==2**h
            for j in range(1,min(11,(q+1)//2)):
                a=math.pi*j/q
                for x,y in it.product(range(4),repeat=2):
                    f=[float(p[x][y]) for p in probs]
                    lhs=sum(t*(1+1j*math.tan(a))**i*(1-1j*math.tan(a))**(h-i) for i,t in enumerate(f))
                    rhs=sum(cmath.exp(2j*a*v)*sum(f[i] for _,i in row) for v,row in enumerate(rows))
                    rhs=rhs*cmath.exp(-1j*a*h)/math.cos(a)**h
                    assert abs(lhs-rhs)<1e-10*math.cos(a)**(-h)
                    N+=1
    emit(check="exact derivative, count polynomial, numerical complex Fourier identity",
         tolerance="1e-10 after rescaling",h=[1,9],evaluations=N)

def interpolation():
    def weights(x,nodes):
        return [math.prod((x-j)/(i-j) for j in nodes if j!=i) for i in nodes]
    c=0
    for k in range(2,26):
        for h in (1,2,3,7,15):
            for r in range(h):
                a=Q(r,h)
                w=weights(a,list(range(k)))
                assert sum(map(abs,w))<=16**k
                for j in range(k):
                    assert sum(m*x**j for x,m in enumerate(w))==a**j
                    c+=1
        # Derivative at zero on nonuniform rational perturbations of the grid.
        nodes=[Q(i)+Q(i*i,k*k*8) for i in range(1,k+1)]
        w=weights(Q(0),nodes)
        assert sum(abs(a/x) for a,x in zip(w,nodes))<=16**k
        for j in range(1,k+1):
            assert sum(a*x**(j-1) for a,x in zip(w,nodes))==int(j==1)
            c+=1
    emit(check="exact interpolation of periods and first derivatives",max_order=25,moments=c)
    c=0
    for h in range(1,21):
        for q in range(2,24):
            for t in range(h+1):
                counts=[0]*q
                for k in range(t+1):
                    counts[k%q]+=math.comb(t,k)
                tv=sum(abs(Q(v,2**t)-Q(1,q)) for v in counts)/2
                assert float(tv)<=q/2*math.exp(-2*t/(q*q))+1e-14
                c+=1
    emit(check="exact binomial residues against exponential bound", h=[1,20],q=[2,23],
         tolerance="1e-14 only in comparison to exponential",cases=c)

if __name__=="__main__":
    periods()
    interpolation()
