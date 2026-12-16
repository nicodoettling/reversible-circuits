"""Signed boundary transport for connected transposition identities.

A uses 0..n-1, B uses n..2n-2, read from outside toward the seam.
Thus products on matched labels are equal after conjugation. A right
letter (b,b) is a hold marked b. Missing matching images are -1.
"""
from collections import Counter
from itertools import combinations


def perm(n,word):
    p=list(range(2*n-1))
    for a,b in word:
        p[a],p[b]=p[b],p[a]
    return p


def groups(n,w):
    c=list(range(2*n-1))
    for a,b in w:
        x,y=c[a],c[b]
        if x!=y:
            c=[x if v==y else v for v in c]
    return c


def orbit(p,i):
    a=[i]
    while p[a[-1]]!=i:
        a.append(p[a[-1]])
    return tuple(a)


def data(n,A,B,M,r):
    p=perm(n,A+B)
    c=groups(n,A+B+tuple((a,b) for a,b in enumerate(M) if b>=0))
    mark=Counter({c[r]:1})
    nright=0
    for a,b in B:
        if a==b:
            mark[c[a]]+=1
            nright+=1
    H=tuple(i for i in range(2*n-1) if M[i]<0)
    L=[0]*(2*n-1)
    for i in H:
        if not L[i]:
            C=orbit(p,i)
            for x in C:
                assert M[x]<0
                L[x]=len(C)
            mark[c[i]]+=1
            nright+=int(i>=n)
    assert set(mark)==set(c)
    assert all(M[i]<0 or (M[M[i]]==i and M[p[i]]==p[M[i]] and
                          (i<n)!=(M[i]<n)) for i in range(2*n-1))
    return p,c,mark,H,L,(-1)**nright


def sign(n,A,B,M,r,colors):
    _,_,mark,_,_,s=data(n,A,B,M,r)
    assert all(a%2==0 for a in mark.values())
    assert 0<=colors<1<<len(mark)
    return s


def base(n,A,B,M,side):
    """Strip one gate, returning common base and a command or direct result."""
    edges=(A,B)
    x,y=edges[side][-1]
    if M[x]>=0 and M[y]>=0 and x!=y:
        f=tuple(sorted((M[x],M[y])))
        if side:
            return (A+(f,),B[:-1],M),None
        return (A[:-1],B+(f,),M),None
    if M[x]<0 and M[y]<0:
        q=x,y
    else:
        z=x if M[x]>=0 else y
        q=tuple(sorted((z,M[z])))
        p=perm(n,edges[side])
        M=list(M)
        for i in orbit(p,z):
            M[M[i]]=-1
            M[i]=-1
        M=tuple(M)
    if side:
        return (A,B[:-1],M),q
    return (A[:-1],B,M),q


def install(n,A,B,M,p,L,x,y):
    if y<n:
        return A+((x,y),),B,M,1
    if x>=n:
        return A,B+((x,y),),M,0
    a,b=(x,y) if L[x]>L[y] else (y,x)
    C=orbit(p,a)
    D=orbit(p,b)
    # The cycle containing a after the split consists of C[0] and
    # the last len(D)-1 entries of C in forward order.
    R=list(M)
    for j,d in enumerate(D):
        u=C[(j-len(D))%len(C)] if j else a
        R[u],R[d]=d,u
    f=tuple(sorted((a,C[-len(D)])))
    if a<n:
        return A+(f,),B,tuple(R),1
    return A,B+(f,),tuple(R),0


def choices(n,c,H,L,odd,policy):
    x=[a for a in H if a<n]
    y=[b for b in H if b>=n]
    same=[*combinations(x,2),*combinations(y,2),*((i,i) for i in y)]
    cross=[(a,b) for a in x for b in y]
    def weighted(pairs):
        return [(a,b) for a,b in pairs if c[a]==odd or c[b]==odd
                for _ in range(1+int(c[a]==c[b]))]
    same,cross=weighted(same),weighted(cross)
    assert len(same)==len(cross)
    if policy in ('straight','reverse'):
        # Couple as many opposite directions as possible, or as few.
        cross.sort(key=lambda t:(L[t[0]]>L[t[1]]),reverse=policy=='reverse')
    elif policy=='point':
        # Keep a distinguished port in the odd component.
        same.clear()
        cross.clear()
        for u in H:
            if c[u]!=odd:
                continue
            if u<n:
                same.extend(tuple(sorted((u,i))) for i in x if i!=u)
                cross.extend((u,i) for i in y)
            else:
                same.extend(tuple(sorted((u,i))) for i in y+[u])
                cross.extend((i,u) for i in x)
    else:
        assert policy=='plain'
    return same,cross


def step(n,r,state,policy='point',check=True):
    """side 0 consumes A toward B, side 1 consumes B toward A."""
    A,B,M,colors,side=state
    if check:
        s=sign(n,A,B,M,r,colors)
    (a,b,m),q=base(n,A,B,M,side)
    if q is None:
        z=(a,b,m,colors,side)
    else:
        p,c,mark,H,L,_=data(n,a,b,m,r)
        odd,=(i for i,j in mark.items() if j%2)
        same,cross=choices(n,c,H,L,odd,policy)
        src,dest=(cross,same) if q[0]<n<=q[1] else (same,cross)
        # Match units of size 2^(number of base components - 1).
        unit=1<<(len(mark)-1)
        high,low=divmod(colors,unit)
        j=[i for i,t in enumerate(src) if t==q][high]
        u=dest[j]
        code=low+unit*dest[:j].count(u)
        a,b,m,nxt=install(n,a,b,m,p,L,*u)
        z=a,b,m,code,nxt
    if check:
        a,b,m,code,nxt=z
        assert sign(n,a,b,m,r,code)==s*(-1 if side!=nxt else 1)
    return z


def start(n,w,r=0,col=0):
    return tuple(w),(),tuple([-1]+list(range(n,2*n-1))+list(range(1,n))),col,0


def walk(n,r,z,policy='point',limit=10**6,check=True):
    steps=turns=0
    while z[z[-1]]:
        prev=z[-1]
        w=step(n,r,z,policy,check)
        if check:
            back=step(n,r,(*w[:-1],1-w[-1]),policy,False)
            assert back==(*z[:-1],1-prev)
        z=w
        steps+=1
        turns+=int(z[-1]!=prev)
        if steps>limit:
            return None,steps,turns
    return z,steps,turns
