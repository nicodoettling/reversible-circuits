"""Exact finite checks of the weight-two and weight-three certificate."""
from collections import Counter,defaultdict
from itertools import product, permutations, combinations
from math import comb
from fractions import Fraction as Q
from check_prefix import emit


def gates(n):
    return [(1<<i|1<<j,1<<t) for i,j in combinations(range(n),2)
            for t in range(n) if t!=i and t!=j]


def subset(a,b):
    return a & b == a


def good(word):
    for i,(c,t) in enumerate(word):
        for j,(d,u) in enumerate(word):
            if i==j:
                continue
            if subset(d,c|t):
                return False
            if d&t:
                for h,(v,_) in enumerate(word):
                    if h not in (i,j) and subset(v,c|t|d|u):
                        return False
    return True


def certify(p,k,inputs):
    w=[(x,p[x]^x) for x in inputs if p[x]!=x]
    if len(w)!=k or any(t.bit_count()!=1 or t&c for c,t in w):
        return None
    if not good(w):
        return None
    order=set()
    for i,(c,t) in enumerate(w):
        for j,(d,u) in enumerate(w):
            if i!=j and t&d:
                start=c|(d^t)
                assert start.bit_count()==3
                if p[start]==start^t:
                    order.add((j,i))
                elif p[start]==start^t^u:
                    order.add((i,j))
                else:
                    return None
    return {tuple(w[i] for i in perm)
            for perm in permutations(range(k))
            if all(perm.index(i)<perm.index(j) for i,j in order)}


def enumerate_words(n,k):
    gs=gates(n)
    tables={(c,t):bytes(a^t if subset(c,a) else a for a in range(1<<n))
            for c,t in gs}
    init=bytes(range(1<<n))
    def evaluate(w):
        p=init
        for g in w: # execution order
            p=bytes(map(tables[g].__getitem__,p))
        return p
    if not gs and k:
        assert n<3
        return
    classes=defaultdict(list)
    for w in product(gs,repeat=k):
        classes[evaluate(w)].append(w)
    inputs=[x for x in init if x.bit_count()==2]
    sizes=Counter()
    for p,words in classes.items():
        pred=certify(p,k,inputs)
        assert all(good(w)==(pred is not None) for w in words)
        if pred is not None:
            assert set(words)==pred
            sizes[len(words)]+=1
    count=sum(x*y for x,y in sizes.items())
    emit("complete same-product fibers",n=n,k=k,words=len(gs)**k,
         products=len(classes),certified_products=sum(sizes.values()),
         certified_words=count,sizes=sorted(sizes.items()))


def patterns():
    pairs=triples=0
    for n in range(3,10):
        gs=gates(n)
        total=sum(not good((g,h)) for g,h in product(gs,repeat=2))
        assert Q(total,len(gs)**2)==(5-Q(2,n-2))/comb(n,2)
        pairs+=len(gs)**2
    # Supports in cyclic order with private wires 3,4,5.
    groups=[]
    for i in range(3):
        triple={i,(i+1)%3,i+3}
        mask=sum(1<<a for a in triple)
        groups.append([(mask^(1<<t),1<<t) for t in triple])
    for w in product(*groups):
        triples+=not good(w)
    assert triples==12
    emit("pair and loose triangle orientations",ordered_pairs=pairs,
         triangle_assignments=27,rejected_assignments=triples)


def mixture():
    # All extensions of three elements, the first must precede the third.
    states=[p for p in permutations(range(3)) if p.index(0)<p.index(2)]
    den=8
    cols={(p,q):0 for p,q in product(states,repeat=2)}
    for p in states:
        for i in (0,1):
            q=list(p)
            q[i],q[i+1]=q[i+1],q[i]
            q=tuple(q)
            cols[p,p]+=2
            cols[p,q if q in states else p]+=2
    steps=16*4*9
    eps=Q(1,2**36)
    for start in states:
        f={p:int(p==start) for p in states}
        for _ in range(steps):
            f={q:sum(f[p]*cols[p,q] for p in states) for q in states}
        q={p:Q(f[p],den**steps) for p in states}
        assert sum(q.values())==1
        residual={p:(Q(1,3)-(1-eps)*q[p])/eps for p in states}
        assert sum(residual.values())==1 and min(residual.values())>=0
        assert all((1-eps)*q[p]+eps*residual[p]==Q(1,3) for p in states)
    emit("exact residual mixture",starts=len(states),steps=steps,epsilon_bits=36)


if __name__=="__main__":
    for n,kmax in [(2,0),(3,4),(4,4),(5,3),(6,3),(7,2)]:
        for k in range(kmax+1):
            enumerate_words(n,k)
    patterns()
    mixture()
