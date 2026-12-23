"""Exact wire-list fibers, path coupling and finite information checks."""
from check_prefix import emit
from collections import Counter, defaultdict
from itertools import product, combinations, permutations
from fractions import Fraction as Q
from math import log, sqrt

GATES = [(0,1,2),(3,4,5),(2,5,6),(7,8,9)]
SUPPORTS = list(map(set,GATES))


def record(word):
    return tuple(tuple(i for i in word if wire in SUPPORTS[i])
                 for wire in range(10))


def move(word,j):
    other = list(word)
    if SUPPORTS[word[j]].isdisjoint(SUPPORTS[word[j+1]]):
        other[j],other[j+1]=other[j+1],other[j]
    return tuple(other)


def fibers():
    total = links = repeats = checks = 0
    for m in range(1,7):
        groups = defaultdict(list)
        for word in product(range(4),repeat=m):
            groups[record(word)].append(word)
            total+=1
        for fiber in groups.values():
            if len(set(fiber[0]))<m:
                repeats += 1
            q=[fiber[0]]
            reached = set(q)
            for x in q:
                for i in range(m-1):
                    y=move(x,i)
                    if y not in reached:
                        reached.add(y)
                        q.append(y)
            assert reached==set(fiber)
            links += 1
            if m==1:
                continue
            for x,y in product(fiber,repeat=2):
                change = [i for i in range(m) if x[i]!=y[i]]
                if len(change)!=2:
                    continue
                i,j = change
                if any(not SUPPORTS[x[t]].isdisjoint(SUPPORTS[x[k]])
                       for t in (i,j) for k in range(i+1,j)):
                    continue
                if not SUPPORTS[x[i]].isdisjoint(SUPPORTS[x[j]]):
                    continue
                maximum=0
                for a in range(m-1):
                    for coin in (0,1):
                        u = move(x,a) if coin else x
                        coin2 = coin ^ (i==a and j==a+1)
                        v = move(y,a) if coin2 else y
                        diffs = [s for s in range(m) if u[s]!=v[s]]
                        d = 0 if not diffs else max(diffs)-min(diffs)
                        # If one outward move succeeds, a transposition
                        # plus one adjacent exchange has this same cost.
                        maximum+=d*(a+1)*(m-a-1)
                k = (m**3-m)//6
                assert maximum<=2*(k-1)*(j-i)
                checks += 1
    emit("wire order connected classes and valid transposition couplings",
         lengths=[1,6], words=total, fibers=links,
         fibers_with_repetition=repeats, edges=checks)


def info():
    # Finite product-law examples. The word is an interleaving
    # of four fully disjoint events in two independent blocks.
    independent = [(0,1),(1,0)]
    points = list(product(independent,repeat=2))
    ent = partitions = 0
    for code in product(range(4),repeat=4):
        # A binary observation with rational conditional probabilities.
        probs = [Q(t,3) for t in code]
        avg = sum(probs)/4
        def h(p):
            return 0 if p in (0,1) else -p*log(p)-(1-p)*log(1-p)
        I = h(avg)-sum(map(h,probs))/4
        d = 0
        for i,j in product(range(4),repeat=2):
            if sum(a!=b for a,b in zip(points[i],points[j]))==1:
                u,v = probs[i],probs[j]
                d += ((sqrt(u)-sqrt(v))**2+(sqrt(1-u)-sqrt(1-v))**2)/4
        tv = sum(abs(p-avg) for p in probs)/4
        assert tv<=2*sqrt(d/8)+1e-14
        assert I<=(2+log(2))*d/2+1e-14
        ent+=1
        for A in product(range(2),repeat=4):
            for a in set(A):
                ids=[i for i,x in enumerate(A) if x==a]
                q = sum(probs[i] for i in ids)/len(ids)
                pa = Q(len(ids),4)
                def kl(p,r):
                    return 0 if p==0 else p*log(p/r)
                gap = kl(q,avg)+kl(1-q,1-avg)
                rhs = (2-log(pa))*((sqrt(q)-sqrt(avg))**2+
                                      (sqrt(1-q)-sqrt(1-avg))**2)
                assert gap<=rhs+1e-14
                partitions+=1
    emit("conditional information and total variation", laws=ent,
         marginal_bounds=partitions, tolerance=1e-14)


if __name__=="__main__":
    fibers()
    info()
