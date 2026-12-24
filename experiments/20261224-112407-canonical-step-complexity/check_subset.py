"""Exact checks for posterior odds, balanced restrictions and normalization."""
from fractions import Fraction as F
import json
from itertools import product
from math import exp, comb


def emit(case, **vals):
    print(json.dumps(dict(case=case, **vals), sort_keys=True))


def lazy_tail():
    ratios=0
    mx=F(0)
    for t in range(129):
        mass=F()
        for k in range(t+2):
            a=F(comb(t+1,k),2**(t+1))
            b=F(comb(t,k),2**t)
            if 4*k<=3*(t+1):
                assert a<=2*b
                assert a/b==F(t+1, 2*(t+1-k))
                ratios+=1
            else:
                mass+=a
        assert float(mass)<=exp(-(t+1)/8)
        mx=max(mx,mass)
    emit("binomial",ratios=ratios,lags=129,maximum_tail=str(mx))


def kernel():
    # Fixed local relations on length-five words over two commuting letters,
    # with each window redrawn uniformly at fixed parity.
    m=5
    n=2**m
    words=range(n)
    w=m-3
    R={}
    for x in words:
        for i in range(w):
            R[x,i]=[x^(b<<i) for b in range(16) if b.bit_count()%2==0]
    D=2*w*8
    # entries of mat are K^t times D^t
    mat=[[int(x==y) for y in words] for x in words]
    for t in range(6):
        nxt=[[D//2*mat[x][y]+sum(mat[z][y] for i in range(w) for z in R[x,i])
              for y in words] for x in words]
        assert all(sum(r)==D**(t+1) for r in nxt)
        bad=0
        checks=choices=0
        for x,y in product(words,repeat=2):
            L=mat[x][y]
            N=F(nxt[x][y],D)
            if not N:
                continue
            if N>4*L:
                bad+=N
                continue
            checks+=1
            total=F(1,2)
            for i in range(w):
                b=F(sum(mat[z][y] for z in R[x,i]),8)
                fx=F(L,L+b)
                assert fx/(1-fx)>=F(1,8*w)
                for z in R[x,i]:
                    ratio=F(mat[z][y],L)
                    assert 0<=ratio<=8*w*8
                    fz=F(mat[z][y],mat[z][y]+b)
                    a=F(L,L+mat[z][y])
                    assert (1-a)/a==ratio
                    assert fz/(1-fz)/(fx/(1-fx))==ratio
                    total+=ratio/D
                    choices+=1
            assert total==N/L
        assert float(bad/(n*D**t))<=2*exp(-(t+1)/8)
        emit("parity heat bath",t=t,source_pairs=checks,move_odds=choices,
             exceptional_mass=str(F(bad,n*D**t)))
        mat=nxt


def hard_part():
    # Pair conditional laws; enumerate all nonempty subsets of a 4-point
    # support for many unequal initial arm masses. Use an unequal threshold.
    trials=good=0
    margin=F(1)
    for v in product(range(4),repeat=4):
        if not (0<sum(v)<12):
            continue
        p=[F(i,sum(v)) for i in v]
        q=[F(3-i,12-sum(v)) for i in v]
        for j in range(1,8):
            r=F(j,8)
            for k in range(1,16):
                E=[l for l in range(4) if (k>>l)&1]
                a=(1-r)*sum(p[l] for l in E)
                b=r*sum(q[l] for l in E)
                trials+=1
                rho=F(1,4)
                if not min(a,b) or abs(a-b)>(a+b)*rho/100:
                    continue
                theta=[p[l]/(p[l]+q[l]) for l in E]
                if min(abs(t-r) for t in theta)<rho/8:
                    continue
                good+=1
                for l in E:
                    A,B=(1-r)*p[l],r*q[l]
                    z=(A-B)/(A+B)
                    u=(a-b)/(a+b)
                    new=(A/a-B/b)/(A/a+B/b)
                    assert new==(z-u)/(1-z*u)
                    assert abs(new)/2>=rho/32
                    margin=min(margin,abs(new)/2)
    assert good>0
    emit("same event",tests=trials,balanced_confident=good,minimum_margin=str(margin))


def gradient():
    # Lookup signs are exhaustive on a short list; the potential bound
    # must hold at both boundaries of its linear and quadratic parts.
    def potential(x):
        return 0 if x>=1 else (1-x)**2/2 if x>=0 else F(1,2)-x
    tests=0
    for i,j,k in product(range(-48,49),range(-8,9),range(1,9)):
        x=F(i,16)
        f=F(j,8)
        step=F(1,2**k)
        v=min(1,max(0,1-x))
        assert potential(x+step*f)<=potential(x)-step*v*f+step**2/2
        tests+=1
    emit("potential",tests=tests)


if __name__=="__main__":
    lazy_tail()
    kernel()
    hard_part()
    gradient()
