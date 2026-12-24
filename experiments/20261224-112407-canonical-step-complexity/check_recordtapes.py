"""Exact finite checks of signed swap inverses and record-overlap lifting."""
from check_roots import emit
from check_cover import matrix,identity,vec
from check_interleavings import cells
from itertools import product, permutations
from collections import defaultdict
from fractions import Fraction as F


def norm(x):
    return sum(map(abs,x))


def tv(p,q):
    return norm([a-b for a,b in zip(p,q)])/2


def swaptest():
    # Project onto the linear extensions of a small dependence pattern.
    supports=[{1,2,3},{4,5,6},{2,4,7},{8,9,10}]
    def rec(w):
        return tuple(tuple(i for i in w if j in supports[i]) for j in range(1,11))
    words=list(permutations(range(4)))
    pos={w:i for i,w in enumerate(words)}
    N=len(words)
    J=cells(list(map(rec,words)))
    swaps=[list(range(N))]
    for j in range(3):
        row=[]
        for w in words:
            z=w[:j]+w[j:j+2][::-1]+w[j+2:]
            row.append(pos[z] if rec(z)==rec(w) else pos[w])
        assert all(row[row[i]]==i for i in range(N))
        swaps.append(row)
    S=[[F(i==j,2)+F(sum(u[i]==j for u in swaps[1:]),6)
        for j in range(N)] for i in range(N)]
    assert matrix(S,J)==matrix(J,S)==J
    h=[F(1+((i*3+i//2)%7)) for i in range(N)]
    R=6
    powers=[identity(N)]
    for _ in range(R):
        powers.append(matrix(powers[-1],S))
    diff=[a-b for a,b in zip(h,vec(J,h))]
    g=[sum(v)/3 for v in zip(*(vec(A,diff) for A in powers[:R]))]
    Bg=[3*(x-y) for x,y in zip(g,vec(S,g))]
    assert Bg==[x-y for x,y in zip(h,vec(powers[R],h))]
    mass=[v*v for v in h]
    tests=0
    for target in range(4):
        # A rare event chosen for the check only, independent of h.
        bad=[F(w[0]==target and w[3]==(target+1)%4) for w in words]
        mean=F(0)
        for u in swaps:
            e=[bad[i] for i in u]
            right=F(0)
            for A in powers[:R]+[J]:
                q=vec(A,e)
                mean+=sum(q)
                assert sum(q)==sum(e)
                a=sum(x*y for x,y in zip(q,mass))
                b=sum(x*y for x,y in zip(vec(A,mass),e))
                assert a==b
                right+=a
                tests+=1
            lhs=sum(x*y*y for x,y in zip(e,g))
            assert lhs<=F(2*R*R,9)*right
        assert mean/(4*(R+1))==sum(bad)
    emit("diagnostic",powers=R,words=N,transpose_checks=tests)


def lift():
    K=cells([0,1,1,2],F(1,2))
    J=cells([0,0,1,1])
    powers=[identity(4)]
    for _ in range(6):
        powers.append(matrix(powers[-1],K))
    probs=[[F(a,4) for a in raw] for raw in product(range(5),repeat=4) if sum(raw)==4]
    steps=cases=0
    for p,q in product(probs,repeat=2):
        bound=0
        for s in (2,3,4):
            a,b=vec(powers[s],p),vec(powers[s],q)
            aj,bj=vec(J,a),vec(J,b)
            reduced=lambda z:[z[0]+z[1],z[2]+z[3]]
            assert tv(aj,bj)==tv(reduced(a),reduced(b))
            assert tv(a,b)<=tv(aj,bj)+tv(a,aj)+tv(b,bj)
            bound+=tv(aj,bj)+tv(a,aj)+tv(b,bj)
            steps+=1
        assert tv(vec(powers[4],p),vec(powers[4],q))<=bound/3
        cases+=1
    emit("shared time",comparisons=steps,pairs=cases)


if __name__=="__main__":
    swaptest()
    lift()
