"""Tiny transcript distributions and the two laws of a stationary edge."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb

from check_endpoint import report


def dist(l,r):
    return sum(abs(l.get(u,0)-r.get(u,0)) for u in l.keys()|r.keys())/2


def transcript(A,rule,q):
    # A query may depend on all preceding responses. It may repeat.
    observed=()
    for _ in range(q):
        y=rule(observed)
        observed+=(A[y],)
    return observed


def law(gen,rule,q):
    c=Counter(transcript(A,rule,q) for A in gen)
    return {u:Q(v,c.total()) for u,v in c.items()}


def queries():
    n=3
    m=7
    k=3
    rules=[lambda seq:len(seq)%n,lambda seq:sum(seq)%n,
           lambda seq:(len(seq)+sum((i+1)*v for i,v in enumerate(seq)))%n,
           lambda seq:seq[-1]%n if seq else 0]
    for q in range(1,5):
        d=[]
        for r in rules:
            high=law(permutations(range(m),n),r,q)
            plain=law(product(range(m),repeat=n),r,q)
            low=law((tuple(p[y] for y in h)
                     for h in product(range(k),repeat=n)
                     for p in product(range(m),repeat=k)),r,q)
            assert dist(high,plain) <= Q(comb(n,2),m)
            assert dist(low,plain) <= Q(comb(q,2),k)
            assert dist(low,high)<=dist(low,plain)+dist(high,plain)
            d.append(str(dist(low,high)))
        report("adaptive transcript", queries=q, inputs=n, outputs=m,
               addresses=k, gaps=d)


def weighted():
    den=8
    for blocks in [[(0,1,2,3)],[(0,1),(2,3)],[(0,),(1,),(2,3)]]:
        checks=0
        for p in product(range(den+1),repeat=4):
            left=Counter()
            right=Counter()
            mean=0
            for b in blocks:
                for x,y in product(b,repeat=2):
                    w=Q(1,4*len(b))
                    mean+=w*abs(p[x]-p[y])/den
                    for i in [0,1]:
                        left[x,y,i]+=w*(p[x] if i else den-p[x])/den
                        right[x,y,i]+=w*(p[y] if i else den-p[y])/den
            assert mean==dist(left,right)
            assert sum(left.values())==sum(right.values())==1
            checks+=1
        report("edge average", blocks=blocks, terminal_rules=checks)


if __name__=="__main__":
    queries()
    weighted()
