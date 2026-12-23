"""Finite controls for alternating times, root selectors and unmarked prediction."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb
from json import dumps
from pathlib import Path
import importlib.util


file = Path(__file__).resolve().parents[1] / '20261221-141808-unmarked-clock' / 'check.py'
spec = importlib.util.spec_from_file_location('clockproof',file)
clockproof = importlib.util.module_from_spec(spec)
spec.loader.exec_module(clockproof)


def emit(test,**values):
    print(dumps(dict(test=test,**values), sort_keys=True))


def add(a,b,c=1):
    return [[x+c*y for x,y in zip(u,v)] for u,v in zip(a,b)]


def scale(a,c):
    return [[x*c for x in u] for u in a]


def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def norm(a):
    return max(sum(map(abs,row)) for row in a)


def matrix_tests():
    eye = [[Q(i==j) for j in range(3)] for i in range(3)]
    def redraw(i,j):
        return [[Q(1,2) if a in (i,j) and b in (i,j) else Q(a==b)
                 for a in range(3)] for b in range(3)]
    r,s = redraw(0,1),redraw(1,2)
    assert mul(r,s) != mul(s,r)
    k = scale(add(scale(eye,2),add(r,s)),Q(1,4))
    a = add(eye,k,-1)
    def step(v):
        return scale(add(mul(a,v),mul(v,a)),Q(1,2))
    powers = [eye]
    for j in range(100):
        powers.append(mul(powers[-1],k))
    for t in (1,2,3,4,5,7,9,21,99):
        for d in (add(eye,r,-1),add(eye,s,-1)):
            u = scale(eye,0)
            for j in range(t):
                u = add(u,mul(mul(powers[j],d),powers[t-1-j]),Q((-1)**j,t))
            boundary = scale(add(mul(u,k),mul(k,u)),t)
            assert boundary == add(mul(d,powers[t]),mul(powers[t],d),(-1)**(t-1))
            if t%2:
                left = mul(d,boundary)
                assert add(left,mul(left,d),Q(-1,2)) == mul(d,powers[t])
            remainder = u
            piece = scale(boundary,Q(1,2*t))
            total = scale(eye,0)
            for j in range(12):
                total = add(total,piece)
                remainder = step(remainder)
                piece = step(piece)
                assert add(total,remainder) == u
                assert norm(remainder) <= 2
        emit("noncommuting projections",time=t,boundaries=2,series=24,odd=bool(t%2))
    # A two-state commuting case where the even boundary vanishes.
    d = add(eye,r,-1)
    lazy = scale(add(eye,r),Q(1,2))
    assert mul(d,mul(lazy,lazy)) == mul(mul(lazy,lazy),d)
    assert norm(mul(d,mul(lazy,lazy)))>0
    emit("even commuting boundary", T=2, vanished=True)


def sign(s,i):
    return (-1)**((s&i).bit_count())


def selectors():
    for n,w in ((5,5),(6,9),(7,17)):
        perms = list(permutations(range(n)))
        target = (2,1,3,0,4)
        rank = {f:i for i,f in enumerate(permutations(range(n),5))}
        h = 1 << (w-1).bit_length()
        keep = len(rank)//h*h
        count = Counter()
        for perm in perms:
            r = rank[tuple(perm[j] for j in target)]
            if r < keep:
                count[r%h] += 1
        assert len(count)==h and len(set(count.values()))==1
        assert sum(count.values())*2 >= len(perms)
        for i,j in product(range(w),repeat=2):
            assert sum(v*sign(s,i)*sign(s,j) for s,v in count.items()) == \
                   int(i==j)*sum(count.values())
        emit("wire relabeling",n=n,marks=w,tuples=len(rank),retained=sum(count.values()),
             permutations=len(perms),products=w*w)
    for i,j in product(range(4),repeat=2):
        agree = sum(sign(s,i)==sign(s,j) for s in range(1,4))
        assert agree == (3 if i==j else 1)
    emit("four-way character conversion",pairs=16)


def native():
    # Three wires and five letters give two marks. Use target of the first
    # letter as a one-name selector and reject the highest rank in the reduction.
    c = clockproof.Chain(5)
    assert c.w == 2
    for t in (1,2,3,5):
        val = [Q(int((7*j+j*j)%13 < 4)) for j in range(c.n)]
        powers = c.powers(val,t)
        # Calculate alternating insertion on the fixed terminal test.
        signed = []
        for i in range(c.w):
            v = [Q(0)]*c.n
            for j in range(t):
                post = powers[t-1-j]
                diff = [u-r for u,r in zip(post,c.proj(post,i))]
                term = c.powers(diff,j)[-1]
                v = [x+Q((-1)**j,t)*z for x,z in zip(v,term)]
            signed.append(v)
        # Sample a prescribed bit via the coin and compare to ordinary transitions.
        for s in range(2):
            pm = []
            for b in (1,-1):
                v = [Q(0)]*c.n
                for j in range(t):
                    post = powers[t-1-j]
                    for i in range(c.w):
                        lazy = b*(-1)**j*sign(s,i)
                        chosen = post if lazy==1 else c.proj(post,i)
                        term = c.powers(chosen,j)[-1]
                        v = [x+z/(t*c.w) for x,z in zip(v,term)]
                pm.append(v)
            for x in range(c.n):
                assert (pm[0][x]+pm[1][x])/2 == powers[t][x]
                assert pm[0][x]-pm[1][x] == sum(sign(s,i)*signed[i][x] for i in range(c.w))/c.w
        emit("native conditioned sign",times=t,words=c.n,rows=2,marks=2)


def smoothing():
    for t in (1,3,7,23,48,121):
        for b in range(1,min(15,t)+1):
            # Powers of the nonlazy P in (I-K)^b K^t.
            coeff = [sum((-1)**j*comb(b,j)*comb(t,l-j) for j in range(b+1)
                         if 0<=l-j<=t) for l in range(b+t+1)]
            mass = Q(sum(map(abs,coeff)),2**(t+b))
            assert mass**2 <= Q(4*b,t)**b
        emit("binomial smoothing",time=t,orders=min(15,t))


if __name__ == "__main__":
    matrix_tests()
    selectors()
    native()
    smoothing()
