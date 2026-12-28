"""Direct exact iteration of all physical windows, no polynomial expansion."""
import sys
from math import lcm,isqrt
from chamber import build,classes,emit
from heatcolumn import orbitsetup,weights
from accelerated import column

def main():
    c,N,P=0,int(sys.argv[1]) if len(sys.argv)>1 else 8,272
    _,U,C,W=build(c,N)
    m=len(W[0])
    T=m**3
    w=m-3
    groups=list(classes(W,m,range(w),True))
    q=lcm(*(len(g) for g in groups))
    step=2*w*q
    n=len(W)
    y=n-len(U)
    diag=[step]*n
    for g in groups:
        for i in g:diag[i]-=q
    assert min(diag)>0
    actions=[(g,q//len(g)) for g in groups]
    v=[0]*n
    v[y]=1
    for _ in range(T):
        z=[a*b for a,b in zip(v,diag)]
        for group,coeff in actions:
            x=sum(v[i] for i in group)*coeff
            for i in group:z[i]+=x
        v=z
    denom=step**T
    assert sum(v)==denom and min(v)>0
    h,L,n2,edges,diag2=orbitsetup(c,N)
    assert h==len(C) and L==len(U) and n2==n
    wt,width=weights(T,w,P)
    u=column(n,y,P,wt,edges,diag2,program='/tmp/srday/serial')
    err=len(wt)**2*(isqrt(n)+1)+width+3
    delta=max(abs(a*denom-(b<<(2*P))) for a,b in zip(u,v))
    assert delta<=err*(denom<<P)
    emit(case=c,N=N,m=m,states=n,ticks=T,P=P,groups=len(groups),denominator_step=step,
         exact_denominator_bits=denom.bit_length(),actual_error_units=delta/(denom<<P),
         bound_units=err,units="2^-272",checked=n,passed=True)

if __name__=="__main__":main()
