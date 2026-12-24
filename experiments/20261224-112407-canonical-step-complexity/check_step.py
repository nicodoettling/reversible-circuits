"""Exact tests of the counting reduction. Standard library only."""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial as fac, prod
import json


def emit(topic, **data):
    print(json.dumps({"test":topic, **data}, sort_keys=True))


def gates(v, edges, t, s, j=None, total=False):
    """Use controls 0..v-1 for vertices, then one per arc, then private wires."""
    incidence=[[] for _ in range(v)]
    for i,(a,b) in enumerate(edges):
        assert a<b
        incidence[a].append(v+i)
        incidence[b].append(v+i)
    p=v+len(edges)
    k=p+v*(t+s)
    b,c,h=k+v*(t+s),k+v*(t+s)+1,k+v*(t+s)+2
    data=[[] for _ in range(v)]
    for u in range(v):
        assert t>=len(incidence[u])
        for a in range(-s,t):
            if 0<=a<len(incidence[u]):
                other=incidence[u][a]
            else:
                other=p
                p+=1
            data[u].append((u,other,k))
            k+=1
    flat=sum(data,[])
    if j is None:
        return flat
    anchor=[(u,b,h) for u in range(v)]
    marker=(b,c,h)
    lead=[marker]*(len(flat)+2-j)
    if total:
        return lead+sum(([anchor[u]]+data[u]+[anchor[u]] for u in range(v)),[])
    return lead+sum(([a,a] for a in anchor),[])+[marker]*j+flat


def extensions(word):
    # Dynamic programming over ideals with explicit predecessor masks.
    last={}
    prev=[]
    for i,g in enumerate(word):
        assert len(set(g))==3
        mask=0
        for w in g:
            if w in last:
                mask|=1<<last[w]
            last[w]=i
        prev.append(mask)
    @lru_cache(None)
    def count(A):
        if not A:
            return 1
        z=A
        n=0
        while z:
            p=z&-z
            if not (prev[p.bit_length()-1]&A):
                n+=count(A-p)
            z-=p
        return n
    ans=count((1<<len(word))-1)
    count.cache_clear()
    return ans


def independent_count(v,edges):
    from itertools import permutations
    return sum(all(w.index(a)<w.index(b) for a,b in edges)
               for w in permutations(range(v)))


def recover(v,edges,t):
    N=v*t
    z=N*v
    value=Q(0)
    for s in range(z+1):
        m=N+v*s
        e=extensions(gates(v,edges,t,s))
        denominator=prod(a+s*b for a in range(1,N+1) for b in range(1,v+1))
        value+=Q(e*fac(s)**v,fac(m))*denominator*prod(
            Q(-t-j,s-j) for j in range(z+1) if j!=s)
    scale=prod((a-t*b if a!=t*b else b) for a in range(1,N+1) for b in range(1,v+1))
    value*=Q(fac(v)*((-1)**(t-1)*fac(t-1))**v,scale)
    answer=independent_count(v,edges)
    assert value==answer
    emit("pole",vertices=v,edges=edges,t=t,s_max=z,count=answer)


def padding(v,edges,t,s):
    e=extensions(gates(v,edges,t,s))
    m=v*(t+s)
    W=[gates(v,edges,t,s,j) for j in range(m+1)]
    f=gates(v,edges,t,s,0,True)
    assert extensions(f)==1
    assert all(Counter(w)==Counter(f) for w in W)
    assert not {t for a,b,t in f}&{c for a,b,t in f for c in (a,b)}
    profile=[extensions(w) for w in W]
    assert sum((-1)**(m-j)*comb(m,j)*x for j,x in enumerate(profile))==e
    emit("padding",vertices=v,edges=edges,t=t,s=s,profile=profile,count=e)


def test_ratio(a,b,u,v,q):
    # u,v are the rows corresponding to two distinct records in columns a,b.
    # q is the 2 by 2 matrix of symmetric edge masses.
    U=[q[0][0]*x for x in u]
    V=[q[1][1]*y for y in v]
    W=[q[0][1]*(x+y) for x,y in zip(u,v)]
    det=U[0]*V[1]-U[1]*V[0]
    assert det>0
    alpha=(W[0]*V[1]-W[1]*V[0])/det
    beta=(U[0]*W[1]-U[1]*W[0])/det
    assert alpha/beta*U[1]/V[0]==Q(b,a)
    columns=[]
    for x,y in (tuple(zip(u,v)) + ((sum(u),sum(v)),)):
        assert 0<x+y<2
        left=x/(x+y)
        right=(1-x)/(2-x-y)
        if left==right:
            assert x==y
            columns.append(None)
        else:
            mass=(1-2*right)/(left-right)
            columns.append((mass*left,mass*(1-left)))
    for i in (0,1):
        if columns[i] is None:
            columns[i]=tuple(x-y for x,y in zip(columns[2],columns[1-i]))
    assert columns[:2]==list(zip(u,v))
    assert columns[1][0]/columns[0][1]==Q(b,a)
    return det


def native(n):
    # All four-letter representatives of the identity, exactly. Products act
    # rightmost first. Group two-letter tables by inverse to sum a single fiber.
    G=[(a,b,c) for a,b in combinations(range(n),2) for c in range(n) if c not in (a,b)]
    def truth(g):
        a,b,c=g
        return tuple(x^(((x>>a)&(x>>b)&1)<<c) for x in range(1<<n))
    tables={g:truth(g) for g in G}
    def compose(g,h):
        return tuple(g[i] for i in h)
    pairs=defaultdict(list)
    for g,h in product(G,repeat=2):
        pairs[compose(tables[g],tables[h])].append((g,h))
    f=Counter()
    for x,y in product(G,repeat=2):
        for z,t in pairs[compose(tables[y],tables[x])]:
            w=(x,y,z,t)
            record=tuple(tuple(g for g in w if i in g) for i in range(n))
            f[record]+=1
    N=sum(f.values())
    if n<=4:
        assert N==sum(compose(tables[x],tables[y])==compose(tables[t],tables[z])
                      for x,y,z,t in product(G,repeat=4))
    sizes=Counter(f.values())
    checks=0
    for a,b in product(sizes,repeat=2):
        assert a+b<N
        for lag in (1,2,64):
            p=Q(1,2**lag)
            u=[p+(1-p)*a/N,(1-p)*b/N]
            v=[(1-p)*a/N,p+(1-p)*b/N]
            q=[[Q(a,2*N)*(1+Q(a,N)),Q(a*b,2*N*N)],
               [Q(a*b,2*N*N),Q(b,2*N)*(1+Q(b,N))]]
            test_ratio(a,b,u,v,q)
            checks+=1
    emit("native",n=n,slots=4,times=[1,2,64],representatives=N,
         record_sizes=dict(sizes),ratios=checks)


if __name__=="__main__":
    for v in (1,2,3):
        arcs=list(combinations(range(v),2))
        for mask in range(1<<len(arcs)):
            edges=[e for i,e in enumerate(arcs) if mask>>i&1]
            t=max([1]+[sum(j in e for e in edges) for j in range(v)])
            recover(v,edges,t)
            padding(v,edges,t,0)
            padding(v,edges,t,1)
    recover(4,[(0,1),(2,3)],1)
    recover(3,[(0,1),(0,2)],3)
    for n in (3,4,6):
        native(n)
    # Equal first column, unequal second column, then the reverse.
    for u,v in (([Q(1,4),Q(1,4)],[Q(1,4),Q(1,2)]),
                ([Q(1,2),Q(1,4)],[Q(1,4),Q(1,4)])):
        q=[[Q(1,4),Q(1,12)],[Q(1,12),Q(1,4)]]
        assert test_ratio(1,1,u,v,q)==Q(1,256)
    emit("tied singleton",checks=2)
