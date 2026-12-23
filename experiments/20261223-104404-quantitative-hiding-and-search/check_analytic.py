"""Deterministic checks of the discrete factor, sector, and scalar extrapolation."""
from fractions import Fraction as Q
from itertools import product
from math import comb, exp, factorial, log, pi, sqrt
from cmath import exp as cexp
from check_prefix import emit


def scalar():
    circles=sectors=0
    for t in (1,2,5,21,80):
        for j in range(128):
            z=(1+1/t)*cexp(2j*pi*j/128)
            a=((1+z)/2)**t*cexp(t*(1-z)/4)
            assert abs(a)<=exp(t*(abs(z)**2-1)/8)+1e-12
            circles+=1
        assert abs(((1-1)/2)**t*exp(t/2))==0
    pts=[complex(a,b) for a,b in product(range(-2,3),repeat=2)]
    for p in (2,2+log(4),4,10,15):
        for x,y in product(pts,repeat=2):
            def phi(t):
                return t*abs(t)**(p-2)
            v=(x-y)*(phi(x)-phi(y)).conjugate()
            assert v.real>=-1e-12
            assert abs(v.imag)<=sqrt(p)*v.real+1e-12
            sectors+=1
    emit("sector and outer circle inequalities",points=sectors,
         circle_points=circles,tolerance=1e-12)


def difference():
    tests=0
    for x in (Q(0),Q(1,2),Q(3,5),Q(99,100),Q(1)):
        f=[x**k for k in range(80)]
        for r in range(1,9):
            def reverse(k):
                return sum((-1)**i*comb(k,i)*f[40+r-1-k+i]
                           for i in range(k+1))
            for j in range(1,21):
                poly=sum(comb(j+r-1,k)*reverse(k) for k in range(r))
                err=abs(f[40-j]-poly)
                assert err<=comb(j+r-1,r)*((1-x)**r)*f[40-j]
                tests+=1
    emit("backward difference remainder at consecutive nodes",
         cases=tests,earliest_node=40,largest_degree=7,largest_shift=20)


def matrix():
    cases=0
    for rates in product(range(3),repeat=3):
        K=[[Q(0) for i in range(4)] for j in range(4)]
        for j,a in enumerate(rates):
            K[j][j+1]=K[j+1][j]=Q(a,8)
        for j in range(4):
            K[j][j]=1-sum(K[j])
        def advance(x):
            return [sum(a*b for a,b in zip(row,x)) for row in K]
        for j in range(4):
            x=[Q(i==j) for i in range(4)]
            for t in range(1,129):
                x=advance(x)
                if t not in (1,4,32,128):
                    continue
                q=x
                for r in range(1,10):
                    q=[a-b for a,b in zip(q,advance(q))]
                    limit=6*(t+1)*factorial(r)*(4*sqrt(2+log(4))/t)**r
                    assert sum(map(abs,q))<=limit+1e-13
                    cases+=1
    emit("row differences for symmetric lazy matrices",
         cases=cases,matrices=27,times=[1,4,32,128],order=[1,9],tolerance=1e-13)


if __name__=="__main__":
    scalar()
    difference()
    matrix()
