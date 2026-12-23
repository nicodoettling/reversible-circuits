"""Finite exact checks of the middle-snapshot equivalence and tree slides."""
from fractions import Fraction as Q
import importlib.util
from itertools import product
from json import dumps
from pathlib import Path


file = Path(__file__).resolve().parents[1] / '20261221-141808-unmarked-clock' / 'check.py'
spec = importlib.util.spec_from_file_location('clockproof',file)
clockproof = importlib.util.module_from_spec(spec)
spec.loader.exec_module(clockproof)


def emit(case, **data):
    print(dumps(dict(test=case, **data),sort_keys=True))


def mm(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def projection(labels):
    return [[Q(i==j,labels.count(i)) for j in labels] for i in labels]


def add(A,B,c=Q(1)):
    return [[x+c*y for x,y in zip(a,b)] for a,b in zip(A,B)]


def measures(P,redraws):
    n=len(P)
    w=len(redraws)
    I=range(n)
    gap=ties=best=Q(0)
    for x,y,z in product(I,repeat=3):
        mass=[P[x][y]*P[x][z]/n,P[y][x]*P[y][z]/n,P[z][x]*P[z][y]/n]
        gap+=abs(mass[0]-mass[1])/2
        if len({x,y,z})<3:
            ties+=mass[0]
        best+=max(mass)/3
    e=best-Q(1,3)
    assert gap<=3*e and 3*e<=2*gap
    beta=Q(0)
    for R in redraws:
        RP=mm(R,P)
        beta+=sum(abs(P[x][y]-RP[x][y]) for x,y in product(I,repeat=2))/(2*w*n)
    return gap,ties,e,beta


def squares():
    # One row update on a two-state alphabet with a nontrivial hold.
    P=[[Q(3,4),Q(1,4)],[Q(1,4),Q(3,4)]]
    gap=measures(P,[projection([0,0])])[0]
    for g in product(range(2),repeat=4):
        signed=E=second=Q(0)
        for a,b in product(range(2),repeat=2):
            f=lambda y:g[2*a+y]
            p=P[a][b]/2
            diff=sum((P[a][j]-P[b][j])*f(j) for j in range(2))
            E+=p*diff**2
            for c,d,z in product(range(2),repeat=3):
                score=Q(1,2)+(f(c)-Q(1,2))*(f(d)-f(z))
                assert 0<=score<=1
                signed+=p*(P[a][c]-P[b][c])*P[a][d]*P[b][z]*score
            # The second reference comes from redrawing the current root.
            for x in range(2):
                second+=p*sum((P[a][j]-P[b][j])*g[2*x+j] for j in range(2))**2/2
        assert signed==E and E<=gap and second<=gap
        b=sum((P[x][y]-Q(1,2))*g[x*2+y] for x,y in product(range(2),repeat=2))/2
        assert b*b<=4*(E+second)  # q=1/2
    emit('all binary tests',cases=16,square_evaluations=512,gap=str(gap))


def small():
    for R in ([projection([0,0,1]),projection([0,1,1])],
              [projection([0,0,0])],[projection([0,1,2])]):
        n=3
        w=len(R)
        P=projection(list(range(n)))
        K=[[Q(i==j,2) for j in range(n)] for i in range(n)]
        for r in R:
            K=add(K,r,Q(1,2*w))
        if w==2:
            assert mm(R[0],R[1])!=mm(R[1],R[0])
        for t in (0,1,2,3,4,5):
            gap,tie,e,beta=measures(P,R)
            q=(1-Q(1,2)**t)/w
            assert gap<=t*beta and beta**2*q<=4*gap
            if t==0:
                assert gap==0 and tie==1
                if R[0][0][1]>0:
                    assert beta>0
            emit('projection chain',redraws=w,first=str(R[0][0][0]),t=t,optimal_excess=str(e),
                 pair_gap=str(gap),beta=str(beta),ties=str(tie),contact=str(q))
            P=mm(P,K)


def native():
    # Exact three-wire law. The length-four system splits into complete components.
    c=clockproof.Chain(4)
    for t in (1,2,3):
        dist=Q(0)
        for block in c.blocks[0]:
            r=len(block)
            P=[[Q(i==j,2**t)+(1-Q(1,2**t))/r for j in range(r)] for i in range(r)]
            gap,tie,e,beta=measures(P,[projection([0]*r)])
            dist+=Q(r,c.n)*e
            assert beta**2*(1-Q(1,2**t))<=4*gap and gap<=t*beta
        emit('Toffoli length four',words=c.n,components=len(c.blocks[0]),t=t,excess=str(dist))
    c=clockproof.Chain(5)
    for t in (1,2,3):
        f=[int((j**2+j//3)%7<2) for j in range(c.n)]
        P=c.powers(f,t)[-1]
        q=(1-Q(1,2)**t)/2
        for i in (0,1):
            # All windows overlap. Before the first contact there are only holds.
            for val in (f,[1-a for a in f]):
                powers=c.powers(val,t)
                H=[Q(0)]*c.n
                for j in range(t):
                    v=c.proj(powers[t-j-1],i)
                    H=[x+Q(1,2**(j+2))*y for x,y in zip(H,v)]
                assert all(x<=y for x,y in zip(H,powers[-1]))
                assert c.proj(H,i)==H
            emit('Toffoli first contact',words=c.n,t=t,mark=i,weight=str(q),max_mean=str(max(P)))


def schedules():
    # Enumerate overlapping and disjoint starts, including boundaries.
    for w in (1,2,5,8):
        for t in (1,2,3,4):
            for i in range(w):
                h=sum(abs(i-j)<4 for j in range(w))
                q=(1-(1-Q(h,2*w))**t)/h
                wt=Q(0)
                for seq in product(range(w+1),repeat=t):
                    contact=next((x for x in seq if x<w and abs(i-x)<4),None)
                    if contact==i:
                        wt+=Q(w**seq.count(w),(2*w)**t)
                assert q==wt
        emit('schedule boundaries',marks=w,times=4,checks=4*w)


def slides():
    P=[[Q(3,4),Q(1,4)],[Q(1,4),Q(3,4)]]
    for k in range(3,9):
        def law(x,edges):
            v=Q(1,2)
            for i,j in edges:
                v*=P[x[i]][x[j]]
            return v
        path=[(j,j+1) for j in range(k-1)]
        star=[(0,j) for j in range(1,k)]
        gap=measures(P,[projection([0,0])])[0]
        for j in range(2,k):
            new=[(0,b) if b==j else (a,b) for a,b in path]
            d=sum(abs(law(x,path)-law(x,new)) for x in product(range(2),repeat=k))/2
            assert d==gap
            path=new
        assert path==star
        emit('slide to star',vertices=k,slides=k-2,gap=str(gap))


if __name__=="__main__":
    squares()
    small()
    native()
    schedules()
    slides()
