"""Pair heat bath and in-place proof paths. All labels are zero-based."""
from collections import Counter
from math import comb
from itertools import combinations


def edge(x,y):
    return (x,y) if x<y else (y,x)


def flip(t,x):
    return sum(t)-x if x in t else x


def conj(t,x):
    return edge(flip(t,x[0]),flip(t,x[1]))


def spellings(n,a,b):
    if a==b:
        return [(x,x) for x in combinations(range(n),2)]
    if not set(a).intersection(b):
        return [(a,b),(b,a)]
    return [(a,b),(b,conj(b,a)),(conj(a,b),a)]


def pair_step(w,n,rng):
    """In-place dyadic kernel. Caller supplies a valid length-m mutable word."""
    m=len(w)
    if m<2 or n==2 or not rng.getrandbits(1):
        return
    i=rng.getrandbits((m-2).bit_length())
    if i>=m-1:
        return
    a,b=w[i:i+2]
    if a==b:
        k=(n-1).bit_length()
        x,y=rng.getrandbits(k),rng.getrandbits(k)
        if x<y<n:
            w[i]=w[i+1]=(x,y)
    else:
        z=spellings(n,a,b)
        j=rng.getrandbits((len(z)-1).bit_length())
        if j<len(z):
            w[i],w[i+1]=z[j]


def evaluate(n,w):
    p=list(range(n))
    for a,b in w:
        p[a],p[b]=p[b],p[a]
    return tuple(p)


def support(w):
    return {i for t in w for i in t}


def cycles(p,V):
    rem=set(V)
    out=[]
    while rem:
        a=min(rem)
        row=[]
        while a in rem:
            row.append(a)
            rem.remove(a)
            a=p[a]
        assert a==row[0]
        out.append(tuple(row))
    return out


def braid(a,b,right):
    return (conj(a,b),a) if right else (b,conj(b,a))


def greedy_tree(word,vertices):
    """Reduce any minimal full cycle word to a fixed spelling."""
    w=list(word)
    steps=[]
    def op(i):
        w[i:i+2]=braid(*w[i:i+2],False)
        steps.append(i)
    for length,z in zip(range(len(w),0,-1),sorted(vertices)):
        j=next(i for i in range(length) if z in w[i])
        while j<length-1:
            same=z in w[j+1]
            op(j)
            if same:
                op(j)
            assert z in w[j+1] and z not in w[j]
            j+=1
    return tuple(w),steps


def spelling(n,pi,V,order):
    """Order abstract path edges first, then relabel to the desired cycles."""
    abstract=[]
    parts=cycles(pi,V)
    for nodes in parts:
        abstract.extend(edge(a,b) for a,b in zip(nodes,nodes[1:]))
    w=[abstract[j] for j in order]
    p=evaluate(n,w)
    labels={}
    for nodes in parts:
        origin=cycles(p,nodes)
        assert len(origin)==1
        labels.update(zip(origin[0],nodes))
    out=tuple(edge(labels[a],labels[b]) for a,b in w)
    assert evaluate(n,out)==pi
    return out


def surgery(n,w,I,order,new):
    """All physical bond changes implementing the cycle surgery."""
    start=tuple(w)
    u=tuple(w[j] for j in I)
    V=support(u)
    pi=evaluate(n,u)
    parts=cycles(pi,V)
    assert len(V)==len(I)>=3 and len(parts)==2 and not support(w).intersection(new)
    T=spelling(n,pi,V,order)
    i=next(i for i,(a,b) in enumerate(u) if (a in parts[0])!=(b in parts[0]))
    x=u[i]
    S=list(u)
    work=list(w)
    moves=[]
    def bond(q,ab):
        assert ab in spellings(n,*work[q:q+2])
        work[q:q+2]=ab
        moves.append((q,ab))
    def virtual(t,op):
        a,b=S[t:t+2]
        c,d=braid(a,b,op) if op is not None else (new,new)
        f,g=I[t:t+2]
        for j in range(g-1,f,-1):
            bond(j,braid(*work[j:j+2],False))
        assert work[f:f+2]==[a,b]
        bond(f,(c,d))
        for j in range(f+1,g):
            bond(j,braid(*work[j:j+2],True))
        S[t:t+2]=c,d
        assert [work[q] for q in I]==S
        if op is not None:
            assert support(S)==V and sum(z in V for e in work for z in e)==sum(z in V for e in w for z in e)
    for j in range(i,len(I)-1):
        virtual(j,True)
    assert S[-1]==x
    target,tape=greedy_tree(S[:-1],V)
    other,undo=greedy_tree(T+(x,),V)
    assert target==other
    for j in tape:
        virtual(j,False)
    for j in reversed(undo):
        virtual(j,True)
    assert tuple(S)==T+(x,x)
    virtual(len(S)-2,None)
    assert evaluate(n,work)==evaluate(n,start)
    # Independent one-shot original prefix and new prefix product rule.
    for j in range(len(I)-1):
        a=evaluate(n,u[:j+1])
        b=evaluate(n,S[:j+1])
        for q in range(I[j]+1,I[j+1]):
            e,f=work[q]
            assert edge(a.index(b[e]),a.index(b[f]))==w[q]
    return tuple(work),moves


def fold(w,bits):
    w=list(w)
    a,b=0,len(w)
    for bit in bits:
        if bit:
            for j in range(a,b-1):
                w[j:j+2]=braid(*w[j:j+2],True)
            b-=1
        else:
            a+=1
    return tuple(w)


def pairs(w):
    deg=Counter(x for t in w for x in t)
    return sum(k==2 and deg[a]==deg[b]==2 for (a,b),k in Counter(w).items())
