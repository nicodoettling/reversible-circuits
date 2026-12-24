"""Finite rational checks for the two comparisons of endpoint laws."""
import itertools as it
import json
from fractions import Fraction as F


def record(**kwargs):
    print(json.dumps(kwargs, sort_keys=True))


def plus(p,q,sign=1):
    return tuple(a+sign*b for a,b in zip(p,q))


def mul(x,p):
    return tuple(x*a for a in p)


def lin(p,z):
    return sum(a*b for a,b in zip(p,z))


def square(p):
    return tuple(a*a for a in p)


def tables(m,n):
    return [tuple(F(i,n) for i in v)
            for v in it.product(range(n+1),repeat=m) if sum(v)==n]


def cost(d,b):
    if any(v<0 or v==0 and u!=0 for u,v in zip(d,b)):
        return None
    return sum(u*u/(2*v) for u,v in zip(d,b) if v)


def check_comparisons():
    for m,n in [(2,5),(3,3),(4,2)]:
        laws=tables(m,n)
        tests=list(it.product([F(-1),F(1,2),F(1)],repeat=m))
        valid=singular=0
        for p,q in it.product(laws,repeat=2):
            d,b=plus(p,q,-1),plus(p,q)
            ov=sum(min(x,y) for x,y in zip(p,q))
            tv=sum(map(abs,d))/2
            assert tv+ov==1 and tv*tv<=cost(d,b)<=tv
            for h in laws:
                # A shared contaminant completely cancels.
                x=F(1,11)
                r=tuple(reversed(h))
                a=plus(mul(x,p),mul(1-x,r))
                c=plus(mul(x,h),mul(1-x,r))
                gamma=mul(1/x,plus(a,c,-1))
                e,w=plus(d,gamma,-1),plus(b,gamma,-1)
                assert e==plus(h,q,-1) and w==plus(h,q)
                assert cost(e,w)<=1-sum(min(i,j) for i,j in zip(h,q))
                z=cost(e,b)
                if z is None:
                    assert any(u and not v for u,v in zip(e,b))
                    singular+=1
                else:
                    # Explicit equally weighted tape groups for both laws.
                    counts=[int(n*a) for a in b]
                    weights=[]
                    for count,ri in zip(counts,e):
                        if count:
                            weights.extend([n*ri/count]*count)
                    assert len(weights)==2*n and sum(weights)==0
                    assert sum(square(weights))/(2*n)==z
                    valid+=1
            for a in tests:
                # Completion of squares with a negative, a fractional
                # or a positive linear coefficient per coordinate.
                r=cost(d,b)
                for delta in [F(-3,4),F(1,2)]:
                    lower=delta**2*(1-r)/2
                    f=lambda t: delta**2/2 + lin(b,square(t))-delta*lin(d,t)
                    opt=tuple(delta*x/(2*y) if y else F(0)
                              for x,y in zip(d,b))
                    assert f(a)>=lower and f(opt)==lower
        record(case="measures and tapes",letters=m,denominator=n,
               valid=valid,missing=singular,tables=len(tests))


def check_one_map():
    for n in [3,5,8]:
        # One-dimensional minimization of total variation,
        # compared with its dual at extreme points cut by U dot h = 0.
        laws=tables(3,n)
        vertex=list(it.product([F(0),F(1)],repeat=3))
        count=0
        for p in laws:
            q=tuple(reversed(p))
            d=plus(p,q,-1)
            for a in laws:
                u=plus(a,(a[1],a[2],a[0]),-1)
                for A in [F(1,2),F(2)]:
                    knots=[-A,A]+[x/y for x,y in zip(d,u) if y and abs(x/y)<=A]
                    val=min(sum(map(abs,plus(d,u,-c)))/2 for c in knots)
                    hs=set(vertex)
                    for h in vertex:
                        for i,ui in enumerate(u):
                            if ui:
                                x=h[i]-lin(h,u)/ui
                                if 0<=x<=1:
                                    hs.add(h[:i]+(x,)+h[i+1:])
                    dual=max(lin(d,t)-A*abs(lin(u,t)) for t in hs)
                    assert val==dual
                    count+=1
        record(case="one signed direction",denominator=n,comparisons=count)


def check_table():
    for k in [32,101,484]:
        for j in range(-2*k,3*k+1):
            t=F(j,k)
            h=min(1,2*t*t)
            assert h<=2*t*t and 1-h<=2*(1-t)**2
        record(case="fractional decision",points=5*k+1)
    for L in [2,6,12]:
        tested=0
        for j in range(L+11):
            for N in range(1,2**L+1):
                m=F(N,2**j)
                lo=m/(1+m)-F(1,1000)
                hi=min(F(1),m)+F(1,1000)
                # Largest index with empirical probability over 1/100.
                if hi>F(1,100) and m/(2+m)<=F(11,1000):
                    assert j<L+10
                    assert lo>F(4,5)*m and hi<F(6,5)*m
                    tested+=1
        record(case="affine bin estimates",bits=L,choices=tested)


if __name__=="__main__":
    check_comparisons()
    check_one_map()
    check_table()
