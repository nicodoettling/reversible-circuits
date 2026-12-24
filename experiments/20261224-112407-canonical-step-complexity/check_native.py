"""Exact finite checks of the prefix scan, fiber comparison and stopping argument."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
import json


def emit(case, **vals):
    print(json.dumps(dict(case=case, **vals), default=str, sort_keys=True))


def traversal(k):
    stack = [()]
    frames = [tuple(stack)]
    leaves = 0
    universe = tuple(product(range(2),repeat=k))
    while stack:
        front = stack.pop(0)
        if len(front)==k:
            assert front==universe[leaves]
            leaves += 1
        else:
            stack = [front+(0,),front+(1,)]+stack
        assert len(stack)<=k+1
        # The pending cubes partition exactly the as-yet unprocessed suffix.
        expanded = tuple(s+t for s in stack for t in product(range(2),repeat=k-len(s)))
        assert expanded==universe[leaves:]
        frames.append(tuple(stack))
    assert leaves==2**k and len(frames)==2**(k+1)
    emit("cube traversal",variables=k,frames=len(frames),peak=max(map(len,frames)))


def rec(word):
    wires = [(0,1,2),(3,4,5),(0,3,6)]
    return tuple(tuple(t for t in word if i in wires[t]) for i in range(7))


def glue(w,z):
    return tuple(x+y for x,y in zip(w,z))


def fibers(l,m):
    letters=range(3)
    allwords=Counter(rec(w) for w in product(letters,repeat=m))
    tails=Counter(rec(z) for z in product(letters,repeat=m-l))
    count=0
    maximum=0
    # All letters commute, so any permutation of four given prefix letters
    # is an admissible replacement. Count the contributing representatives.
    for p in product(letters,repeat=l):
        here=set()
        for z,f in tails.items():
            a=glue(rec(p),z)
            assert a not in here
            here.add(a)
            assert f<=allwords[a]<=m**l*f
            maximum=max(maximum, F(allwords[a],f))
            q=tuple(reversed(p[:4]))+p[4:]
            b=glue(rec(q),z)
            assert f<=allwords[b]
            count+=1
    emit("fiber comparison",prefix=l,total=m,comparisons=count,
         suffix_records=len(tails),max_ratio=maximum)


def binomial(t,h):
    a,b=([F(comb(s,k),2**s) for k in range(t+1)] for s in (t,t-h))
    tv=sum(abs(x-y) for x,y in zip(a,b))/2
    loss=sum(x for x,y in zip(a,b) if y<x/2)
    assert loss<=2*tv and tv<=h*max(b)
    emit("padded lag",T=t,H=h,tv=float(tv),exception=float(loss))


def scan():
    # Keep exact dyadic likelihoods. Compare log sums as products.
    g = F(1,16)
    samples = [0,g**12,g**5/2,g**4,g**2,F(1),g**(-1),g**(-2)]
    cases = crossings = covered = 0
    for inner in product(samples,repeat=4):
        ratios = (F(1),)+inner
        refutable = min(ratios)>=g**4
        if not refutable and ratios[-1]:
            continue
        accepted = True
        computed = F(1)
        for i,j in zip(ratios,ratios[1:]):
            # Includes a zero at the next vertex but never at the current one.
            assert i>=g**5 and i+j>0
            theta = i/(i+j)
            assert (1-theta)/theta==j/i
            used=max(g**10,min(g**(-10),(1-theta)/theta))
            computed*=used
            covered+=1
            if computed<g**4/4:
                accepted=False
                crossings+=1
                break
        assert accepted==refutable
        cases+=1
    emit("threshold scan",cases=cases,comparisons=covered,crossings=crossings)


def projection():
    # Exact path laws on a lazy nearest-neighbor chain with reflecting ends.
    for T in (2,4,8):
        D = 2*T+2
        y = 0
        steps = [[int(i==j) for j in range(D+1)] for i in range(D+1)]
        for t in range(T):
            tmp = []
            for x in range(D+1):
                tmp.append([2*steps[x][z]+steps[max(0,x-1)][z]+steps[min(D,x+1)][z]
                            for z in range(D+1)])
            steps = tmp
        visits = 0
        for c,p in enumerate(steps[y]):
            if not p:
                continue
            product_ratio = F(1)
            for x in range(D):
                a,b = steps[x][c],steps[x+1][c]
                assert a and product_ratio==F(a,p)
                theta = F(a,a+b)
                product_ratio *= (1-theta)/theta
                visits+=1
                if not product_ratio:
                    break
            assert not product_ratio and not steps[D][c]
        emit("disjoint supports",T=T,comparisons=visits,diameter=D)


for k in (1,4,8):
    traversal(k)
for l,m in [(4,6),(5,8)]:
    fibers(l,m)
for t,h in [(32,1),(1024,3),(2048,5)]:
    binomial(t,h)
scan()
projection()
