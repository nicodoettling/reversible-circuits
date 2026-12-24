"""Exact checks for the word triple, adaptive choices and different branch."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from check_selector import avg, heat, log, mm


def matrix(layers,t):
    n=len(layers[0])
    S=range(n)
    eye=heat(list(S))
    K=avg([eye,avg([heat(layer) for layer in layers])])
    L=[eye]
    for _ in range(2*t+3):
        L.append(mm(L[-1],K))
    for j in range(2*t+2):
        m=j//2
        if j%2:
            mid=avg([eye,avg([mm(heat(layer), heat(layer)) for layer in layers])])
            assert mm(mm(L[m],mid),L[m])==L[j]
        else:
            assert mm(L[m],L[m])==L[j]
    P=L[t]
    path,star,hybrid={},{},{}
    for a,b,c in product(S,repeat=3):
        path[a,b,c]=P[a][b]*P[b][c]/n
        assert path[a,b,c]==P[b][a]*P[b][c]/n
        star[a,b,c]=sum(row[a]*row[b]*row[c] for row in P)/n
        hybrid[a,b,c]=sum(row[a]*row[b]*P[b][c] for row in P)/n
        assert hybrid[a,b,c]==L[2*t][a][b]*P[b][c]/n
    for p in (path,star,hybrid):
        assert sum(p.values())==1
    assert all(star[k]==star[w] for k in star for w in permutations(k))
    g=sum(max(w-path[b,a,c],F(0)) for (a,b,c),w in path.items())
    # A test for path against first-swap, then a solver on path or star.
    f=lambda a,b,c:int(path[a,b,c]>path[b,a,c])
    sign=lambda a,b,c:f(a,b,c)-f(b,a,c)
    means=[sum(sign(*key)*w for key,w in p.items()) for p in (path,star)]
    assert means==[g,0]
    assert [(-1)**i*(w/2-g/4)/2 for i,w in enumerate(means)]==[g/8]*2
    # Adaptive third query. Last phase can depend on both replies.
    route=lambda x,y:((x+2*y)%2,t+(x*y+x+y)%3)
    pred=lambda x,y,z:int((x+3*y+z)%n<=y)
    sums=[F(0)]*3
    shift,edge=Counter(),Counter()
    for u,x,y,z in product(S,repeat=4):
        j,h=route(x,y)
        v=(x,y)[j]
        w=P[u][x]*P[u][y]*pred(x,y,z)/n
        a,b,c=w*P[u][z],w*L[h][u][z],w*L[h][v][z]
        sums=[p+q for p,q in zip(sums,(a,b,c))]
        shift[h]+=b-a
        edge[j,h]+=c-b
    assert sums[0]==sum(w*pred(*k) for k,w in star.items())
    assert sums[2]==sum(L[2*t][x][y]*L[route(x,y)[1]][(x,y)[route(x,y)[0]]][z]*
                         pred(x,y,z)/n for x,y,z in product(S,repeat=3))
    assert sums[2]-sums[0]==sum(shift.values())+sum(edge.values())
    log(case="three",states=n,marks=len(layers),t=t,clock_tests=2*t+2,
        swap_gap=str(g),adaptive=[str(v) for v in sums],solver_bias=str(g/8))


def different(m):
    n=2*m
    S=range(n)
    def swap(z):
        return tuple(j^1 if j//2==z else j for j in S)
    def comp(v,u):
        return tuple(v[j] for j in u)
    fallback=list(permutations([swap(k) for k in range(3)]))
    nroot=0
    cases=0
    for u in (tuple(S),tuple(reversed(S)),tuple((j*3+1)%n for j in S)):
        if len(set(u))!=n:
            continue
        nroot+=1
        law=Counter()
        for z in product(range(m),repeat=3):
            for fail in product([0,1],repeat=3):
                if len(set(z))<3 or any(fail):
                    law.update(fallback)
                else:
                    ys=[comp(swap(i),u) for i in z]
                    for i,j in permutations(range(3),2):
                        x=u.index(2*z[i])
                        assert ys[i][x]!=ys[j][x]
                    law[tuple(ys)]+=6
                cases+=1
        assert all(len(set(k))==3 for k in law)
        assert all(law[k]==law[p] for k in law for p in permutations(k))
        assert sum(law.values())==6*8*m**3
    log(case="different",patterns=m,roots=nroot,pattern_failure_cases=cases)


if __name__=="__main__":
    for base in [[[0,1,2]],[[0,0,0]],[[0,0,1,1],[0,1,1,2]]]:
        for t in (1,2,7):
            matrix(base,t)
    for m in (3,4,5):
        different(m)
