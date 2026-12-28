"""Audit one raised energy level and the shifted sum polynomial fit."""
from robust import fit,evaluate,emit,Q,comb
from decimal import Decimal as D,getcontext
getcontext().prec=110

def shift(i,j,s):
    return sum(comb(i,j)*(k*s)**(i-j) for k in (1,2,3)) if 0<=j<=i else Q(0)

def verify(q,P):
    N=12*q*8
    s=Q(1,N)
    S=1<<156
    delta=Q(1,1<<34)
    bad=list(range(4,12*q,12))
    samples=[(Q(1,4)+2*i*s) for i in range(12*q)]
    R=[]
    for i,t in enumerate(samples):
        r=sum(evaluate(P,t+j*s) for j in (1,2,3))/evaluate(P,t)
        r=Q(int(r*S),S)
        if i in bad:r=Q(2+i,9)
        R.append(r)
    basis=[[t**i for i in range(2*q+1)]+[-r*t**i for i in range(2*q+1)] for t,r in zip(samples,R)]
    p=[Q(1)]+fit([r[1:] for r in basis],[-r[0] for r in basis])
    z=max(map(abs,p))
    a,b=[v/z for v in p[:2*q+1]],[v/z for v in p[2*q+1:]]
    rows=[]
    for j in range(3*q+1):
        row=[]
        for i in range(q+1):
            z=sum(shift(i,r,s)*b[j-r] for r in range(i+1) if 0<=j-r<len(b))
            if 0<=j-i<len(a):z-=a[j-i]
            row.append(z)
        rows.append(row)
    for j in range(q+1):rows.append([delta*int(i==j) for i in range(q+1)])
    W=[Q(1)]+fit([r[1:] for r in rows],[-r[0] for r in rows])
    err=max(abs(evaluate(P,Q(j,N))-evaluate(W,Q(j,N))) for j in range(N+1))
    assert err<Q(1,1<<36)
    emit(test="sum_fit",degree=q,N=N,nodes=len(samples),polynomial=list(map(str,P)),bad=bad,
         input_fraction_bits=156,penalty_exponent=68,error=float(err))

def gibbs(t):
    return 1/(1+3*t.exp())

def optimum(p):
    lo,hi=D(0),D(1)
    for _ in range(224):
        mid=(lo+hi)/2
        q=gibbs(mid)
        if q-mid*q*(1-q)>p:lo=mid
        else:hi=mid
    t=(lo+hi)/2
    return max((z*(gibbs(z)-p),z) for z in [D(0),D(1),t])

def inverse(work):
    lo,hi=D(0),D('0.25')
    for _ in range(128):
        p=(lo+hi)/2
        if optimum(p)[0]>work:lo=p
        else:hi=p
    return (lo+hi)/2

if __name__=="__main__":
    for q,P in [(2,[Q(1),Q(1,2),Q(-1,4)]),(3,[Q(1),Q(-1,2),Q(1,4),Q(-1,8)])]:
        verify(q,P)
    for gap in [D(0),D(1)/4,D(1)/5,D(1)/16,D(1)/1024,D(2)**-40,D(2)**-80,D(2)**-100]:
        p=D(1)/4-gap
        w,t=optimum(p)
        err=abs(inverse(w)-p)
        assert err<=D(2)**-126
        assert w>=gap*gap
        emit(test="field",p=str(p),gap=str(gap),amplitude=str(t),work=float(w),error=float(err))
