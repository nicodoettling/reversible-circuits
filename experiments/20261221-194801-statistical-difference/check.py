"""Control the two public decisions, entropy estimates and proof templates."""
from fractions import Fraction as Q
from itertools import product
from json import dumps
from math import log, sqrt


def emit(case, **data):
    print(dumps(dict(test=case, **data),sort_keys=True))


def mm(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def powers(n,T):
    P=[[Q(i==j) for j in range(n)] for i in range(n)]
    K=[]
    for i in range(n):
        row=[Q(0)]*n
        for b in (-1,0,0,1):
            row[min(n-1,max(0,i+b))]+=Q(1,4)
        K.append(row)
    result=[P]
    for _ in range(T):
        result.append(mm(result[-1],K))
    return result


def entropy(x):
    return sum(-float(v)*log(v) for v in x if v)


def tv(x,y):
    return sum(abs(a-b) for a,b in zip(x,y))/2


def cut(n,L,start):
    P=powers(n,L)
    dist=[Q(i==0) if start=='corner' else Q(1,n) for i in range(n)]
    left=right=0.0
    tsum=Q(0)
    for j in range(L):
        for a,b in product(range(n),repeat=2):
            wt=dist[a]*P[1][a][b]
            if not wt:
                continue
            x=P[L-j][a]
            y=P[L-j-1][b]
            tsum+=wt*tv(x,y)
            kl=sum(float(u)*log(u/v) for u,v in zip(y,x) if u)
            assert float(2*tv(x,y)**2)<=kl+1.e-12
            left+=float(wt)*kl
            right+=float(wt)*(entropy(x)-entropy(y))
        dist=mm([dist],P[1])[0]
    target=sum((1/n if start=='uniform' else float(i==0))*entropy(x) for i,x in enumerate(P[L]))
    assert max(abs(left-right),abs(target-left))<1.e-10
    assert float(tsum/L)<=sqrt(log(n)/(2*L))+1.e-12
    emit('cut',vertices=n,steps=L,start=start,mean_tv=str(tsum/L),entropy=round(left,11))


def promise():
    # Split the six Boolean-label masses exhaustively on a grid.
    for den in (2,4,8):
        rows=[(a,b,den-a-b) for a in range(den+1) for b in range(den+1-a)]
        cases=0
        for x,y in product(rows,repeat=2):
            eps=Q(den-x[0],2*den)
            c,f,g=(Q(u+v,2*den) for u,v in zip(x,y))
            if c+f==0:
                continue
            u,v=Q(y[0],2*den),Q(y[2],2*den)
            for test in product(range(2),repeat=3):
                # Grant any function of the actual class, including the gap.
                succ=Q(sum(x[i]*(1-test[i])+y[i]*test[i] for i in range(3)),2*den)
                conditional=(c*(1-test[0])+f*test[1])/(c+f)
                e=max(conditional,c/(c+f),Q(1,2))-Q(1,2)
                assert 2*u+v-2*eps<=c-f<=2*e*(c+f)
                assert succ-Q(1,2)<=3*(e+eps)
                cases+=1
        emit('promise arithmetic',denominator=den,cases=cases)


def public_laws():
    for k in (1,2,3,4):
        rows=[(Q(0),Q(1)),(Q(1,4),Q(1,2)),(Q(2,3),Q(2,3))]
        for table in product(rows,repeat=k):
            x=[u/k for a,b in table for u in (a,1-a)]
            y=[u/k for a,b in table for u in (b,1-b)]
            assert tv(x,y)==sum(abs(a-b) for a,b in table)/k
            for i in range(k):
                # Either law of a single observed coordinate is the specified marginal.
                assert sum(x[2*i:2*i+2])==sum(y[2*i:2*i+2])==Q(1,k)
        emit('public index',rows=k,tables=3**k,marginals=k*3**k)
    for L in (1,2,3,5):
        n=2*L+3
        P=powers(n,L+2)
        cnt=0
        for j in range(L):
            supp=lambda v:[i for i,q in enumerate(v) if q]
            for a,b in product(supp(P[j][0]),supp(P[j+1][-1])):
                assert abs(a-b)>1
                for c in supp(P[1][b]):
                    left=P[L-j][a]
                    right=[(x+y)/2 for x,y in zip(P[L-j-1][b],P[L-j-1][c])]
                    assert tv(left,right)==1
                    cnt+=1
        emit('separated line',vertices=n,L=L,triples=cnt)


def hybrids():
    n=4
    I=range(n)
    P=powers(n,7)
    for start in range(n):
        for j in (0,1,2,3):
            mass=[]
            for a,b,c in product(I,repeat=3):
                test=(a*b+2*c+1)%5<=1
                if not test:
                    continue
                pa=P[j][start][a]
                release=P[1][b][c]
                stages=[pa*P[1][a][b]*P[1][a][c],pa*P[1][a][b]*release]
                # Move source from A back, one step at a time.
                for h in range(j-1,-1,-1):
                    stages.append(sum(P[h][start][z]*P[j-h][z][a]*P[1][z][b]*release for z in I))
                for h in range(1,j+1):
                    stages.append(pa*P[h+1][start][b]*release)
                assert stages[-1]==pa*P[j+1][start][b]*release
                if not mass:
                    mass=[Q(0)]*len(stages)
                mass=[x+y for x,y in zip(mass,stages)]
            assert sum(x-y for x,y in zip(mass,mass[1:]))==mass[0]-mass[-1]
            emit('row telescope',root=start,j=j,changes=len(mass)-1,gap=str(mass[0]-mass[-1]))


def templates():
    for bits,signs in product(product(range(2),repeat=3),repeat=2):
        atom=1
        for x,b in zip(bits,signs):
            atom&=x^b
        assert atom^1==any(x==b for x,b in zip(bits,signs))
    for a,b,x,h,z in product(range(2),repeat=5):
        for order in ('ABAB','BABA'):
            v,y=h,z
            for step in reversed(order):
                if step=='A':
                    v^=a&x
                else:
                    y^=b&v
            assert v==h and y==z^(a&b&x)
    assert 2*Q(7,8)**8<1
    emit('EF templates',clause_cases=64,commutator_cases=64)


if __name__=="__main__":
    for n,L,start in product((3,5),(2,5,12),('corner','uniform')):
        cut(n,L,start)
    promise()
    public_laws()
    hybrids()
    templates()
