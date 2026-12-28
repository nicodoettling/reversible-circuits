"""Exact integer checks with one long interval and a graph prefix."""
from count import layout,graphscaled,graph_orders,B,mul,Q,emit,verify
from math import lcm

def advance(X,c,D,factor):
    # One scaled step by c I - D or its integer multiple.
    p=[(c*a-b)*factor for a,b in zip(X,mul(D,X))]
    assert all(int(x)==x for x in p)
    return list(map(int,p))

def main():
    for L in (6,7,9,13,16,23):
        D=B(L)
        w=L+18
        c=24*w
        h=[2*i-(L-1) for i in range(L)]
        raw=sum(x*y for x,y in zip(h,mul(D,h)))
        windows=sum(4*((m:=len(range(max(i,0),min(i+4,L))))**3-m) for i in range(-3,L))
        assert raw==windows and raw<=240*(L+3)
        p=[1]+[0]*(L-1)
        asserts=0
        for t in range(L**2):
            p=advance(p,c,D,1)
            assert sum(p)==c**(t+1) and min(p)>=0
            asserts+=1
        emit(test="path",length=L,scaled_rayleigh=str(Q(raw,sum(z*z for z in h))),
             times=asserts,positive=len([z for z in p if z]))
    # For exact matrices, use L=6 and a graph of two vertices and one edge.
    # Matrix on two independent coordinates with a single random-scan clock.
    L=6
    pre,post,_,_=layout(2,[(0,1)],[L])
    w=len(pre)+len(post)-2
    A=graphscaled(pre)
    D=B(L)
    c=24*w
    k=len(A)
    assert k==2
    Z=[[int(a==b)*D[i][j]+int(i==j)*A[a][b] for b in range(k) for j in range(L)]
       for a in range(k) for i in range(L)]
    mult=lcm(*(x.denominator for r in Z for x in r))
    for j in range(L):
        u=[int(i==j) for i in range(k*L)]
        p=u[:L]
        d=1
        for t in range(1,570):
            u=advance(u,c,Z,mult)
            p=advance(p,c,D,mult)
            d*=c*mult
            assert all(p[i]==u[i]+u[i+L] for i in range(L)) and sum(p)==d
            assert max(abs(2*u[i]-p[i]) for i in range(L)) <= ((c-12)*mult)**t
            if t in (1,9,120,569):
                s=range(1,5)
                gap=4*u[1]-sum(u[h] for h in s)
                pred=4*p[1]-sum(p[h] for h in s)
                assert abs(2*gap-pred)<=8*((c-12)*mult)**t
                emit(test="signed",L=L,w=w,T=t,end=j,extensions=k,
                     max_error_bits=max(abs(2*u[i]-p[i]) for i in range(L)).bit_length()-d.bit_length(),
                     signed_bound=True,marginal=True)

if __name__=="__main__":
    main()
