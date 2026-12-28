"""Exact noncommuting matrix checks of the sequential erasure and recovery."""
import itertools
import json
import math
from fractions import Fraction as Q
import functools

def matrix(rows):
    return tuple(tuple(map(Q,row)) for row in rows)
def eye(n):
    return matrix([[i==j for j in range(n)] for i in range(n)])
def projects(blocks):
    n=sum(map(len,blocks))
    return matrix([[next((Q(1,len(a)) for a in blocks if i in a and j in a),0) for i in range(n)] for j in range(n)])
def linear(*terms):
    return tuple(tuple(sum(c*m[i][j] for c,m in terms) for j in range(len(terms[0][1]))) for i in range(len(terms[0][1])))
@functools.lru_cache(maxsize=16384)
def product(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
def mult(*matrices):
    return functools.reduce(product,matrices)
def norm(row):
    return sum(map(abs,row))

def check(k,L,T,R,S,E):
    n=len(E)
    I=eye(n)
    K=linear((Q(1,2),I),(Q(1,4),R),(Q(1,4),S))
    assert product(K,E)!=product(E,K)
    D=linear((1,I),(-1,E))
    drift=linear((1,I),(-1,R))
    power=[I]
    for _ in range(T+k*L):power.append(product(power[-1],K))
    h=[product(power[j],D) for j in range(L)]
    rho=max(sum(norm(H[i]) for H in h)/L for i in range(n))
    budget=[0]*n
    lists=0
    for wait in itertools.product(range(L),repeat=k):
        p=power[T]
        total=[]
        used=0
        for t in wait:
            used+=t
            total.append((1,mult(p,power[t],E,power[k*L-used])))
            p=product(p,h[t])
        tail=product(p,power[k*L-used])
        assert linear(*total,(1,tail))==power[-1]
        for j in range(n):budget[j]+=norm(tail[j])
        signed=[]
        for flags in itertools.product((0,1),repeat=k):
            if not any(flags):continue
            u=power[T]
            since=0
            for mark,t in zip(flags,wait):
                since+=t
                if mark:
                    u=mult(u,power[since],E)
                    since=0
            signed.append(((-1)**(sum(flags)-1),product(u,power[k*L-used+since])))
        assert len(signed)==2**k-1
        assert product(drift,linear(*signed,(1,tail)))==product(drift,power[-1])
        lists+=1
    assert max(budget)<=lists*rho**k
    print(json.dumps(dict(k=k,L=L,T=T,lists=lists,rho=str(rho),rho_lt_one=rho<1,
                          bound=str(rho**k),largest_mean=str(max(budget)/lists))))
def main():
    R=projects([[0,1],[2,3]])
    S=projects([[0],[1,2],[3]])
    for E in [R,S,product(S,R)]:
        for k,L in [(1,1),(2,5),(3,6),(4,4)]:
            check(k,L,3,R,S,E)
    count=0
    for r in range(1,31):
        for d in (1,7,9,83):
            for degree in range(r):
                assert sum((-1)**(j-1)*math.comb(r,j)*(11+j*d)**degree for j in range(1,r+1))==11**degree
                count+=1
    print(json.dumps(dict(kind="finite differences",checks=count)))
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    main()
