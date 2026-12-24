"""Verify the comparison dual and the entropy identity on finite alphabets."""
import itertools as it
import json
from fractions import Fraction as F
from decimal import Decimal as D, localcontext


def emit(**kv):
    print(json.dumps(kv,sort_keys=True))


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def val(d,h):
    return sum(x*y for x,y in zip(d,h))


def tv(v):
    return sum(abs(x) for x in v)/2


def dec(x):
    return D(x.numerator)/D(x.denominator)


def entropy(v):
    with localcontext() as c:
        c.prec=48
        return -sum(dec(x)*dec(x).ln() for x in v if x)/D(2).ln()


def grid(m,n):
    return [tuple(F(i,n) for i in v) for v in it.product(range(n+1),repeat=m)
            if sum(v)==n]


def primal(d,target):
    corners=list(it.product([F(0),F(1)],repeat=len(d)))
    answer=set(x for x in corners if val(d,x)>=target)
    for x in corners:
        for i,k in enumerate(d):
            if k:
                a=x[i]+(target-val(d,x))/k
                if 0<=a<=1:
                    answer.add(x[:i]+(a,)+x[i+1:])
    return answer


def dual(d,s,target):
    points=[F(0)]+[b/a for a,b in zip(d,s) if a and b/a>=0]
    return max(t*target-tv(tuple(t*x-y for x,y in zip(d,s))) for t in points)


def comparison(P,Q):
    d=sub(P,Q)
    assert tv(d)>=1-F(1,64)
    rho=F(1,4)
    tau=F(1,10)
    l=rho/4
    c=l*tau/16
    tests=primal(d,1-rho)
    laws=grid(len(P),4)
    ok=0
    for U,V in it.product(laws,repeat=2):
        sig=sub(U,V)
        lo=min(val(sig,t) for t in tests)
        hi=max(val(sig,t) for t in tests)
        assert dual(d,sig,1-rho)==lo and dual(d,sub(V,U),1-rho)==-hi
        den=[p+q+l*(u+v) for p,q,u,v in zip(P,Q,U,V)]
        h=[F(1,2)+(x/(2*y) if y else F(0)) for x,y in zip(d,den)]
        assert val(d,h)>=1-rho
        if lo<tau and hi>-tau:
            continue
        sign=1 if lo>=tau else -1
        H=[]
        for a in [-1,1]:
            law=[(z+b*c*(x+a*l*y))/(4*(1+l))
                 for x,y,z in zip(d,sig,den) for b in [-1,1]]
            assert min(law)>=0 and sum(law)==1
            H.append(entropy(law))
        assert sign*(H[0]-H[1])>=dec(c*c*l*tau)
        with localcontext() as ctx:
            ctx.prec=42
            main=dec(2*c*c*l*val(sig,h)/(1+l))/D(2).ln()
            assert abs(H[0]-H[1]-main)<=dec(4*c**4)
        ok+=1
    assert ok
    emit(case="linear program and entropy",letters=len(P),vertices=len(tests),
         laws=len(laws),separation=str(tv(d)),certified=ok)


def tensor(x,y):
    return tuple(a*b for a in x for b in y)


def pairs():
    for m in [2,3,4]:
        laws=grid(m,3)
        count=0
        for a,b,x in it.product(laws,repeat=3):
            if tv(sub(a,b))<F(9,10):
                continue
            for A,B in [((a,b),(x,x)),((x,x),(a,b))]:
                P=tensor(A[0],B[0])
                Q=tensor(A[1],B[1])
                U=tensor(A[0],B[1])
                V=tensor(A[1],B[0])
                assert (P,Q)==(U,V) or (P,Q)==(V,U)
                assert tv(sub(P,Q))==1
                count+=1
        emit(case="product",letters=m,comparisons=count)


if __name__=="__main__":
    pairs()
    comparison((F(1),F(0)),(F(0),F(1)))
    comparison((F(1),F(0),F(0)),(F(0),F(1),F(0)))
    comparison((F(127,128),F(1,128),F(0)),(F(0),F(1,2),F(1,2)))
    comparison((F(1,3),F(2,3),F(0),F(0)),(F(0),F(0),F(3,4),F(1,4)))
