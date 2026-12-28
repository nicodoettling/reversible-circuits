"""Shorter-clock comparison. Include every terminal. Exact integer arithmetic until reporting."""
from heatcolumn import orbitsetup,weights,apply,CASES,emit
from accelerated import column
from math import isqrt
from fractions import Fraction as Q
import sys
exe="/tmp/srday/proxy"
P=272
S=1<<P

def norm(v):
    return sum(map(abs,v))

def run(c,N,stress=False):
    E,e=CASES[c]
    M=N+8+max(sum(E,()))+len(E)
    T=M**3
    h,L,n,edge,diag=orbitsetup(c,N)
    def series(t,sources,signed=False):
        wt,width=weights(t,M-3,P);deg=len(wt)-1
        err=(deg+1)**2*(isqrt(n)+1)+width+3
        vec=[]
        for j in sources:
            lo=h+L*(j-1)
            args=(L,h+L*(3*N//4-1)) if signed else ()
            v=column(n,lo,P,wt,edge,diag,exe,args)
            assert abs(sum(v)-(0 if signed else S*S))<=n*err*S*(2*L if signed else 1)
            if not signed:assert min(v)>err*S
            vec.append(v)
        return vec,n*err*S*(2*L if signed else 1)
    j=9*N//25
    full,err=series(T,range(j-1,j+3))
    # Probability of occupying the latter half of the chain. This is used
    # to choose close test tables, not as the unknown true spectral ratio.
    phi=[sum(v[h+L*(N//2):]) for v in full]
    d=[b-a for a,b in zip(phi,phi[1:])]
    assert min(d)>0
    diff=[[b-a for a,b in zip(v,w)] for v,w in zip(full,full[1:])]
    total=[sum(t) for t in zip(*full)]
    assert min(total)>0
    proxy={}
    for ctime in ((4,32,128,256) if stress else (2,4,8,32)):
        [p],ep=series(T//ctime,[N//4],True)
        assert norm(p)>ep
        proxy[ctime]=(p,norm(p),ep)
    for r in (0,2):
        for power in ((120,122,124,128,136,144,152) if stress else (8,24,40,80,120)):
            for sign in (-1,1):
                # Multiply by 2^power*d[1] to implement the exact ratio shift.
                den=d[1]<<power
                num=(d[r]<<power)+sign*d[1]
                assert den<=2*num<=3*den
                v=[den*a-num*b for a,b in zip(diff[r],diff[1])]
                nv=norm(v);ev=2*err*(den+num)
                assert nv>ev
                delta=[a/(8*den*u) for a,u in zip(v,total)]
                second=sum(q*q*(u/(4*S*S)) for q,u in zip(delta,total))
                assert second>0
                for ctime,(p,np,ep) in proxy.items():
                    normalized=sum(q*(b/(L*S*S)) for q,b in zip(delta,p))/(second**0.5)
                    l1=sum(abs(a*np-sign*b*nv) for a,b in zip(v,p))/(nv*np)
                    tol=2*(ev/nv+ep/np)
                    emit(case=c,N=N,M=M,T=T,states=n,ratio_index=r,side=sign,
                         displacement_bits=power,short_divisor=ctime,short_clock=T//ctime,
                         pivot=d[r]/d[1],controlled_advantage=nv/(den*S*S*32),
                         proxy_l1=np/(L*S*S),direction_error=l1,
                         l1_enclosure_radius_before_decimal=tol,
                         direction_below_005=l1+tol<=.05,
                         contrast_mean_square=second,proxy_over_rms=normalized,
                         predicted_proxy_sign=bool(sign*normalized>0))

def validate():
    c,N=0,16
    h,L,n,edge,diag=orbitsetup(c,N)
    y=h+L*(N//4-1);r=h+L*(3*N//4-1)
    wt,width=weights(21000,25,P)
    u=column(n,y,P,wt,edge,diag,exe,(L,r))
    v=[0]*n
    for i in range(L):v[y+i]=S;v[r+i]=-S
    f=[0]*n;old=None
    for j,k in enumerate(wt):
        f=[a+k*b for a,b in zip(f,v)]
        v,old=apply(v,old,edge,diag,11 if old is None else 10),v
    assert u==f
    emit(test="signed",case=c,N=N,states=n,steps=len(wt),P=P,equal=True)

if __name__=="__main__":
    if "--stress" in sys.argv:
        for c,N in ((0,112),(0,144),(1,144)):
            run(c,N,True)
    else:
        validate()
        for c in range(2):
            for N in [48,72,112,144]:
                print("proxy",c,N,file=sys.stderr,flush=True)
                run(c,N)
