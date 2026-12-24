"""Exact comparisons of one-step and remote order using a list and a square."""
from collections import Counter
import itertools as it
from fractions import Fraction as F
from check_selector import avg,dot,heat,log,mm


def test(record):
    layers=[[0,0,1,1],[0,1,1,1],[0,1,2,2]]
    n=len(record)
    states=range(n)
    I=heat(tuple(states))
    R=heat(record)
    K=avg([I,avg([heat(row) for row in layers])])
    T=5
    k=[I]
    for _ in range(10):
        k.append(mm(k[-1],K))
    A=range(max(record)+1)
    triples=list(it.product(A,repeat=3))
    pairs=list(it.product(A,repeat=2))
    filled=mm(R,k[T])
    def P(a,c):
        return sum(filled[record.index(a)][y] for y in states if record[y]==c)
    def law(H):
        d=Counter()
        for x,y in it.product(states,repeat=2):
            d[record[x],record[y]]+=k[H][x][y]/n
        return d
    def swap(v):
        a,b,c=v
        return b,a,c
    L=len(A)+1
    def slots(u):
        return list(A)+[u]
    edge=law(1)
    ordinary={(a,b,c):edge[a,b]*P(a,c) for a,b,c in triples}
    f={v:int(ordinary[v]>ordinary[swap(v)]) for v in triples}
    def h(u,j,c):
        return f[u,j,c]-f[j,u,c]
    g=sum(q*h(*v) for v,q in ordinary.items())
    def dr(u,v,j):
        return sum((P(u,c)-P(v,c))*h(u,j,c) for c in A)
    def sign(u,v,c):
        return sum(dr(u,v,j)*h(u,j,c) for j in slots(u))/(2*L)
    score={(u,v,c):(sign(u,v,c)-sign(v,u,c))/2 for u,v,c in triples}
    for u,v in pairs:
        assert sum((P(u,c)-P(v,c))*score[u,v,c] for c in A)>=0
    for H in (1,2,5,10):
        m=law(H)
        coupled=Counter()
        for layer in [I]*len(layers)+[heat(x) for x in layers]:
            for x,a,b,q,v in it.product(states,repeat=5):
                coupled[record[a],record[b],record[v]]+=(
                    layer[x][a]*layer[x][b]*layer[x][q]*k[H-1][q][v]/(2*n*len(layers)))
        assert all(coupled[a,b,v]==coupled[b,a,v] for a,b,v in triples)
        assert all(sum(coupled[a,b,v] for b in A)==m[a,v] for a,v in pairs)
        assert sum(coupled[a,b,v]*dr(a,v,b) for a,b,v in triples)==g
        mean=sum(m[u,v]*P(u,c)*score[u,v,c] for u,v,c in triples)
        assert mean>=g*g/(4*L)
        # Reweight the pair non-uniformly, bias the continuation by a pair-specific amount.
        rate={(u,v):F(1+((u+v)%2),4) for u,v in pairs}
        extra=F(1,2*len(pairs))
        alt={(u,v,c):(m[u,v]/2+extra)*((1+rate[u,v])*P(u,c)+(1-rate[u,v])*P(v,c))/2
             for u,v,c in triples}
        assert sum(alt.values())==1
        theta=F(1,8)
        gain=(sum(alt[v]*score[v] for v in triples)/2-theta*g*g/(16*L))/2
        assert gain>=theta*g*g/(32*L)
        # A symmetric law, regardless of ties, has mean sign zero.
        assert sum((alt[v]+alt[swap(v)])*score[v] for v in triples)==0
        # The raw joint law can differ from the fresh filling.
        actual=Counter()
        for a,b,c in it.product(states,repeat=3):
            actual[record[a],record[b],record[c]]+=k[H][a][b]*k[T][a][c]/n
        error=sum(abs(actual[u,v,c]-m[u,v]*P(u,c)) for u,v,c in triples)/2
        log(case="pair score",record=record,spacing=H,local=str(g),far=str(mean),
            signed_gain=str(gain),raw_error=str(error))


def list_size():
    for n in (26,32,100):
        M=2*n**4+5
        d=n*(n-1)*(n-2)//2
        assert (n*M)**12*(n*M*d)**12<=(M*d)**24
        log(case="slot bound",width=n,gates=d,length=M)


if __name__=="__main__":
    for r in ([0,1,2,3],[0,1,1,2],[0,0,0,1],[0,0,0,0]):
        test(r)
    list_size()
