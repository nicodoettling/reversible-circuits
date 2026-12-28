"""Execution-order words and exact four-slot refills for the counting reduction."""
from fractions import Fraction as Q
from math import gcd,isqrt
from itertools import product,combinations,permutations
def B(L):
    U=[[0]*L for _ in range(L)]
    for s in range(-3,L):
        C=range(max(s,0),min(s+4,L))
        for i,j in product(C,repeat=2):
            U[i][j]+=12*(i==j)-12//len(C)
    return U

def sub(L,a):
    U=B(L)
    return [[U[i][j]+(a*U[i][-j-1] if 2*j!=L-1 else 0) for j in range((L+(a==1))//2)] for i in range((L+(a==1))//2)]

def characteristic(B):
    n=len(B);V=[[int(i==j) for j in range(n)] for i in range(n)]
    p=[1]
    for k in range(1,n+1):
        V=[[sum(a*b for a,b in zip(u,v)) for v in zip(*V)] for u in B]
        c=sum(V[i][i] for i in range(n))
        assert not c%k
        p.append(-c//k)
        for i in range(n):V[i][i]+=p[-1]
    return p
from native import letter,check_unique,polynomial,newlayout
from sparse import emit,commute
from functools import lru_cache
from collections import Counter

def layout(v,edges,lengths,extra=7):
    """First, distinguish the graph and its common barrier.
    The chain uses periodic labels with period 16; the pin of each token
    is shared by the two enclosing readers. Each zone of length L uses
    L+1 backbone letters plus one interleaved letter and 4 ordinary steps.
    """
    assert set(sum((tuple(t) for t in edges),()))==set(range(v))
    f=newlayout()
    X=[letter(f(),f(),f()) for _ in range(v)]
    z=f()
    letters=X+[letter(z,X[i][0],X[j][0]) for i,j in edges]
    guard=letter(f(),z,f())
    check_unique(letters+[guard])
    backbone=[guard];regions=[]
    chain=[f() for _ in range(16)]
    inp=[f() for _ in chain]
    # The same token names can be reused since no 4-window
    # ever meets two of the intervals or both pairs of enclosing gates.
    token=letter(f(),f(),f())
    def extend(pin=False):
        k=(len(backbone)-1)%len(chain)
        backbone.append(letter(chain[k],backbone[-1][0],token[0] if pin else inp[k]))
    for _ in range(6):extend()
    for L in lengths:
        assert L>=6
        extend(True)
        regions.append((len(letters)+len(backbone),L))
        for _ in range(L-1):extend()
        extend(True)
        for _ in range(4):extend()
    for _ in range(extra):extend()
    return tuple(letters),tuple(backbone),token,regions

def word(core,post,token,regions,x):
    w=list(core)+list(post)
    for (i,L),g in zip(reversed(regions),reversed(x)):
        assert 0<=g<L
        w.insert(i+g,token)
    return tuple(w)

def graph_orders(core):
    def rec(remaining):
        if not remaining:yield ();return
        for i,u in enumerate(remaining):
            if all(commute(u,v) for v in remaining[:i]):
                for tail in rec(remaining[:i]+remaining[i+1:]):
                    yield (u,)+tail
    yield from rec(core)

@lru_cache(None)
def options(part):
    assert len(set(part))==4
    expected=check_unique(part)
    # Exact on the whole alphabet by the weight-two and DAG lemma.
    ans={a for a in permutations(part) if polynomial(a)==expected}
    legal={a for a in permutations(part)
           if all(commute(g,h) or a.index(g)<a.index(h) for g,h in combinations(part,2))}
    assert ans==legal
    return tuple(ans)

def verify(v,edges,L,extra=17):
    core,post,token,regions=layout(v,edges,L,extra)
    exts=list(graph_orders(core))
    # independent poset enumeration by checking vertex precedences on permutations
    if len(core)<=9:
        expected={a for a in permutations(core)
                 if all(a.index(core[i])<a.index(core[k+v]) and a.index(core[j])<a.index(core[k+v]) for k,(i,j) in enumerate(edges))}
        assert expected==set(exts)
    # for the prefix, fix all tokens. for the rest, vary every token but
    # keep the graph fixed. No window can depend on both choices.
    first=(0,)*len(L)
    graph_windows={}
    size,count=0,0
    for q in range(2):
        labels=exts if q==0 else exts[:1]
        for c in labels:
            for x in ([first] if q==0 else product(*map(range,L))):
                w=word(c,post,token,regions,x)
                for i in (range(len(c)) if q==0 else range(len(c),len(w)-3)):
                    size+=1
                    local=options(w[i:i+4])
                    ts={w[:i]+a+w[i+4:] for a in local}
                    if q==0:
                        old=c[:i],c[i+4:]
                        key=(i,old)
                        if key not in graph_windows:
                            graph_windows[key]=set()
                        graph_windows[key].add(c)
                        assert ts=={word(b,post,token,regions,x) for b in exts if (b[:i],b[i+4:])==old}
                    else:
                        expected={w}
                        for j,((start,ln),a) in enumerate(zip(regions,x)):
                            if i<=start+j+a<i+4:
                                assert expected=={w}
                                for t in range(ln):
                                    if i<=start+j+t<i+4:
                                        expected.add(word(c,post,token,regions,x[:j]+(t,)+x[j+1:]))
                        assert ts==expected
                    count+=len(local)
    emit(test="layout",v=v,edges=edges,lengths=L,extensions=len(exts),
         slots=len(w),width=len(set().union(*map(set,w))),windows=size,refills=count,classes=options.cache_info().currsize)

def mul(A,u):
    return [sum(x*y for x,y in zip(row,u)) for row in A]

def solve(A,y):
    # Q system, optional redundant rows
    V=[list(map(Q,row))+[Q(b)] for row,b in zip(A,y)]
    n=len(V[0])-1
    for j in range(n):
        i=next(i for i in range(j,len(V)) if V[i][j])
        V[j],V[i]=V[i],V[j]
        V[j]=[z/V[j][j] for z in V[j]]
        for k,r in enumerate(V):
            if k!=j and r[j]:V[k]=[a-r[j]*b for a,b in zip(r,V[j])]
    assert all(not any(r) for r in V[n:])
    return [r[-1] for r in V[:n]]

def eig():
    p=characteristic(sub(6,-1))
    q=characteristic(sub(6,1))
    assert p==[1,-102,3156,-26640] and q==[1,-78,1494,0]
    assert all(((x-102)*x*x+3156*x-26640)%7 for x in range(7))
    V=[[1]+[0]*5]
    for _ in range(5):V.append(mul(B(6),V[-1]))
    assert len(solve(V,[0]*6))==6
    emit(test="spectrum",length=6,scaled=B(6),odd=p,even=q,
         cyclic=True,cubic_mod_7=[((x-102)*x*x+3156*x-26640)%7 for x in range(7)])

def graphscaled(core):
    # 12 times the sum over all nonwrapping windows of Id - R on core
    ext=list(graph_orders(core))
    A=[[0]*len(ext) for _ in ext]
    for k,u in enumerate(ext):
        for i in range(len(core)):
            cls=[j for j,z in enumerate(ext) if z[:i]==u[:i] and z[i+4:]==u[i+4:]]
            for j in cls:A[k][j]+=12*(j==k)-Q(12,len(cls))
    return A

def smallcheck(v,edges,k,T):
    core,post,token,regions=layout(v,edges,[6]*k)
    A=graphscaled(core)
    G=B(6)
    w=len(core)+len(post)+k-3
    c=24*w
    # Compressed generator on functions of sorted tuples. Repeated
    # positions each contribute once per occurrence.
    from itertools import combinations_with_replacement
    slots=list(combinations_with_replacement(range(6),k))
    ix={x:t for t,x in enumerate(slots)}
    D=[[0]*len(slots) for _ in slots]
    for t,x in enumerate(slots):
        for j,g in enumerate(x):
            for h in range(6):
                D[t][ix[tuple(sorted(x[:j]+(h,)+x[j+1:]))]]+=G[g][h]
    assert all(sum(z)==0 for z in D)
    # Unnormalized heat column for the graph plus tokens. Scale c^T cancels.
    rows=[[Q(i==0 and j==0) for j in range(len(slots))] for i in range(len(A))]
    Z=[1]+[0]*(len(A)-1)
    for _ in range(T):
        newrows=[[c*f-z for f,z in zip(row,mul(D,row))] for row in rows]
        for j,col in enumerate(zip(*rows)):
            for i,z in enumerate(mul(A,col)):
                newrows[i][j]-=z
        rows=newrows
        Z=[c*a-b for a,b in zip(Z,mul(A,Z))]
    vals=rows[0]
    assert min(vals)>0
    def posterior(x,j,a):
        # the chosen local window that meets the selected token
        J=range(max(0,a),min(a+4,6))
        assert x[j] in J
        V=vals[ix[tuple(sorted(x))]]
        U=sum(vals[ix[tuple(sorted(x[:j]+(p,)+x[j+1:]))]] for p in J)/len(J)
        return V/(V+U)
    recovered=[]
    for goal in slots:
        current=(0,)*k
        value=Q(1)
        for j,h in enumerate(goal):
            for t in range(1,h+1):
                dest=current[:j]+(t,)+current[j+1:]
                a=max(0,t-3)
                p=posterior(current,j,a)
                q=posterior(dest,j,a)
                value*=q*(1-p)/p/(1-q)
                current=dest
        recovered.append(value)
    assert recovered==[f/vals[0] for f in vals]
    total=sum(recovered[ix[tuple(sorted(x))]] for x in product(range(6),repeat=k))
    assert total*vals[0]==Z[0]
    cols=[[1]+[0]*(len(D)-1)]
    for _ in range(T):cols.append(mul(D,cols[-1]))
    coef=solve(zip(*cols),[v/total for v in recovered])
    assert coef[-1]==Q((-1)**T,Z[0])
    emit(test="interpolation",extensions=len(A),graph=edges,tokens=k,
         histograms=len(slots),T=T,slots=w+3,start_weight=str(Z[0]),
         normalizer=str(Z[0]/c**T),recovered=str(Q((-1)**T,coef[-1])/c**T))

if __name__=="__main__":
    eig()
    verify(2,[(0,1)],[6,6])
    verify(3,[(0,1),(0,2)],[6,17])
    verify(3,[(0,1),(0,2),(1,2)],[6])
    verify(4,[(0,1),(1,2),(2,3)],[6])
    verify(4,[(0,1),(1,2),(2,3),(0,3)],[6])
    for k,T in [(1,4),(1,5),(2,9),(2,14),(3,21)]:
        smallcheck(3,[(0,1),(0,2)],k,T)
