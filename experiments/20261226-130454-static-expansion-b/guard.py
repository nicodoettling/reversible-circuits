"""Literal positive-Toffoli realization on every physical input for all two-bit involutions."""
import itertools
from fractions import Fraction
from math import comb
import json


def multi(ctrl,out,spare):
    assert len(set(ctrl+(out,)))==len(ctrl)+1 and len(ctrl)>=2
    if len(ctrl)==2:
        return [(ctrl[0],ctrl[1],out)]
    w=spare[0]
    assert w not in ctrl+(out,)
    s=(len(ctrl)+2)//2
    u=multi(ctrl[:s],w,spare[1:])
    v=multi(ctrl[s:]+(w,),out,spare[1:])
    return (u+v)*2


def values(n):
    rows=1<<n
    return tuple(((1<<rows)-1)//((1<<(1<<i))+1)<<(1<<i) for i in range(n))


def run(c,v):
    a=list(v)
    for x,y,z in c:
        assert len({x,y,z})==3
        a[z]^=a[x]&a[y]
    return tuple(a)


def check_multiple():
    for k in range(2,12):
        c=multi(tuple(range(k)),k,tuple(range(k+1,k+7)))
        n=1+max(max(t) for t in c)
        v=values(n)
        b=list(v)
        m=v[0]
        for j in v[1:k]:
            m &= j
        b[k]^=m
        assert run(c,v)==tuple(b)
        print(json.dumps(dict(check="control",controls=k,wires=n,words=len(c),inputs=2**n)))


X=(0,1)
Y=(2,3)
S,T,W,F=4,5,6,7
SP=(8,9,10,11)
N=12


def add(p,x,y):
    # ANF at two inputs, through one temporary work bit for the product.
    table=[]
    for j in range(2):
        a,b,c,d=[(z>>j)&1 for z in p]
        if a: table.append((S,T,y[j]))
        if a^b:table.append((S,x[0],y[j]))
        if a^c:table.append((S,x[1],y[j]))
        if a^b^c^d:
            table.extend([(x[0],x[1],W),(W,S,y[j]),(x[0],x[1],W)])
    return table


def block(p):
    base=add(p,X,Y)+add(p,Y,X)
    for a,b in zip(X,Y):
        base.extend([(S,a,b),(S,b,a),(S,a,b)])
    V=[g for gate in base for g in multi(gate[:2]+(F,),gate[-1],SP)]
    neg=[(S,T,w) for w in Y+(W,)]
    J=neg+multi((S,T)+Y+(W,),F,SP)+neg[::-1]
    return J+V+J+V[::-1]


def check_all():
    group=[p for p in itertools.permutations(range(4)) if all(p[p[i]]==i for i in range(4))]
    blocks={p:block(p) for p in group}
    length=max(map(len,blocks.values()))
    v=values(N)
    for p,c in blocks.items():
        assert (length-len(c))%2==0
        c.extend([(S,T,F)]*(length-len(c)))
    clean=v[S]&v[T]&~v[2]&~v[3]&~v[6]
    def expected(p):
        sample=list(v)
        for j in range(2):
            new=v[j]&~clean
            for i in range(4):
                if p[i]>>j&1:
                    new|=clean&(v[0] if i&1 else ~v[0])&(v[1] if i&2 else ~v[1])
            sample[j]=new
        return tuple(sample)
    products={}
    for p,c in blocks.items():
        assert run(c,v)==expected(p)
        for q,d in blocks.items():
            r=tuple(q[i] for i in p)
            w=run(c+d,v)
            assert w==expected(r)
            products[r]=w
    assert len(set(products.values()))==len(products)==24
    print(json.dumps(dict(check="all_state",wires=N,inputs=1<<N,involutions=len(group),
        length=length,products=len(group)**2,distinct_products=len(products),clean_states=clean.bit_count())))


def stencil():
    Q=Fraction
    for m,h in itertools.product((2,3,7,16,32,64),(8,32,64,1000)):
        r=Q(1,h)
        weights={}
        for i in range(-m,m+1):
            z=Q(1)
            for k in range(-m,m+1):
                if i!=k:
                    z*=(r-k)/(i-k)
            weights[i]=z
            if i:
                assert abs(z)<=Q(2,h*abs(i))
        assert abs(weights[0])<=1
        for t in range(2*m+1):
            assert sum(w*j**t for j,w in weights.items())==r**t
    print(json.dumps(dict(check="interpolation",stencils=24,max_degree=128)))


if __name__=="__main__":
    check_multiple()
    check_all()
    stencil()
