"""Verify the crossing estimates and exact signed convolution on finite examples."""
from itertools import product
from math import log,exp,sqrt,comb,factorial,fsum
from fractions import Fraction as Q
from collections import defaultdict
from check import action,emit

def entropy(p):
    return fsum(x*log(x*len(p)) for x in p)

def loss(p,q):
    return fsum((x-y)*log(x*len(p)) for x,y in zip(p,q))

def kl(p,q):
    return fsum(x*log(x/y) for x,y in zip(p,q))

def marg(p,j,n):
    r=3**(n-j)
    return [fsum(p[t:t+r]) for t in range(0,len(p),r)]

def verify(n):
    w=list(product(range(3),repeat=n))
    raw=[]
    for z in range(n+1):
        for power in (1,9,47):
            raw.append([(1+((x*13+1)%29))**power for j in range(len(w))
                        for x in (j//3**(n-z),)])
    for i in range(0,len(w),113):
        raw.append([10**60 if j==i else 1 for j in range(len(w))])
    # Perturb a refill-invariant law along a direction of positive prefix loss.
    for i in range(n-3):
        for j in (1,2,3):
            special=action((0,0,1,2))
            base=[1+15*int(action(x[i:i+4])==special) for x in w]
            left=marg(base,i+j,n)
            raw.append([b*(1+0.01*log(left[t//(3**(n-i-j))])) for t,b in enumerate(base)])
    mx=0
    cases=terms=0
    for i in range(n-3):
        pool=defaultdict(list)
        for t,X in enumerate(w):
            pool[X[:i],action(X[i:i+4]),X[i+4:]].append(t)
        for r in raw:
            p=[a/sum(r) for a in r]
            q=[0.0]*len(p)
            for cell in pool.values():
                a=fsum(p[t] for t in cell)/len(cell)
                for t in cell:q[t]=a
            J=loss(p,q)
            assert abs(J-kl(p,q)-kl(q,p))<1e-8
            ent=entropy(p)
            D=[ent-entropy(marg(p,j,n)) for j in range(n+1)]
            d=[]
            for j in range(n+1):
                a,b=marg(p,j,n),marg(q,j,n)
                inc=loss(a,b)-J
                if j<=i:assert abs(inc+J)<1e-9
                elif j>=i+4:assert inc<1e-9
                else:
                    # Three symbols at most, alphabet of size 3 in each.
                    v=sqrt(max(0,(D[i]-D[j])*J*log(3*exp(1))))
                    assert inc<16*v+1e-8
                    if v>1e-7:mx=max(mx,inc/v)
                    cases+=1
                d.append(inc)
            for theta in (1/64,1/8,1/2,1.0):
                e=exp(theta)
                S=D[0]/(e-1)+fsum(e**j*D[j] for j in range(n))
                assert abs((e-1)*S-sum(e**j*(D[j-1]-D[j]) for j in range(1,n+1)))<1e-7
                W=d[0]/(e-1)+fsum(e**j*d[j] for j in range(n))
                assert W<=1e5*theta*theta*log(3*exp(1))*S+1e-7
                terms+=1
    assert mx>0.01
    emit(slots=n,alphabet=3,densities=len(raw),crossing=cases,weighted=terms,
         largest_positive_ratio=round(mx,9))

def convolution():
    cases=terms=0
    largest=0
    for T in (1,2,3,4,7,10,19,32):
        for scale in (0,1,2,3,4):
            u=Q(T*scale,16)
            lim=4*T+5
            B=[Q(comb(T,j),2**T) for j in range(lim)]
            E=[u**j/factorial(j) for j in range(lim)]
            C=[sum(B[j-i]*(-1)**i*E[i] for i in range(j+1)) for j in range(lim)]
            for j in range(lim):
                assert sum(C[j-i]*E[i] for i in range(j+1))==B[j]
                terms+=1
            L=exp(float(u))*sum(float(abs(x)) for x in C)
            assert L<4*T+3 and exp(float(u))*max(map(abs,C))<1+1e-7
            cases+=1
            largest=max(largest,L)
    emit(clocks=cases,coefficients=terms,largest_partial_norm=round(largest,9))
if __name__=="__main__":
    verify(6)
    convolution()
