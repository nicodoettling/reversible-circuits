"""Exact tests of the hidden count, signed formulas, and weighted covering."""
from check import emit
from fractions import Fraction as Q
from itertools import product, permutations
from math import comb, log
from check_transfer import add, avg, identity, mm, power, projection, transpose


def scale(A,v):
    return [[v*x for x in row] for row in A]


def zero(n):
    return scale(identity(n),0)


def weights(m,skip=1):
    j=[1]+[skip*i**3 for i in range(2,m+1)]
    w=[]
    for i,a in enumerate(j):
        r=Q(1)
        for b in j:
            if b!=a:
                r*=Q(b,b-a)
        assert abs(r)<=2*Q(1,2**((i+1)//2))
        w.append(r)
    W=sum(map(abs,w))
    assert 1<=W<=6 and sum(w)==1
    for t in range(m):
        assert sum(z*comb(a,t) for a,z in zip(j,w)) == int(t==0)
    return j,w,W


def all_counts(A,B,k):
    n=len(A)
    v=[identity(n)]
    for i in range(k):
        vs=[zero(n) for _ in range(i+2)]
        for t,X in enumerate(v):
            vs[t]=add(vs[t],mm(X,A))
            vs[t+1]=add(vs[t+1],mm(X,B))
        v=vs
    return [scale(a,Q(1,comb(k,i))) for i,a in enumerate(v)]


def flip(A,tau):
    return [A[i] for i in tau]


def odd(A,tau):
    return add(A,flip(A,tau),1,-1)


def total(A):
    return sum(abs(x) for row in A for x in row)/len(A)


def check(A,B,k,counts,w,testcubic):
    n=len(A)
    assert mm(A,B)!=mm(B,A)
    powers=all_counts(A,B,k)
    i=identity(n)
    W=sum(map(abs,w))
    signed=zero(n)
    for j,c in zip(counts,w):
        signed=add(signed,powers[j],1,c)
    remainder=add(power(A,k),signed,1,-1)
    if testcubic:
        m=len(counts)
        # Uniform row upper bound, e < 3.
        rho=max(sum(abs(v) for v in row) for row in add(A,B,1,-1))
        assert 3*k*rho/m<=Q(1,2)
        assert total(remainder) <= 12*(3*k*rho/m)**m
        plus=sum(c for c in w if c>0)
        left=powers[0]
        right=zero(n)
        for j,c in zip(counts,w):
            if c<0:
                left=add(left,powers[j],1,-c)
            else:
                right=add(right,powers[j],1,c)
        assert all(sum(row)==plus for row in left+right)
        assert add(left,right,1,-1)==remainder
    else:
        lam=abs(w[0])/k
        assert remainder==power(add(A,B,1,-lam),k)
        assert W==(1+lam)**k-1
    tests=0
    for tau in permutations(range(n)):
        if any(tau[tau[i]]!=i for i in range(n)):
            continue
        physical=zero(n)
        for j,c in zip(counts,w):
            vi=powers[j]
            physical=add(physical,vi if c>=0 else flip(vi,tau),1,abs(c)/W)
        assert all(sum(row)==1 and min(row)>=0 for row in physical)
        assert scale(odd(physical,tau),W)==odd(signed,tau)
        exact=add(odd(power(A,k),tau),odd(physical,tau),1,-W)
        assert exact==odd(remainder,tau)
        assert total(exact)<=2*total(remainder)
        tests+=1
    emit("hidden signs", blocks=k, cubic=testcubic, involutions=tests,
         absolute_weight=str(W), residual_rounded=round(float(total(remainder)),16))


def signed():
    for m in (1,2,3,4,5,8,12,16,24,32,64):
        _,_,W=weights(m)
        emit("cubic interpolation weights", degree=m-1, W_rounded=round(float(W),12))
    I=identity(3)
    P=projection([(0,1),(2,)])
    R=projection([(0,),(1,2)])
    A=avg([I,avg([P,R])])
    B=mm(P,R)
    for k in (1,2,3,4,7):
        counts=list(range(1,k+1))
        for lam in (Q(1,4),Q(1,2),Q(1)):
            w=[(-1)**(j+1)*comb(k,j)*lam**j for j in counts]
            check(A,B,k,counts,w,False)
    for m in (1,2,3,4,5):
        j,w,W=weights(m)
        small=Q(1,64*m*m)
        check(A,add(A,B,1-small,small),m**3,j,w,True)

    for skip in (2,4,8):
        for m in (2,3):
            j,w,W=weights(m,skip)
            assert sum(-c for c in w if c<0)<=Q(6,skip)
            small=Q(1,64*skip*m*m)
            check(A,add(A,B,1-small,small),skip*m**3,j,w,True)
        for m in (4,8,16,32):
            j,w,W=weights(m,skip)
            p=1/sum(c for c in w if c>0)
            assert p>=1-Q(6,skip)
            emit("positive mass", skip=skip,m=m,probability_rounded=round(float(p),12))


def likelihood():
    I=identity(3)
    P=projection([(0,1),(2,)])
    R=projection([(0,),(1,2)])
    A=avg([I,avg([P,R])])
    for L in (mm(P,R),mm(R,P),[I[0]]*3):
        H=max(map(sum,transpose(L)))
        cases=0
        for lam in (Q(1,4),Q(1,2),Q(1)):
            E=add(A,L,1,-lam)
            for margin in (Q(1,8),Q(1,4)):
                bad=sum(sum(b for a,b in zip(u,v) if a<lam*b)>Q(1,2)-margin
                        for u,v in zip(A,L))
                for k in (1,2,3,4,8):
                    assert total(power(E,k))<=(1-2*lam*margin)**k+2*lam*k*(1+lam*H)**k*Q(bad,3)
                    cases+=1
        emit("likelihood residual", cases=cases, max_density=str(H))


def prices():
    # The worst deficits occur when all large-set inequalities are tight.
    cases=0
    for d in (3,5,8,17,50):
        for p in (Q(1,3),Q(1,2),Q(1,8),Q(1,d)):
            m=(p*d).__ceil__()
            for j in range(2*d+1):
                W=Q(j,2)
                deficit=[Q(1) if i<m else min(Q(1),2*W/i) for i in range(1,d+1)]
                for i in range(m,d+1):
                    assert deficit[i-1]<=2*W/i
                assert float(sum(deficit))<=float(p*d)+2*(1+log(float(1/p)))*float(W)+1e-12
                cases+=1
        emit("weighted deficits", population=d, cumulative=cases, logarithm_tolerance="1e-12")


if __name__=="__main__":
    signed()
    likelihood()
    prices()
