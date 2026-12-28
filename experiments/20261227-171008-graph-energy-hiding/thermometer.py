"""One fixed energy level per window. Keep only the work for the readout."""
from decimal import Decimal as D,getcontext,localcontext
from math import isqrt
import sys,time
from chamber import CASES,emit
from heatcolumn import weights,orbitsetup
from accelerated import column

def work(p):
    # Newton in the small-field regime. q-t*q*(1-q)=p.
    assert D("0.24")<p<D(".25")
    t=D(0)
    for it in range(7):
        q=1/(1+3*t.exp())
        b=q*(1-q)
        t+=(q-t*b-p)/(b*(2-t*(1-2*q)))
    q=1/(1+3*t.exp())
    assert D(0)<t<D(1) and abs(q-t*q*(1-q)-p)<D("1e-86")
    return t*(q-p)

def measure(case,N,P=272):
    E,e=CASES[case]
    M=N+8+max(sum(E,()))+len(E)
    T=M**3
    k=3*N//4
    h,L,n,edge,diag=orbitsetup(case,N)
    S=1<<P
    wt,width=weights(T,M-3,P)
    B=len(wt)-1
    print(case,N,k,M,n,B,"begin",file=sys.stderr,flush=True)
    data=column(n,h+L*(k-1),P,wt,edge,diag)
    err=(B+1)**2*(isqrt(n)+1)+width+3
    assert abs(sum(data)-S*S)<=n*err*S and min(data)>err*S
    v=[data[h+L*j] for j in range(N)]
    first=(N+3)//4;last=3*N//4
    result=[]
    with localcontext() as ctx:
        ctx.prec=102
        for j in range(first,last+1):
            p=D(v[j-1])/sum(v[j-1:j+3])
            val=work(p)
            result.append(int(val*S))
        assert min(result)>0
    emit(case=case,N=N,M=M,T=T,terminal=k,P=P,L=L,cap=h,states=n,degree=B,
         max_column_error_units=err,lower_column_units=min(v)//S-err,
         first=first,last=last,one_level_work=result)

if __name__=="__main__":
    for N in map(int,sys.argv[2:]):measure(int(sys.argv[1]),N)
