"""Exact checks for uniform layer randomization and logspace projections."""
from collections import Counter
import json
from itertools import product, permutations

def row(test,**fields):
    print(json.dumps(dict(test=test,**fields),sort_keys=True))

def mul(*p):
    return tuple(apply(p,i) for i in range(len(p[0])))

def apply(p,i):
    for g in reversed(p):i=g[i]
    return i

def inv(g):
    return tuple(g.index(j) for j in range(len(g)))

def comm(g,h):
    return mul(g,h,inv(g),inv(h))

def cyc(n,*xs):
    arr=list(range(n))
    for i,x in enumerate(xs):arr[x]=xs[(i+1)%len(xs)]
    return tuple(arr)

def masks(n):
    S=list(permutations(range(n)))
    H=[r for r in S if max(r[:n//2])<n//2]
    A=[r for r in S if r[0]==0]
    checks=0
    for g in S:
        ans=g[0]<n//2
        expected={r for r in S if (r[0]<n//2)==ans}
        actual=Counter(mul(b,g,inv(a)) for a,b in product(A,H))
        assert set(actual)==expected and len(set(actual.values()))==1
        left={mul(b,g) for b in H}
        assert (left==expected)==(n==2)
        checks+=len(A)*len(H)
    row('endpoint_masks',n=n,totals=len(S),cases=checks,uniform_only_left=n==2)
    if n<=4:
        g,h=S[0],S[-1]
        dist=Counter()
        for a,b,m in product(A,H,S):
            g1,g2=mul(m,g,inv(a)),mul(b,h,inv(m))
            dist[g1,g2]+=1
        assert len(dist)==len(S)**2//2 and len(set(dist.values()))==1
        row('two_layers',n=n,lists=len(dist),multiplicity=next(iter(dist.values())))

def tests():
    n=5
    i=tuple(range(n))
    for label,a,b in [('three',cyc(n,0,1,2),cyc(n,0,3,4)),('five',cyc(n,0,1,2,3,4),cyc(n,0,2,4,3,1))]:
        c=comm(a,b)
        assert sum(x!=y for x,y in enumerate(c))==(3 if label=='three' else 5)
        assert mul(*([c]*(3 if label=='three' else 5)))==i
        for g,h in product((i,a),(i,b)):
            assert comm(g,h)==(i if i in (g,h) else c)
        row('commutator',kind=label,result=c)

def forest(width,layers):
    # All layered maps from width many states to width many states.
    vertices=list(range(width*(layers+1)))
    ports=[[i] for i in vertices]
    edges={}
    for i in range(width*layers):
        for j in range(width):
            y=(i//width+1)*width+j
            a=len(vertices)+2*len(edges)
            ports[i].append(a)
            ports[y].append(a+1)
            edges[i,j]=(a,a+1)
    D=len(vertices)+2*len(edges)
    n=D+2
    R=list(range(n))
    I=tuple(R)
    for group in ports:
        for i,p in enumerate(group):
            R[p]=group[(i+1)%len(group)]
    s,t=0,width*layers
    sigma=cyc(n,t,D+1)
    target=comm(cyc(n,t,D),sigma)
    accepted=0
    for fs in product(range(width),repeat=width*layers):
        E=list(I)
        for i,j in enumerate(fs):
            a,b=edges[i,j]
            E[a],E[b]=b,a
        P=mul(R,E)
        x=s
        for a in range(layers):x=(a+1)*width+fs[x]
        s1,seen=s,set()
        for j in range(D):
            seen.add(comm(cyc(n,s1,D),sigma))
            s1=P[s1]
        assert seen<={I,target}
        assert (target in seen)==(x==t)
        accepted+=int(x==t)
    row('forests',width=width,layers=layers,ports=D,accepted=accepted,total=width**(width*layers))

for n in (2,4):
    masks(n)
tests()
for shape in [(2,1),(2,2),(2,4),(3,1),(3,2)]:forest(*shape)

