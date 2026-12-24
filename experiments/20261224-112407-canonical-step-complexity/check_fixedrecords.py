"""Noncommuting products, marginal cut laws, and entropy thresholds."""
from fractions import Fraction as F
import itertools as it
import math
import json
from check_selector import avg, heat, mm


def emit(**row):
    print(json.dumps(row,sort_keys=True))


def add(A,B,c=1):
    return tuple(tuple(x+c*y for x,y in zip(p,q)) for p,q in zip(A,B))


def mag(A):
    return tuple(tuple(abs(x) for x in p) for p in A)


def norm(A):
    return sum(map(sum,mag(A)))/len(A)


def product(I,M):
    for L in M:
        I=mm(I,L)
    return I


def run(layers,record):
    n=len(record)
    J=heat(record)
    I=heat(tuple(range(n)))
    K=avg([I,avg([heat(layer) for layer in layers])])
    assert J==mm(J,J) and K!=mm(mm(J,K),J)
    powers=[I]
    for _ in range(300):
        powers.append(mm(powers[-1],K))
    for s in [1,2,4]:
        l=4
        b=2*l*s+1
        k=2
        U=powers[2*s]
        A=product(I,[powers[s],J,powers[s],J])
        E=add(U,A,-1)
        F0=mag(E)
        assert all(sum(x)<=2 for x in zip(*F0))
        assert all(sum(x)<=2 for x in F0)
        q=F(1,2)
        ex=F(sum(sum(x)>q for x in F0),n)
        rem=I
        covered=add(I,I,-1)
        S=I
        branches=0
        for i in range(l):
            T=add(I,I,-1)
            for mask in it.product([0,1],repeat=i):
                T=add(T,product(I,[A if x else U for x in mask]),(-1)**sum(mask))
                branches+=1
            assert T==rem
            prefix=b-(2*i+1)*s
            lag=2*(k+1)*b-2*(2*i+1)*s
            assert product(I,[powers[prefix],powers[2*k*b],powers[prefix]])==powers[lag]
            T=product(I,[powers[prefix],J,powers[s],J,T])
            covered=add(covered,T)
            rem=mm(rem,E)
            S=mm(S,F0)
            assert norm(rem)<=norm(S)<=q**(i+1)+2**(i+2)*ex
            assert add(covered,mm(powers[b-2*s*(i+1)],rem))==powers[b]
        assert branches==2**l-1
        emit(case="signed paths",n=n,records=len(set(record)),s=s,b=b,
             terms=branches,average_error=str(norm(rem)))


def entropy(p):
    return -sum(float(t)*math.log2(float(t)) for t in p if t)


def exercise(a,b):
    # Reversing the public query order and tagging it equalizes entropy.
    p=tuple(x/2 for x in a+b)
    q=tuple(x/2 for x in b+a)
    h=entropy(p)
    assert abs(h-entropy(q))<1e-10
    dist=sum(abs(x-y) for x,y in zip(p,q))/2
    mixture=entropy([(x+y)/2 for x,y in zip(p,q)])
    if dist>=F(9,10):
        assert mixture-h>.70
        for err in [-.01,.01]:
            k=math.floor(16*(h+err+.35))
            assert 16*(mixture-.01)>k+1 and 16*(h+.01)<k-1
        return 1
    return 0


def info():
    for m in [2,3,4]:
        laws=[tuple(F(x,10) for x in row) for row in it.product(range(11),repeat=m)
              if sum(row)==10]
        # Fixed sparse and dense laws against a full grid.
        left=[p for p in laws if max(p)>=F(9,10)]
        passed=sum(exercise(p,q) for p,q in it.product(left,laws))
        assert passed
        emit(case="entropy thresholds",letters=m,pairs=len(laws)*len(left),far=passed)


if __name__=="__main__":
    run([[0,0,1,1],[0,1,1,2]],[0,1,2,2])
    run([[0,0,1],[0,1,1]],[0,0,1])
    run([[0,0,1,2],[0,1,1,2]],[0,1,1,1])
    info()
