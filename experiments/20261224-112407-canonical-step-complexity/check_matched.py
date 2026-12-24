"""Exact doublet interleaving, isolated prefixes and matched-label laws."""
from collections import defaultdict, Counter
from itertools import product, combinations
from math import comb
from fractions import Fraction as F
from check_roots import gates, word_product, Heat, emit, prefix
from check_slot import extensions


def split(x):
    pairs=list(zip(x[::2],x[1::2]))
    return (tuple(p for p in pairs if p[0]==p[1]),
            tuple(p for p in pairs if p[0]!=p[1]),
            x[2*len(pairs):])


def merge(key):
    eq,neq,end=key
    m=len(eq)+len(neq)
    for chosen in combinations(range(m),len(eq)):
        a,b=iter(eq),iter(neq)
        yield sum((next(a if i in chosen else b) for i in range(m)),())+end


def interleave(n,M):
    gs=gates(n)
    words=list(product(range(len(gs)),repeat=M))
    counts=Counter(map(split,words))
    mass=Counter()
    for key,count in counts.items():
        eq,neq,end=key
        block=list(merge(key))
        assert count==len(set(block))==len(block)==comb(M//2,len(eq))
        perm=word_product(gs,block[0])
        for z in block:
            assert word_product(gs,z)==perm and split(z)==key
            mass[z]+=F(count,len(block))
        for q in range(len(eq)+1):
            p=F(sum(prefix(x,q) for x in block),count)
            assert p==F(comb(len(eq),q),comb(M//2,q))
            assert p>=F(1,comb(M//2,q))
    assert set(mass)==set(words) and set(mass.values())=={1}
    emit("stationary interleaving",width=n,M=M,words=len(words),classes=len(counts),
         largest=max(counts.values()))


def barrier():
    # The repeated separator gates share wire 6 and cover every wire.
    # Each left letter precedes or is the final connector.
    a,b,u,v=(0,1,2),(3,4,5),(6,7,2),(6,7,5)
    D=[z for t in ((6,0,1),(6,2,3),(6,4,5),(6,7,0)) for z in (t,t)]
    assert set().union(*map(set,D))==set(range(8))
    for j,L in enumerate(([a,b,u,v],[a,b,b,a,u,v],[u,v,a,b,v,u])):
        assert extensions(L)>1
        strict=0
        for R in product([a,b,u,v,(2,3,4)],repeat=3):
            assert extensions(L+D+list(R))==extensions(L)*extensions(D+list(R))
            strict+=extensions(L+D[:2]+list(R))>extensions(L)*extensions(D[:2]+list(R))
        assert strict>0
        emit("barrier",left=j,suffixes=5**3,failures_with_one_pair=strict)


def matching(t):
    # At width 3 the word is its own record. Use all full output words,
    # calculating the distance after mixing labels in two independent ways.
    h=Heat(3,5)
    x=(1,2,0,0,2)
    i=0
    anchors=list(merge(split(x)))
    Y=[]
    for starts in ([x],h.lookup[x,i]):
        v=h.power({z:int(z in starts) for z in h.words},t)
        Y.append({z:F(a,len(starts)*h.den**t) for z,a in v.items() if a})
    A,B=Y
    ys=set(A)|set(B)
    s=sum(abs(A.get(y,0)-B.get(y,0)) for y in ys)/2
    measured=predicted=F(0)
    count=ties=0
    for c in anchors:
        v=h.power({z:int(z==c) for z in h.words},t)
        one=Counter()
        for z,a in v.items():
            if a:
                one[z,z]+=F(a,2*h.den**t)
                for j in range(h.w):
                    block=h.lookup[z,j]
                    for w in block:
                        one[z,w]+=F(a,2*h.w*len(block)*h.den**t)
        assert sum(one.values())==1
        support=set(one)|{(w,z) for z,w in one}
        tc=sum(abs(one[z,w]-one[w,z]) for z,w in support)/2
        total=Counter()
        for z,w in support:
            p,q=one[z,w],one[w,z]
            theta=p/(p+q)
            assert theta==F(v[z],v[z]+v[w])
            count+=1
            ties+=z==w
            for y in ys:
                a,b=A.get(y,0),B.get(y,0)
                shared=(p*a+q*b)/2
                ideal=theta*a+(1-theta)*b
                assert shared==ideal*(p+q)/2
                total[y]+=shared
                measured+=abs(shared-(p+q)*(a+b)/4)/(2*len(anchors))
        assert all(total[y]==(A.get(y,0)+B.get(y,0))/2 for y in ys)
        predicted+=s*tc/(2*len(anchors))
    assert predicted==measured
    emit("original marginals",lag=t,anchors=len(anchors),oriented_pairs=count,
         ties=ties,output_support=len(ys),gap=s,error=predicted)


if __name__=="__main__":
    for n,m in ((3,4),(3,5),(3,8),(3,9),(4,4)):
        interleave(n,m)
    barrier()
    for lag in (0,1,3):
        matching(lag)
