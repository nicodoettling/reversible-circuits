"""Exact signed location-histogram comparisons. Numerical entropy checks."""
from fractions import Fraction as Q
import itertools as it
import json
import math
from collections import defaultdict
from erasure import eye, linear, projects, product

def emit(**obj):
    print(json.dumps(obj))

def entropy(row):
    return sum(-float(p)*math.log(float(p)) for p in row.values() if p)
def diff(a,b):
    return {i:a.get(i,0)-b.get(i,0) for i in a.keys()|b.keys()
            if a.get(i,0)!=b.get(i,0)}
def l1(a):
    return sum(abs(x) for x in a.values())

def lifted(L,probs,bits,lags,track=True):
    # Dynamic programming from each starting state.
    n=len(L[0])
    rows=[{(x,0):Q(1)} for x in range(n)]
    values=[rows]
    for _ in range(lags):
        nxt=[]
        for row in rows:
            new=defaultdict(Q)
            for (x,c),p in row.items():
                for h,pp,add in zip(L,probs,bits):
                    for y,q in enumerate(h[x]):
                        if q:
                            new[y,c+add*int(track)]+=p*pp*q
            assert sum(new.values())==1
            nxt.append(dict(new))
        rows=nxt
        values.append(nxt)
    return values

def binom(n,p):
    return [math.comb(n,r)*p**r*(1-p)**(n-r) for r in range(n+1)]

def hybrid(K,P,L,bits,T,h,j):
    # Record the first j labels, sample the rest independently.
    n=len(K)
    pi=sum(b*p for b,p in zip(bits,P))
    H=lifted(L,P,bits,j)[-1]
    G=lifted([K],[1],[0],T-j)[-1]
    z=defaultdict(Q)
    for x,row in enumerate(H):
        for (u,c),p in row.items():
            for (y,_),q in G[u].items():
                for s,t in enumerate(binom(h-j,pi)):
                    z[x,y,c+s]+=p*q*t/n
    assert sum(z.values())==1
    return dict(z)

def test():
    R=[projects(x) for x in ([[0,1],[2]],[[0],[1,2]],[[0,2],[1]])]
    assert product(*R[:2])!=product(*reversed(R[:2]))
    I=eye(3)
    probs=[Q(1,3)]*3
    bits=[0,0,1]
    pi=Q(1,3)
    L=[linear((Q(1,2),I),(Q(1,2),r)) for r in R]
    K=linear(*list(zip(probs,L)))
    V=lifted([K],[Q(1)],[0],12)
    B=[linear((Q(1,3),I),(Q(2,3),r)) for r in R]
    U=lifted(B,probs,bits,12)
    comparisons=0
    for A in [U,V]:
        e=[sum(map(entropy,a))/3 for a in A]
        increments=[b-a for a,b in it.pairwise(e)]
        for a,b in it.pairwise(increments):
            assert b<=a+1e-12
        for t,delta in enumerate(increments):
            val=sum(q*r[a][b]*l1(diff(A[t][a],A[t][b]))**2/3 for q,r in zip(probs,R)
                    for a,b in it.product(range(3),repeat=2))
            assert float(val)<=24*delta+1e-12
            comparisons+=1
    emit(check="lifted and ordinary entropy gradients",states=3,lags=12,
         tests=comparisons,numerical_tolerance=1e-12)
    checks=terms=0
    for T in (1,3,7):
        for h in range(1,T+1):
            old=hybrid(K,probs,L,bits,T,h,0)
            for j in range(1,h+1):
                new=hybrid(K,probs,L,bits,T,h,j)
                z=defaultdict(Q)
                for m,pm in enumerate(binom(j-1,Q(1,4))):
                    for r,bit,p in zip(R,bits,probs):
                        for a,b in it.product(range(3),repeat=2):
                            if a==b or not r[a][b]:continue
                            f=diff(U[j-1-m][a],U[j-1-m][b])
                            g=diff(V[T-j][a],V[T-j][b])
                            for (x,c),t in f.items():
                                for (y,_),v in g.items():
                                    for s,u in enumerate(binom(m+h-j,pi)):
                                        w=-pm*p*r[a][b]*t*v*u/12
                                        z[x,y,c+s+bit]+=w
                                        z[x,y,c+s]-=w*(1-pi)
                                        z[x,y,c+s+1]-=w*pi
                                        terms+=1
                assert not diff(diff(new,old),z)
                old=new
                checks+=1
    emit(check="exact signed edge expansion including independent holds",
         states=3,group_sizes=[2,1],clocks=[1,3,7],comparisons=checks,terms=terms)
def scales():
    checks=0
    for p in map(Q,("1/19","2/9","1/2","4/5","1")):
        for m in range(50):
            w=binom(m,p)
            v=binom(m+1,p)
            assert all(a==b*k/((m+1)*p) for k,(a,b) in enumerate(zip([0]+w,v)))
            assert sum(map(abs,[a-b for a,b in zip([0]+w,v)]))**2<=(1-p)/((m+1)*p)
            checks+=1
    emit(check="exact multinomial one-increment identity and bound",checks=checks)
    counts=0
    for h in range(1,50):
        for j in range(1,h+1):
            b=binom(j-1,Q(1,4))
            assert sum(x/(j-r) for r,x in enumerate(b))<=Q(4,3*j)
            assert sum(x/(h-j+1+r) for r,x in enumerate(b))<=Q(4,h)
            counts+=1
    emit(check="reciprocal moments of reserved holds",exact=True,counts=counts)

if __name__=="__main__":
    test()
    scales()
