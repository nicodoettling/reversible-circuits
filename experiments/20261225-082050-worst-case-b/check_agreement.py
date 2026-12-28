"""Exact finite tests for both density perturbations in agreement.tex."""
from fractions import Fraction as F
import itertools as it
from check_endpoint import report


def expectations(D,theta):
    # Aggregate the last-bit string to its sign class.
    weights={}
    for a,r,b in it.product(range(2), range(len(D[0])),(1,-1)):
        z=D[a][r]
        weights[a,r,(-1)**a*b,z]=(1+b*theta)/(4*len(D[0]))
    omega=tuple(weights)
    labels=sorted(set(u[-1] for u in omega))
    def avg(fn,w=weights):
        return sum(m*fn(u) for u,m in w.items())
    def cond(fn,w):
        return {z:sum(m*fn(u) for u,m in w.items() if u[-1]==z)
                /sum(m for u,m in w.items() if u[-1]==z) for z in labels}
    signs=cond(lambda u:u[2],weights)
    assert max(map(abs,signs.values()))<=theta
    x={u:1/(1+u[2]*signs[u[-1]])-1 for u in omega}
    P0={u:m*(1+x[u]) for u,m in weights.items()}
    assert sum(P0.values())==1
    assert all(v==0 for v in cond(lambda u:u[2],P0).values())
    q=2
    root=F(1,2**((theta.denominator.bit_length()-1)//2))
    assert root**2==theta
    lam=root/(8*q)
    cases=0
    bound=F(0)
    for bits in it.product(range(2),repeat=len(omega)):
        d=dict(zip(omega,bits))
        h=cond(lambda u:u[2]*d[u],P0)
        c=avg(d.get,P0)
        A=avg(lambda u:(-1)**u[0]*h[u[-1]])
        assert -avg(lambda u:d[u]*x[u])==theta*A
        r0={u:d[u]-c-u[2]*h[u[3]] for u in omega}
        w={u:(int(r0[u]>0)-int(r0[u]<0)) for u in omega}
        cw=avg(w.get,P0)
        sw=cond(lambda u:u[2]*w[u],P0)
        v={u:w[u]-cw-u[2]*sw[u[-1]] for u in omega}
        assert avg(v.get,P0)==0
        assert all(a==0 for a in cond(lambda u:u[2]*v[u],P0).values())
        err=avg(lambda u:abs(r0[u]),P0)
        assert avg(lambda u:d[u]*v[u],P0)==err
        y={u:x[u]+lam*(1+x[u])*v[u] for u in omega}
        Py={u:m*(1+y[u]) for u,m in weights.items()}
        assert all(a==0 for a in cond(lambda u:u[2],Py).values())
        assert sum(Py.values())==1 and max(map(abs,y.values()))<=root/q
        assert -avg(lambda u:d[u]*y[u])==theta*A-lam*err
        p={(a,r):sum(weights[u]*u[2]*(d[u]-c) for u in omega
                  if u[:2]==(a,r))*(2*len(D[0])) for a,r,_,_ in omega}
        L=avg(lambda u:abs(p[u[:2]]-h[u[3]]))
        assert L<=avg(lambda u:abs(r0[u]))<=(1+theta)*err
        post={z:sum(m for u,m in weights.items() if u[3]==z) for z in labels}
        R=sum(mu*mv*abs(p[u[:2]]-p[k[:2]])/post[u[3]]
              for u,mu in weights.items() for k,mv in weights.items() if u[3]==k[3])
        assert R<=2*L
        v0=avg(lambda u:(-1)**u[0]*p[u[:2]])
        assert abs(v0-A)<=L
        if A>0:
            bound=max(bound,A)
        cases+=1
    report("small sign perturbation, projected residual, conditional agreement",
           laws=D,theta=str(theta), q=q, boolean_scores=cases,
           observable_cells=len(labels), max_A=str(bound))


if __name__=="__main__":
    for d in [((0,0),(0,1)),((0,1),(1,0)),((0,0),(1,1))]:
        for t in (F(1,1024),F(1,65536)):
            expectations(d,t)
