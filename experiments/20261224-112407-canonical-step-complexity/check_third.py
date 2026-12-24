"""Exact finite checks of the common third word and one-call payoffs."""
from collections import defaultdict
from fractions import Fraction as F
import itertools as it
import math
from check_selector import avg,dot,heat,log,mm
from check_fixedrecords import add,product,norm


def tv(p,q):
    return sum(abs(x-y) for x,y in zip(p,q))/2


def test(layers,record):
    n=len(record)
    states=range(n)
    pairs=list(it.product(states,repeat=2))
    t=18
    eye=heat(tuple(states))
    J=heat(record)
    rows=[heat(x) for x in layers]
    K=avg([eye,avg(rows)])
    powers=[eye]
    for _ in range(50):
        powers.append(mm(powers[-1],K))
    # Three words iid conditional on one chosen heat bath class.
    weights=defaultdict(F)
    for x in states:
        for i in [eye]*len(rows)+rows:
            for a,b,c in it.product(states,repeat=3):
                weights[a,b,c]+=i[x][a]*i[x][b]*i[x][c]/(2*n*len(rows))
    assert sum(weights.values())==1
    for a,b,c in weights:
        assert weights[a,b,c]==weights[c,b,a]==weights[b,a,c]
    W=product(eye,[J,powers[t],J])
    tau=F(2,5)
    for H in [1,2,7,t]:
        cov=defaultdict(F)
        for (a,b,c),p in weights.items():
            for d in states:
                cov[a,b,d]+=p*powers[H-1][c][d]
        assert sum(cov.values())==1
        for a,b in pairs:
            assert sum(cov[a,b,d] for d in states)==K[a][b]/n
            assert sum(cov[a,d,b] for d in states)==powers[H][a][b]/n
            assert sum(cov[d,a,b] for d in states)==powers[H][a][b]/n
        best=[None]+[sum(powers[h][a][b]*tv(W[a],W[b]) for a,b in pairs)/(2*n)
                      for h in range(1,H+1)]
        assert best[1]<=2*best[-1]
        scores=[]
        for ell in [0,1]:
            excess=F(0)
            for (a,b,d),p in cov.items():
                for U,R in it.product([0,1],repeat=2):
                    u=(a,b)[U]
                    picked=(u,d)[ell^R]
                    sign=[(-1)**(R+U+ell+(W[a][y]<W[b][y])) for y in states]
                    # Contamination can depend on the unordered address.
                    junk=J[(record[u]+record[d])%n]
                    value=tau*dot(W[picked],sign)+(1-tau)*dot(junk,sign)
                    excess+=value*p/8
            assert excess==tau*best[1]/2
            scores.append(str(excess))
        log(case="third word",states=n,record=record,lag=H,excess=scores,
            optimal=str(best[1]),average_tv=str(2*best[-1]))

    def signed_value(G):
        # Expected sign of U times the equality test after kernel G.
        return sum(G[x][x]-dot(R[x],tuple(y[x] for y in G))
                   for x in states for R in rows)/(n*len(rows))

    gap=signed_value(powers[t])
    for s,l in [(1,2),(2,3),(3,3)]:
        L=2**l-1
        tail=t-2*l*s
        A=product(eye,[powers[s],J,powers[s],J])
        U0=powers[2*s]
        E=add(U0,A,-1)
        rem=product(eye,[E]*l)
        expected=(gap-signed_value(mm(rem,powers[tail])))/(4*L)
        assert abs(expected-gap/(4*L))<=norm(rem)/(2*L)
        H=1+(2*l-1)*s
        estimates=[]
        for h in [H,H+1,t]:
            excess=F(0)
            for i in range(l):
                p=(2*l-2*i-1)*s
                b=h-p-1
                assert b>=0 and mm(powers[p+1],powers[b])==powers[h]
                P=product(eye,[J,powers[s],J])
                for config in it.product([0,1],repeat=i):
                    last=product(eye,[A if x else U0 for x in config]+[powers[tail]])
                    first=product(eye,[powers[p],P,last])
                    second=product(eye,[powers[b],P,last])
                    checks=[]
                    for ell in [0,1]:
                        bias=F(0)
                        for R,U in it.product([0,1],repeat=2):
                            if R==ell:
                                C=first if U==0 else mm(avg(rows),first)
                            else:
                                C=second
                            accept=sum(C[x][x] for x in states)/n
                            bias+=(-1)**(ell+R+U+sum(config))*(2*accept-1)/8
                        checks.append(bias)
                    assert checks[0]==checks[1]
                    excess+=checks[0]/L
            assert excess==expected
            estimates.append(str(excess))
        log(case="two prefix lengths",states=n,record=record,s=s,l=l,gap=str(gap),
            lags=[H,H+1,t],bias=estimates[0],cases=len(estimates),branches=L)


if __name__=="__main__":
    test([[0,0,1,1],[0,1,1,2]],[0,1,2,2])
    test([[0,0,1],[0,1,1]],[0,0,1])
    test([[0,0,1,2],[0,1,1,2]],[0,1,1,1])
    test([[0,0,1],[0,1,1]],[0,0,0])
    test([[0,1,2]],[0,1,2])
    gap=1+sum(x*math.log2(x) for x in (.3,.7))
    assert gap-.005>.11
    for h in (1,1.3,1e3):
        for e in [-.005,.005]:
            threshold=math.floor(128*(h+e+.06))
            assert 128*(h+.005)<threshold-1<threshold+1<128*(h+.11)
    log(case="entropy threshold",min_gap=round(gap,6),tests=6)
