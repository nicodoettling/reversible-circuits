"""Exact local checks for the fixed disjoint swap implication."""
from itertools import permutations, product, combinations
from fractions import Fraction as Q
from collections import Counter

from check_prefix import emit
from check_time import avg, I, mm
from math import log


def proposals():
    windows = orders = 0
    for m in range(8,21):
        for start in range(m-7):
            x = list(range(10,10+m))
            x[start:start+8]=list('rstpggbc')
            y = x.copy()
            y[start+3],y[start+4]=y[start+4],y[start+3]
            for i in range(m-3):
                windows += 1
                u,v = x[i:i+4],y[i:i+4]
                if i<start or i>=start+5:
                    assert u==v
                elif 1 <= i-start <= 3:
                    assert Counter(u)==Counter(v)
                    assert x[:i]==y[:i] and x[i+4:]==y[i+4:]
                elif i==start:
                    assert len(set(u))==len(set(v))==4
                else:
                    assert i==start+4 and ''.join(u)=='ggbc'
                    assert len(set(v))==4
                for w in [u,v]:
                    if len(set(w))==4:
                        for perm in permutations(w):
                            inds = [w.index(t) for t in perm]
                            assert sum(a>b for a,b in combinations(inds,2))<=6
                            orders += 1
    emit("first and last frames, proposal types and reorderings",
         windows=windows, orders=orders)


def gather():
    count = 0
    for n in range(6,12):
        for helpers in combinations(range(n),6):
            for side in (0,1):
                sq = ['g','g']
                words = list(range(n))
                seq = sq+words if side==0 else words+sq
                rest = [t for t in words if t not in helpers]
                frame = list(helpers[:4])+sq+list(helpers[4:])
                final = frame+rest if side==0 else rest+frame
                path = []
                for i,v in enumerate(final):
                    j = seq.index(v,i)
                    while j>i:
                        assert seq[j] in helpers or seq[j-1] in helpers
                        seq[j],seq[j-1] = seq[j-1],seq[j]
                        path.append(j)
                        j -= 1
                assert seq==final and len(path)<=6*(n+2)
                for j in path[::-1]:
                    seq[j],seq[j-1] = seq[j-1],seq[j]
                assert seq==(sq+words if side==0 else words+sq)
                count += 1
    emit("gather and reverse from either side", layouts=count)


def search():
    tests=0
    for m in range(2,10):
        for edges in product((False,True),repeat=m-1):
            components = [[0]]
            for i,ok in enumerate(edges):
                if not ok:
                    components.append([])
                components[-1].append(i+1)
            assert sum(Q(1,len(c)) for c in components for _ in c)==len(components)
            for i,ok in enumerate(edges):
                if not ok:
                    continue
                chosen = [j for j in components if i in j][0]
                assert i+1 in chosen
                for d0,d1 in product((Q(0), Q(1,3),Q(1)),repeat=2):
                    p = (len(components)-1+d0+(1-d1))/m
                    assert p-Q(len(components),m)==(d0-d1)/m
                    tests+=1
    emit("single insertion intervals and excess", tests=tests)


def information():
    nonhold = [avg(I,[I[1],I[0],I[2]]),avg(I,[I[0],I[2],I[1]])]
    k = avg(I,avg(*nonhold))
    p = I
    s = range(3)
    for t in range(1,13):
        p = mm(k,p)
        inc = 0
        zeta = 0
        for x,v,z in product(s,repeat=3):
            mass = k[x][v]*p[v][z]/3
            if mass:
                den = sum(k[x][u]*p[u][z] for u in s)
                inc += float(mass)*log(float(p[v][z]/den))
        for perm in [[1,0,2],[0,2,1]]:
            for x,z in product(s,repeat=2):
                q,r = p[x][z],p[perm[x]][z]
                if q+r:
                    zeta += (q-r)**2/(12*(q+r))
        assert float(zeta)<=4*inc+1e-14 and inc<=log(3)/(t+1)+1e-14
    emit("exact biases and numerical log bounds for two heat baths",
         times=12, tolerance=1e-14)


if __name__=="__main__":
    proposals()
    gather()
    search()
    information()
