"""Parameter bounds, protected motion and deterministic rational decoding."""
from fractions import Fraction as Q
from itertools import permutations
from collections import defaultdict, Counter
from math import comb, factorial
from check_step import emit


def check_exponents():
    h=2**16
    for n in (h,h+2,h*h,2**60):
        for m in (2,7,n//3,n):
            M=2*n**4+5
            w=M-3
            L=M//(m+1)
            d=(2*L+h-1)//h
            b=w*d*d
            B=h*b
            assert 4*m*h<d*d
            assert 2*L<=d*h<=3*L
            assert Q(640*d*d*h,L*L)<=Q(5760,h)<Q(1,2)
            assert Q(3,5)**2/14-Q(5760,h*h)>Q(1,50)
            assert comb(m,2)*(2*B+1)<M**3
            assert M**3<=5*h*m*m*(2*B+1)
            # Replace absolute prefactors in the proof by powers of M.
            assert 2*(m+1+6*h)+8+7+m <= 40*h*m
            assert (40*h*m*comb(m,2) + 6*m*(5*h*m*m) + m)<256*h*m**3
    jump=[i-j for i in range(4) for j in range(4)]
    assert sum(jump)==0
    assert sum(i*i for i in jump)==40
    assert sum(i**4 for i in jump)<=9*40
    emit("exponents",widths=[h,h+2,h*h,2**60],choices=16,h=h)


def killed():
    # The protected pair is 0,1. We can transpose 0,2 at the first approach.
    M=9
    W=[tuple(z) for z in permutations(range(M),3)]
    def step(z,kill):
        out=Counter()
        out[z]+=Q(1,2)
        for i in range(M-3):
            active=[j for j,t in enumerate(z) if i<=t<i+4]
            if kill and 0 in active and 1 in active:
                continue
            for p in permutations(range(i,i+4)):
                t=tuple((p[a-i] if i<=a<i+4 else a) for a in z)
                out[t]+=Q(1,48*(M-3))
        return out
    K={z:step(z,False) for z in W}
    H={z:step(z,True) for z in W}
    for x in W:
        assert sum(K[x].values())==1
        assert Q(1,2)<=sum(H[x].values())<=1
        for y in K[x]:
            assert K[x][y]==K[y][x]
            assert H[x][y]==H[y][x]
    def iterate(kernel,p):
        q=defaultdict(Q)
        for x,mass in p.items():
            for y,weight in kernel[x].items():
                q[y]+=mass*weight
        return q
    a=(0,8,4)
    t=(4,8,0)
    weights={a:Q(1)}
    safe=dict(weights)
    for lag in range(1,7):
        weights=iterate(K,weights)
        safe=iterate(H,safe)
        for x in W:
            if x[0]<x[1]:
                y=x[1],x[0],x[2]
                assert safe.get(x,0)==weights.get(x,0)-weights.get(y,0)
    assert safe[t]>0
    emit("protected pair",states=len(W),slots=M,survival=sum(safe.values()).__str__(),
         exchanged=str(safe[t]),max_lag=lag)


def decode():
    for m in (2,4,8):
        D=Q(1,2**(3*m))
        assert 8*D**5<Q(1,4*factorial(m)**2)
        count=0
        for v in range(1,m+1):
            p=Q(v,m+1)
            for x,y,z in [(D,2*D,D),(1,1-D,1-D),(D,1-D,D)]:
                r=[(p*x+(1-p)*y)/z,x/z,y/z]
                for sign in (-1,1):
                    f=[]
                    for i,t in enumerate(r):
                        u=t/(1+t)+sign*(-1)**i*D**12
                        f.append(u/(1-u))
                    q=(f[0]-f[2])/(f[1]-f[2])
                    assert abs(p-q)<=8*D**5
                    assert q.limit_denominator(factorial(m+1))==p
                    count+=1
        emit("decoding",m=m,cases=count)


if __name__=="__main__":
    check_exponents()
    killed()
    decode()
