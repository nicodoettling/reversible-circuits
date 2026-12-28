"""Exact independent checks of the address and mask algebra."""
from itertools import product, permutations
from collections import Counter, defaultdict
from fractions import Fraction as Q
import json

def emit(**v):
    print(json.dumps(v,sort_keys=True))

def wiring(t,h,c):
    for i,b in product(range(3),range(2)):
        yield ((i,b,t),((i+1)%3,b^(1^h,c^h,1)[i],t))

def cycles(edges):
    nbr=defaultdict(set)
    for u,v in edges:
        assert u!=v
        nbr[u].add(v);nbr[v].add(u)
    assert all(len(a)==2 for a in nbr.values())
    todo=set(nbr);counts=Counter()
    while todo:
        cc=todo.pop();front={cc};n=0
        while front:
            u=front.pop();n+=1
            v=todo&nbr[u]
            front.update(v);todo.difference_update(v)
        counts[n]+=1
    return counts

def switch():
    D=range(4);trials=0
    for flags in product(range(2),repeat=len(D)):
        rho=sum(Q((-1)**x,len(D)) for x in flags)
        for c in range(2):
            edges=[e for t in D for e in wiring(t,flags[t],c)]
            assert cycles(edges)==({6:len(D)} if c else {3:2*len(D)})
            for p,q in product([Q(i,6) for i in range(7)],repeat=2):
                def disagree(edge):
                    (i,b,t),(j,d,r)=edge
                    a,x=(p,q)[b],(p,q)[d]
                    return a*(1-x)+x*(1-a)
                mid=[e for e in edges if e[0][0]==1]
                triple=sum(map(disagree,edges))/len(edges)
                single=sum(map(disagree,mid))/len(mid)
                C=p+q-2*p*q;W=p*(1-p)+q*(1-q)
                base=(2*C+W)/3+rho*(C-W)/6
                assert triple-base==(2*c-1)*rho*(p-q)**2/6
                assert single-(C+W)/2==(2*c-1)*rho*(p-q)**2/2
                trials+=1
    emit(test="switch imbalance and all components",cells=len(D),trials=trials)

def group():
    perm=list(permutations(range(3)))
    def chi(g):return sum(i>j for a,i in enumerate(g) for j in g[a+1:])%2
    def times(f,g):return tuple(f[k] for k in g)
    H=[v for v in perm if not chi(v)]
    reps=[(0,1,2),(1,0,2)]
    count=0
    for u in perm:
        out=[]
        for i,b,d,v in product(range(3),range(2),range(2),H):
            t=times(reps[d],v)
            if i==1:t=times(u,t)
            out.append(((i,b,t),((i+1)%3,b^(1^d,d,1)[i],t)))
        want=[e for t in perm for e in wiring(t,chi(t),chi(u))]
        assert sorted(out)==sorted(want) and len(set(out))==len(out)
        assert cycles(out)==({6:6} if chi(u) else {3:12})
        count+=len(out)
    emit(test="group switch with identical pre-existing vertices",group="S3",edges=count)

def addition():
    # Rectangular domain. All uniform random functions, all ordered query pairs.
    n,m=2,3
    dom=list(product(range(n),range(m)))
    samples=Counter();total=0
    for f,g,h in product(product(range(n),repeat=m),product(range(m),repeat=n),product(range(n),repeat=m)):
        z=[]
        for x,y in dom:
            u=(x+f[y])%n
            v=(y+g[u])%m
            z.append(((u+h[v])%n,v))
        assert set(z)==set(dom)
        for i,j in permutations(range(n*m),2):samples[i,j,z[i],z[j]]+=1
        total+=1
    low=Q(1-1/n)/(n*m)**2
    checks=0
    for i,j in permutations(range(n*m),2):
        for a,b in permutations(dom,2):
            if a[1]!=b[1]:
                assert Q(samples[i,j,a,b],total)>=low
                checks+=1
    emit(test="three rectangular additions",sizes=[n,m],permutations=total,transcript_pairs=checks)
switch()
group()
addition()
