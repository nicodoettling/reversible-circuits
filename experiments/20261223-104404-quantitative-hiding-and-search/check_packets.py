"""Finite controls for larger unordered packets and fallback products."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import factorial, log, sqrt
from collections import defaultdict
from check_prefix import emit
from check_threshold import execute,truth


def var(v):
    m=sum(v)/Q(len(v))
    return sum((x-m)**2 for x in v)/len(v)


def shuffle():
    cases=cur=0
    for b in range(4,8):
        domain=list(permutations(range(b)))
        classes=[]
        for i in range(b-3):
            groups=defaultdict(list)
            for x in domain:
                groups[x[:i]+x[i+4:]].append(x)
            assert all(len(group)==24 for group in groups.values())
            classes.append(list(groups.values()))
        for seed in range(7):
            f={x:(sum((i+seed+1)**2*(k+1)**3 for i,k in enumerate(x))%
                  (7+seed)) for x in domain}
            energies=[sum(var([f[x] for x in g]) for g in groups)/len(groups)
                      for groups in classes]
            assert var(f.values())<=2*b**4*sum(energies)
            cases+=1
            for i in range(b-1):
                def swap(x):
                    return x[:i]+(x[i+1],x[i])+x[i+2:]
                assert sum((f[x]-f[swap(x)])**2 for x in domain)<=(
                      4*len(domain)*energies[min(i,b-4)])
                cur+=1
    emit("Full conditional shuffles in four through seven slots",scores=cases,
         adjacent_checks=cur)


def products():
    wires=12
    start={i:truth(i,wires) for i in range(wires)}
    gates=[(3*i,3*i+1,3*i+2) for i in range(4)]
    gates.extend([(0,2,1),(0,1,4),(1,3,7)])
    classes=defaultdict(set)
    orders=0
    for w in product(gates,repeat=4):
        key=tuple(execute(w,start).values())
        disjoint=len({a for g in w for a in g})==12
        classes[key].add(tuple(sorted(w)) if disjoint else None)
        orders+=disjoint
    disjoint_sets=sum(len(set(a for g in w for a in g))==12 for w in combinations(gates,4))
    assert orders==factorial(4)*disjoint_sets and all(len(h)==1 for h in classes.values())
    emit("All four-slot words in a seven-letter alphabet on twelve wires",
         words=len(gates)**4,classes=len(classes),disjoint=orders)


def probabilities():
    cases=0
    for n in range(12,61):
        for b in range(4,n//3+1,4):
            q=Q(1)
            for i in range(b):
                for j in range(3):
                    q*=Q(n-3*i-j,n-j)
            assert 0<q<=1 and 1-q<=Q(9*b*(b-1),2*n)
            cases+=1
    emit("Exact disjoint packet probabilities",cases=cases)


def information():
    checks=0
    # Compare average divergence, centered square roots and pairwise distances
    # on exact small likelihoods before evaluating the real-valued inequality.
    for values in product(range(5),repeat=4):
        ps=[Q(j,4) for j in values]
        p=sum(ps)/4
        if p in [0,1]:
            continue
        def kl(v,x):
            return sum(float(a)*log(a/b) for a,b in [(v,x),(1-v,1-x)] if a)
        def hs(v,x):
            return (sqrt(v)-sqrt(x))**2+(sqrt(1-v)-sqrt(1-x))**2
        e=sum(kl(v,p) for v in ps)/4
        h=sum(hs(v,p) for v in ps)/4
        h2=sum(hs(v,x) for v in ps for x in ps)/16
        assert h<=e+1.e-12 and h<=h2+1.e-12 and e<=8*(1+log(4))*h+1.e-12
        checks+=1
    emit("Four-point binary channels on a five-value grid",cases=checks)


if __name__=="__main__":
    shuffle()
    products()
    probabilities()
    information()
