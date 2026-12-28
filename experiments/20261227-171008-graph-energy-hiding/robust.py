"""Exact rational regression on adjacent ratios with corruptions and common zeros."""
from fractions import Fraction as Q
from math import comb
from chamber import emit

def fit(A,b):
    # Solve normal equations even when columns are dependent.
    cols=list(zip(*A))
    def dot(u,v):return sum(x*y for x,y in zip(u,v))
    U=[[dot(x,y) for y in cols]+[dot(x,b)] for x in cols]
    d=len(cols)
    pivots=[]
    for j in range(d):
        h=len(pivots)
        i=next((i for i in range(h,d) if U[i][j]),None)
        if i is None:continue
        pivots.append(j)
        U[h],U[i]=U[i],U[h]
        U[h]=[x/U[h][j] for x in U[h]]
        for k,r in enumerate(U):
            if k!=h and r[j]:U[k]=[x-r[j]*y for x,y in zip(r,U[h])]
    assert all(not any(row) for row in U[len(pivots):])
    p=[Q(0)]*d
    for j,row in zip(pivots,U):p[j]=row[-1]
    return p

def evaluate(P,z):
    x=Q(0)
    for c in reversed(P):x=x*z+c
    return x

def verify(q,P,noisy):
    N=12*q*8
    s=Q(1,N)
    S=1<<156
    delta=Q(1,1<<34)
    bad=list(range(4,12*q,12))
    samples=[(Q(1,4)+2*i*s) for i in range(12*q)]
    R=[]
    for i,t in enumerate(samples):
        r=evaluate(P,t)/evaluate(P,t+s)
        if noisy:r=Q(int(r*S),S)
        if i in bad:r=Q(2+i,9)
        R.append(r)
    basis=[[t**i for i in range(2*q+1)]+[-r*t**i for i in range(2*q+1)] for t,r in zip(samples,R)]
    # At t=0 the true error locator is not zero. Testing one forced
    # coefficient suffices for these examples, including exact ratios.
    p=[Q(1)]+fit([r[1:] for r in basis],[-r[0] for r in basis])
    p=[v/max(map(abs,p)) for v in p]
    a,b=p[:2*q+1],p[2*q+1:]
    if not noisy:assert all(not evaluate(a,samples[i]) and not evaluate(b,samples[i]) for i in bad)
    # coefficient system for W, indexed by power in a shifted product
    rows=[]
    for j in range(3*q+1):
        row=[]
        for i in range(q+1):
            z=sum(comb(i,r)*s**(i-r)*a[j-r] for r in range(i+1) if 0<=j-r<len(a))
            if 0<=j-i<len(b):z-=b[j-i]
            row.append(z)
        rows.append(row)
    for j in range(q+1):rows.append([delta*int(i==j) for i in range(q+1)])
    W=[Q(1)]+fit([r[1:] for r in rows],[-r[0] for r in rows])
    err=max(abs(evaluate(P,Q(j,N))-evaluate(W,Q(j,N))) for j in range(N+1))
    assert err<Q(1,1<<36)
    emit(degree=q,N=N,nodes=len(samples),polynomial=list(map(str,P)),bad=bad,noisy=noisy,
         correct_digits=156 if noisy else "exact",penalty_exponent=68,
         error_below=2**-36,error=float(err),
         shared_zeros=sum(not evaluate(a,samples[j]) and not evaluate(b,samples[j]) for j in bad))

if __name__=="__main__":
    for q,P in [(2,[Q(1),Q(1,2),Q(-1,4)]),(3,[Q(1),Q(-1,2),Q(1,4),Q(-1,8)])]:
        for noisy in (False,True):verify(q,P,noisy)

