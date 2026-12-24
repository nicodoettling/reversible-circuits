"""Exact checks for the fixed-simulator decision and its relative comparison."""
from collections import Counter
from fractions import Fraction as F
import itertools as it
import math
from check_selector import avg,heat,log,mm


def test(layers,t):
    n=len(layers[0])
    w=len(layers)
    eye=heat(tuple(range(n)))
    rows=[heat(x) for x in layers]
    K=avg([eye,avg(rows)])
    powers=[eye]
    for _ in range(t+12):
        powers.append(mm(powers[-1],K))
    A=powers[t]
    B=[mm(P,A) for P in rows]

    # B-optimal table and gap by direct enumeration.
    tab={(x,i,y):A[x][y]>B[i][x][y] for x in range(n) for i in range(w) for y in range(n)}
    gap=sum((A[x][y]-B[i][x][y])*f for (x,i,y),f in tab.items())/(n*w)
    for H in (1,2,6,12):
        d=F(0)
        wins=[F(0),F(0)]
        for z,x in it.product(range(n),repeat=2):
            weights={(i,U):(eye if not U else P)[x][z] for i,P in enumerate(rows) for U in range(2)}
            norm=sum(weights.values())
            assert norm==2*w*K[x][z]
            if not norm:
                continue
            for y in range(n):
                likelihood=[K[z][x]*v/n for v in [A[z][y],powers[H-1+t][x][y]]]
                d+=max(likelihood[0]-likelihood[1],0)
                hit=sum(p*(tab[x,i,y]==(U==0)) for (i,U),p in weights.items())/norm
                for bit,p in enumerate(likelihood):
                    wins[bit]+=p*hit
        assert wins[0]==F(1,2)+gap/2 and wins[1]==F(1,2)
        assert gap/2<=d<=gap*H
        log(case="hidden window",layers=layers,t=t,H=H,mark_gap=str(gap),
            recovered=[str(v) for v in wins],simulator_gap=str(d))


def likelihood():
    for m in (2,3,4,5):
        q=m**3
        u=F(1,3)
        v=u+F(1,m)
        def binomial(p,j):
            return math.comb(q,j)*p**j*(1-p)**(q-j)
        err=[F(0),F(0)]
        for j in range(q+1):
            a,b=binomial(u,j),binomial(v,j)
            err[0]+=a*(a<=b)
            err[1]+=b*(a>b)
        assert max(err)<=2*math.exp(-m/2)
        log(case="decoder",m=m,q=q,largest_error=round(float(max(err)),7))


def oracle():
    # Order hidden G positions on side b, sample names there first,
    # then all other names. Verify the restricted bijection law exactly.
    for N in (2,3,4):
        alphabet=range(2*N)
        for b in (0,1):
            c=Counter()
            side=[i for i in range(b*N,(b+1)*N) if i!=0]
            m=min(len(side),2)
            for hidden in it.permutations(side,m):
                order=hidden+tuple(i for i in range(1,2*N) if i not in hidden)
                for names in it.permutations(range(1,2*N)):
                    row=[0]*(2*N)
                    for i,t in zip(order,names):
                        row[i]=t
                    c[tuple(row)]+=1
            assert len(c)==math.factorial(2*N-1)
            assert set(c.values())=={math.perm(len(side),m)}
            log(case="uniform completion",N=N,b=b,reserved=m,completions=len(c))
    for N in (2,3):
        records=[Counter(),Counter()]
        for G in it.permutations(range(2*N)):
            assert set(G[:N]).isdisjoint(G[N:])
            for pi in it.permutations(range(N)):
                for b in (0,1):
                    first=[G[b*N+pi[i]] for i in range(N)]
                    assert sorted(first)==sorted(G[b*N:b*N+N])
                    # One fresh row. An indirect query uses an independent permutation.
                    x=first[0]
                    y=G[x%(2*N)]
                    for b1 in (0,1):
                        for pi1 in it.permutations(range(N)):
                            z=G[b1*N+pi1[y%N]]
                            w=first[(x+z)%N]
                            records[b][x,y,z,w]+=1
        a,b=records
        assert sum(a.values())==sum(b.values())
        d=F(sum((a-b).values()),sum(a.values()))
        assert 0<d<1
        log(case="adaptive transcripts",N=N,entries=sum(a.values()),tv=str(d))
    for n in (200,501,2048,8191):
        S=2**(n//20)
        p=2**(n//2)
        N=2**n
        a=p*S
        d=F(1,2**((n+19)//20))
        assert a+3*S<N//2
        total=F(p*(S+1)+2*a*S,N)+F(4*S*S,N-a-3*S)
        assert total<d/4 and p*d*d>S**2*S.bit_length()
        log(case="oracle constants",n=n,log_size=S.bit_length()-1)


if __name__=="__main__":
    for layers in [[[0,0,1,1],[0,1,1,2]],[[0,0,1],[0,1,1]],[[0,0,0,1],[0,1,2,2]],[[0,1]]]:
        for t in (1,4,9):
            test(layers,t)
    likelihood()
    oracle()
