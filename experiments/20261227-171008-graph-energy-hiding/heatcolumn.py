"""An integer error enclosure for small-clock posterior columns.
K=1-p+pZ with Z=Id-(120/2048)H. Fix one graph order at both ends.
"""
import json,sys,math,time
from chamber import CASES,emit
from math import isqrt,ceil
from decimal import Decimal as D, localcontext

def weights(T,w,P):
    # S_T increments are +/-1 with probability p/2 each, otherwise 0.
    # (1-p)/(.5*p) = (15*w-128)/64. Truncate at B>2 sqrt(pT(P+32)).
    assert 15*w>128
    b=15*w-128
    B=isqrt(4*128*T*(P+32)//(15*w))+1
    assert 15*w*B<=2*128*T and B<T
    S=1<<P
    while True:
        def envelope(seed):
            hi=[0]*(B+2)
            hi[B+seed]=S<<40
            lo=hi[:]
            for t in range(B,0,-1):
                a=b*t
                d=64*(T-t+1)
                g=64*(T+t+1)
                lo[t-1]=(a*lo[t]+g*lo[t+1])//d
                hi[t-1]=(a*hi[t]+g*hi[t+1]+d-1)//d
            lo=lo[:B+1];hi=hi[:B+1]
            lo[1:]=[2*x for x in lo[1:]]
            hi[1:]=[2*x for x in hi[1:]]
            A=sum(lo);C=sum(hi)
            return [x*S//C for x in lo],[(x*S+A-1)//A for x in hi]
        a,b1=envelope(0)
        c,d=envelope(1)
        low=[min(x,y) for x,y in zip(a,c)]
        width=sum(max(x,y)-u for x,y,u in zip(b1,d,low))
        if width<=4*(B+1):return low,width
        B=B*11//10+1
        assert B<T and 15*w*B<=2*128*T

def orbitsetup(case,N):
    with open(f"/tmp/srday/chamber-{case}.dat") as r:
        j,h,L=map(int,r.readline().split())
        assert j==case
        def read():
            groups=[]
            for _ in range(int(r.readline())):
                k,*g=map(int,r.readline().split());assert k==len(g) and 120%k==0
                groups.append(g)
            return groups
        core=read()
        left=read()
    assert N>=8
    groups=left+[[h+j*L+i for i in g] for j in range(3,N) for g in core]
    groups.extend([h+i+j*L for j in range(a,min(N,a+4))] for i in range(L) for a in range(N-1))
    n=h+L*N
    degree=[0]*n
    for g in groups:
        for i in g:degree[i]+=120
    assert min(degree)>0 and max(degree)<=2048
    edge=[(120//len(g),g) for g in groups]
    diag=[2048-a for a in degree]
    return h,L,n,edge,diag

def apply(v,old,edge,diag,shift):
    # floor of Z v (shift=11) or of 2 Z v - old (shift=10).
    out=[a*b for a,b in zip(diag,v)]
    for c,g in edge:
        s=0
        for i in g:s+=v[i]
        s*=c
        for i in g:out[i]+=s
    if old is None:return [a>>shift for a in out]
    return [(a>>shift)-b for a,b in zip(out,old)]

def heat(case,N,J,P,limit):
    E,e=CASES[case]
    ell=1+max(sum(E,()))+len(E)
    M=ell+N+7
    w=M-3
    T=M**3
    h,L,n,edge,diag=orbitsetup(case,N)
    S=1<<P
    wt,width=weights(T,w,P)
    B=len(wt)-1
    holds=all(v>=0 for v in diag)
    assert holds and J+1<N
    t=time.process_time()
    print(case,N,M,n,B,len(edge),"begin",file=sys.stderr,flush=True)
    y=n-L
    from accelerated import column,exe
    if limit==-2 or (limit==-1 and case==3 and N>=232 and exe.is_file()):
        heat=column(n,y,P,wt,edge,diag)
        j=B
    else:
        v=[0]*n;v[y]=S
        old=None;heat=[0]*n
        for j,c in enumerate(wt):
            if c:heat=[a+c*b for a,b in zip(heat,v)]
            if j==B or j==limit:break
            v,old=apply(v,old,edge,diag,11 if old is None else 10),v
            if not j%2500 and j:
                print(case,N,j,round(time.process_time()-t,2),file=sys.stderr,flush=True)
    print(case,N,j,round(time.process_time()-t,2),"done",file=sys.stderr,flush=True)
    if j<B:return
    # In units 2^-P, Chebyshev propagation with second-kind norm <=r+1.
    err=(B+1)**2*(isqrt(n)+1)+width+3
    mass_error=abs(sum(heat)-S*S)
    assert mass_error<=n*err*S and min(heat)>err*S
    # Record one order pair only. index 0 means the first position.
    vals=[heat[h+i*L] for i in range(N)]
    # For adjacent sites use one window wholly among the N sites.
    assert min(vals)>2*err*S
    data=[]
    for j in range(7,N-1):
        a=min(j,N-4)
        den=sum(vals[a:a+4])
        data.append([4*v*S//(4*v+den) for v in vals[j:j+2]])
    emit(case=case,N=N,M=M,T=T,J=J,P=P,L=L,cap=h,states=n,degree=B,
         mass_error_units=mass_error//S,max_column_error_units=err,weight_width_units=width,
         lower_column_units=(min(vals)//S-err),
         max_observed_units=max(abs(x-S//2) for pair in data for x in pair),
         posterior_pairs=data)

if __name__=="__main__":
    heat(*map(int,sys.argv[1:]))
