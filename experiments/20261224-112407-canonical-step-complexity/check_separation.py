"""Exact finite checks of the control map and word certificates.

All arrays here are toy inputs to algebraic identities. No security property
of a function family is being tested.
"""
from collections import Counter
import itertools as it
import json
from fractions import Fraction as F
from math import prod


def log(**fields):
    print(json.dumps(fields,sort_keys=True))


def matrices(b):
    def extend(images,rows):
        if len(rows)==b:
            yield tuple(images)
            return
        for v in range(1,1<<b):
            if v not in images:
                yield from extend(images+[v^x for x in images],rows+[v])
    yield from extend([0],[])


def projection(values,b,q):
    unique=sorted(set(values))
    bad=count=pairs=0
    N=1<<b
    t=b-q
    diff=Counter()
    for A in matrices(b):
        count+=1
        assert sorted(A)==list(range(N))
        addr=[A[v]>>t for v in unique]
        bad+=int(len(set(addr))<len(unique))
        diff[A[1]^A[2]]+=1
        if len(set(addr))==len(unique):
            # For every observed address, all controls there produce one suffix.
            for x in set(addr):
                assert len({A[v]%(1<<t) for v in values if A[v]>>t==x})==1
                pairs+=1
    assert count==prod(N-(1<<i) for i in range(b))
    assert min(diff.values())==max(diff.values()) and len(diff)==N-1
    almost=F((1<<t)-1,N-1)
    assert F(bad,count)<=F(len(unique)*(len(unique)-1),2)*almost
    assert almost<=F(1,1<<q)
    log(case="linear",values=values,b=b,q=q,invertible=count,bad=bad,
        good_addresses=pairs,one_pair=str(almost))


def shear(b,q):
    t=b-q
    N=1<<t
    count=0
    masks=list(it.product(range(N),repeat=1<<q))
    for h in masks:
        def phi(z):
            return z^h[z>>t]
        xs=list(range(1<<b))
        assert all(phi(phi(x))==x for x in xs)
        assert Counter(phi(x)%N for x in xs)==Counter({v:(1<<q) for v in range(N)})
        count+=1
    log(case="shear",b=b,q=q,masks=count,checked=count*(1<<b))


def threshold():
    # A full table stands for a random function. Repeated seeds and unused
    # address 2 occur. The hybrid circuits are checked at every control.
    outputs=[0,0,1,7]
    addresses=[0,0,1,3]
    assert len(set(zip(addresses,outputs)))==len(set(addresses))
    D=[lambda v:(v*v+1)%5,lambda v:(v*3+2)%7]
    calls=0
    tables=list(it.product(range(8),repeat=4))
    for j in range(4):
        for h in tables:
            siblings={x:h[x] for x in range(4) if x!=j}
            for arm in [0,1]:
                match=[y for x,y in zip(addresses,outputs) if x==j]
                c=D[arm](match[0]^h[j]) if match else None
                for x,y in zip(addresses,outputs):
                    naive=D[int(x<j+arm)](y^h[x])
                    edited=c if x==j else D[int(x<j)](y^siblings[x])
                    assert naive==edited
                    calls+=1
    log(case="threshold",calls=calls,addresses=addresses,suffixes=outputs)


def permutation(word,v):
    for x,y,t in word[::-1]:
        v^=(((v>>x)&(v>>y))&1)<<t
    return v


def pad():
    gates=[(0,1,2),(1,2,0),(0,1,3)]
    cases=slides=0
    for M in [4,5,7,9]:
        m=4
        W=[*gates,gates[2]]
        for cut in range(M-m+1):
            for tape in it.product(gates,repeat=M-m):
                a,b=list(tape[:cut]),list(tape[cut:])
                root=a+W+b
                # A legal movement of the terminal doublet inside the root.
                Y=root.copy()
                pos=cut+2
                Y[pos:pos+2]=[gates[0]]*2
                assert all(permutation(Y,v)==permutation(root,v) for v in range(16))
                released=a[::-1]+Y+b[::-1]
                assert all(permutation(released,v)==permutation(W,v) for v in range(16))
                y=a[::-1]+root+b[::-1]
                count=1
                for i in range(M-m):
                    # Prefer inverse pad on the left. Already moved pairs
                    # stay in the suffix.
                    x=cut-i-1 if i<cut else m+len(b)-(i-cut)-1
                    end=len(y)-2*i
                    assert y[x]==y[x+1]
                    for p in range(x,end-2):
                        y[p:p+3]=[y[p+2],y[p],y[p+1]]
                        slides+=1
                        count+=1
                    y[end-2:end]=[gates[0]]*2
                    count+=1
                assert y==W+[gates[0]]*(2*(M-m)) and count<=2*M**3
                cases+=1
    log(case="pads",cases=cases,slides=slides)


def gap():
    checks=0
    for g in range(11):
        for e in range(5):
            eps=F(e,50)
            for a in range(-e,e+1):
                for b in range(-e,e+1):
                    # A sign has expectation difference of two tests.
                    val=F(g,10)
                    s0=val+F(a,25)
                    s1=F(b,25)
                    bias0=s0/4-val/8
                    bias1=val/8-s1/4
                    assert min(bias0,bias1)>=val/8-eps/2
                    checks+=1
    log(case="test",comparisons=checks)


if __name__=="__main__":
    projection([1,1,2,7],3,2)
    projection([0,5,5,8],4,3)
    projection([4,4,4,4],4,2)
    for b,q in [(3,1),(3,2),(4,2),(4,3)]:
        shear(b,q)
    threshold()
    pad()
    gap()
