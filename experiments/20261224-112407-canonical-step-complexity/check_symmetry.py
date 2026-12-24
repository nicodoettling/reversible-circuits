"""Exact finite checks of swap symmetry, witness recovery and image testing."""
from collections import Counter
import itertools as it
from fractions import Fraction as F
from check_selector import avg,heat,log,mm
from check_converse import maps


def swap(v):
    x,y,z=v
    return (y,x,z)


def dist(p,q):
    return sum(abs(p[v]-q[v]) for v in set(p)|set(q))/2


def model(layers,r):
    n=len(r)
    eye=heat(tuple(range(n)))
    K=avg([eye,avg([heat(row) for row in layers])])
    J=heat(r)
    M=eye
    for _ in range(5):
        M=mm(M,K)
    close=mm(J,K)
    p,no,direct=Counter(),Counter(),Counter()
    for x,b,y in it.product(range(n),repeat=3):
        v=(r[x],r[b],r[y])
        p[v]+=close[x][b]*M[x][y]/n
        direct[v]+=K[x][b]*M[x][y]/n
        # A second semantic component, with every y different there.
        w=(r[x],r[b],r[y]+n)
        no[w]+=close[x][b]*F(y+1,n*n*(n+1))*(1+(x==0))*F(n,n+1)
        no[swap(w)]+=close[x][b]*F(y+1,n*n*(n+1))*(1+(x==0))*F(n,n+1)
    assert sum(p.values())==sum(no.values())==1
    assert all(no[v]==no[swap(v)] for v in no)
    assert not (set(p)&set(no))
    tests=[lambda v:int(p[v]>p[swap(v)]),lambda v:int(v[0]==v[2]),
           lambda v:int(v[1]==v[0]),lambda v:F((v[0]+v[1]*3+v[2]*2)%7,7)]
    support=[v for v in no if no[v]]
    from_no=next((v for v in support if v!=swap(v)),support[0])
    from_yes=next(v for v in p if p[v])
    gap=0
    for f in tests:
        def score(law):
            z=F(0)
            for x in law:
                for b in (0,1):
                    y=swap(x) if b else x
                    z+=(-1)**b*(2*f(y)-1)*law[x]/2
            return z
        g=score(p)
        gap=max(gap,abs(g))
        sign=1 if g>=0 else -1
        g*=sign
        assert score(no)==0
        for delta in [F(0),F(1,16),F(1,256)]:
            for i,(w,v) in enumerate([(p,from_yes),(no,from_no)]):
                perturbed=Counter({x:w[x]*(1-delta) for x in w})
                perturbed[v]+=delta
                assert dist(w,perturbed)<=delta
                excess=(-1)**i*(sign*score(perturbed)/4-g/8)
                assert excess>=g/8-delta/2
                if delta==0:
                    assert excess==g/8
    log(case="swapped truth",layers=layers,record=r,gap=str(gap),
        raw_projection_error=str(dist(p,direct)),tests=4)


def image():
    # Exact expectation and second moment suffice for the coverage bound.
    for d,b in [(2,1),(3,2),(4,2)]:
        hs=list(maps(d,b))
        for N in [1,2**(d-1),2**d]:
            c=Counter(sum(h[x]==0 for x in range(N)) for h in hs)
            mu=F(N,2**b)
            assert sum(F(k*freq,len(hs)) for k,freq in c.items())==mu
            assert sum((k-mu)**2*F(v,len(hs)) for k,v in c.items())==mu*(1-F(1,2**b))
            assert 1-F(c[0],len(hs))<=mu
            assert F(c[0],len(hs))<=1/mu
            log(case="hash image",d=d,b=b,size=N,miss=str(F(c[0],len(hs))))


def witness():
    gates=[(x,y,z) for x,y,z in it.permutations(range(4),3) if x<y]
    def run(word,z):
        for i,j,k in word[::-1]:
            z^=((z>>i)&(z>>j)&1)<<k
        return z
    checks=0
    for i,g in enumerate(gates):
        nxt=gates[(i+1)%len(gates)]
        bad=next(v for v in range(16) if run([g],v)!=run([nxt],v))
        z0=next(v for v in range(16) if run([g],v)!=v)
        for h in gates:
            for tail in it.product(gates,repeat=2):
                start=[h,h,*tail]
                assert all(run(start,z)==run(tail,z) for z in range(16))
                z=run(tail[::-1],z0)
                assert run(start,z)!=run([g,*tail],z)
                zz=run(tail[::-1],bad)
                assert run([g,*tail],zz)!=run([nxt,*tail],zz)
                checks+=1
    log(case="four-wire disagreement and fallback",checks=checks)


if __name__=="__main__":
    for r in [[0,1,2,3],[0,0,1,2],[0,1,1,0],[0,0,0,0]]:
        model([[0,0,0,1],[0,1,1,2]],r)
    image()
    witness()
