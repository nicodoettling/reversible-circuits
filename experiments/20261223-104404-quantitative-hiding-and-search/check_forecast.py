"""Exact local forecasts, overlap, and exceptional boundary checks."""
from fractions import Fraction
from itertools import product, permutations
from collections import Counter, defaultdict
import json


def emit(**kw):
    print(json.dumps(kw,sort_keys=True))


def prod(w):
    # Positive gates on three wires are the three star swaps of weight 2,3.
    a = [0,1,2,3]
    for g in w:
        a[3],a[g] = a[g],a[3]
    return tuple(a)


def combine(a,b):
    return tuple(a[j] for j in b)


def inv(a):
    return tuple(a.index(i) for i in range(len(a)))


def local():
    fibers = defaultdict(list)
    for w in product(range(3),repeat=4):
        fibers[prod(w)].append(w)
    unequal = 0
    for end in (0,-1):
        for c,ws in fibers.items():
            counts = Counter(w[end] for w in ws)
            unequal += len(set(counts.values())) > 1
            for g in range(3):
                p = Fraction(counts[g],len(ws))
                assert sum(int(w[end]==g)-p for w in ws)==0
                for w in ws:
                    centered = int(w[end]==g) - p
                    plus = sum(Fraction(1+int(w[end]==g)-int(v[end]==g),2)
                               for v in ws)/len(ws)
                    assert 2*plus-1 == centered
    assert unequal > 0
    for x in product(range(3),repeat=7):
        a,b = prod(x[:3]),prod(x[4:])
        u,v,g = prod(x[:4]),prod(x[3:]),prod(x[3:4])
        assert (combine(u,inv(g)), x[3], b) == (a,x[3],combine(inv(g),v))
        assert (combine(u,inv(g)), x[3], b) == (a,x[3],b)
    emit(width=3, quadruples=81, products=len(fibers),
         nonuniform_ends=unequal, interfaces=3**7)


def layouts(m):
    q = [3]*3+[4]*m
    starts = set()
    for _ in range(3*m+1):
        i = 0
        for a in q:
            if a==4:
                starts.add(i)
            i += a
        for j in range(len(q)-1):
            if q[j:j+2] == [3,4]:
                q[j:j+2] = [4,3]
                break
    assert q == [4]*m+[3]*3
    last = 4*m+5
    assert starts == {4*a+3*b for a in range(m) for b in range(4)}
    missing = set(range(last+1))-starts
    assert missing == {1,2,5,last-1,last-2,last-5}
    assert all(any(j in starts for j in range(i-2,i+1)) for i in range(last+3))
    emit(fields=m+3,steps=3*m,missing=sorted(missing))


def transfer():
    # Two equal-product patterns and physical helper gates on disjoint triples.
    u = ((0,1,2),(0,1,2),(0,2,1),(0,1,2))
    v = ((1,2,0),(1,2,0),(0,2,1),(0,1,2))
    count=0
    for index in (1,2,5):
        distance = {1:2,2:1,5:1}[index]
        for reverse in (False,True):
            for exterior in set(permutations([(3,4,5),(6,7,8),(9,10,11),u[0],u[1]])):
                ids = [i for i,f in enumerate(exterior) if min(f) >= 3][:distance]
                for src,dst in ((u,v),(v,u)):
                    w = u[:1]*index + src + exterior
                    goal = u[:1]*index + dst + exterior
                    if reverse:
                        w,goal = w[::-1],goal[::-1]
                    seq = []
                    for j,i in enumerate(ids):
                        for t in range(index+4+i,index+j,-1):
                            seq.append(len(w)-t-1 if reverse else t-1)
                    a=list(w)
                    def swap(t):
                        assert not set(a[t]).intersection(a[t+1])
                        a[t],a[t+1] = a[t+1],a[t]
                    for t in seq:
                        swap(t)
                    j = index+distance
                    if reverse:
                        j = len(a)-j-4
                    assert tuple(a[j:j+4]) == (src[::-1] if reverse else src)
                    a[j:j+4] = dst[::-1] if reverse else dst
                    for t in seq[::-1]:
                        swap(t)
                    assert tuple(a) == goal
                    count+=1
    emit(transports=count, helpers=[1,2])


if __name__ == "__main__":
    local()
    for m in (3,4,5,6,8,17,64):
        layouts(m)
    transfer()
