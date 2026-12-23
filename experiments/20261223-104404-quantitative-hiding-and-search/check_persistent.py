"""Exact edge reconstruction and small finite probabilistic comparisons."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import exp, sqrt
from check_prefix import emit

G = [(0,1,2), (3,4,5), (2,5,6)]
SUP = list(map(set,G))


def eval_word(w):
    def act(a):
        for i in reversed(w):
            x,y,z = G[i]
            if ((a >> x) & (a >> y)) & 1:
                a ^= 1 << z
        return a
    return tuple(map(act,range(1 << 7)))


def rec(w):
    return tuple(tuple(i for i in w if x in SUP[i]) for x in range(7))


def collapse(outer,k,U,V):
    wires = set().union(*(SUP[i] for i in U+V))
    parts = rec(outer)
    cuts = rec(outer[:k])
    return tuple(p[:len(cuts[i])]+(-1,)+p[len(cuts[i]):]
                 if i in wires else p for i,p in enumerate(parts))


def edges():
    classes = defaultdict(list)
    for U in product(range(3),repeat=4):
        classes[eval_word(U)].append(U)
    total = desc = mult = changed = identity = 0
    for m in (4,5,6):
        w = m-3
        by_pair = defaultdict(Q)
        reconstructed = defaultdict(Q)
        starts = Counter()
        for X in product(range(3),repeat=m):
            by_pair[(X,X)] += Q(1,2)
            reconstructed[(X,X)] += Q(1,2)
        for group in classes.values():
            weight = Q(1,2*w*len(group))
            for U,V in product(group,repeat=2):
                fibers = defaultdict(list)
                for outer in product(range(3),repeat=m-4):
                    for j in range(w):
                        X = outer[:j]+U+outer[j:]
                        Y = outer[:j]+V+outer[j:]
                        by_pair[(X,Y)] += weight
                        starts[(X,Y)] += 1
                        if set().union(*(SUP[i] for i in U)) != set().union(
                                *(SUP[i] for i in V)):
                            changed += 1
                        if rec(X)==rec(Y):
                            identity += 1
                        total+=1
                        desc_key = rec(X),rec(Y),collapse(outer,j,U,V)
                        fibers[desc_key].append((X,Y,j))
                for (cx,cy,c),rows in fibers.items():
                    desc += 1
                    # Reconstruct independently from the collapsed lists.
                    letters = tuple(i for i,(a,b,g) in enumerate(G)
                                    for _ in range(c[g].count(i)))
                    assert len(letters)==m-4
                    found = []
                    for ext in set(permutations(letters+(-1,))):
                        j = ext.index(-1)
                        if collapse(ext[:j]+ext[j+1:],j,U,V) != c:
                            continue
                        X = ext[:j]+U+ext[j+1:]
                        Y = ext[:j]+V+ext[j+1:]
                        assert (rec(X),rec(Y))==(cx,cy)
                        reconstructed[(X,Y)] += weight
                        found.append((X,Y,j))
                    assert sorted(rows)==sorted(found)
        assert by_pair==reconstructed
        norm = defaultdict(Q)
        for (X,Y),p in by_pair.items():
            assert by_pair[(Y,X)]==p
            norm[X] += p
        assert set(norm.values())=={1}
        mult += sum(x>1 for x in starts.values())
    emit("collapsed orders on three Toffolis", lengths=[4,5,6],
         proposal_edges=total, components=desc, repeated_starts=mult,
         altered_support=changed, same_record=identity)


def powers(K,x,steps):
    d=len(K)
    law = [[Q(i==x) for i in range(d)]]
    for _ in range(steps):
        law.append([sum(law[-1][i]*K[i][j] for i in range(d))
                    for j in range(d)])
    return law


def reversal():
    rows=steps=traces=zeros=0
    for rates in product((0,1,2),repeat=3):
        K = [[Q(0) for i in range(4)] for j in range(4)]
        for i,a in enumerate(rates):
            K[i][i+1]=K[i+1][i]=Q(a,8)
        for i in range(4):
            K[i][i]=1-sum(K[i])
        for y in range(4):
            p = powers(K,y,5)
            M = [1.0]*4
            for s in range(1,6):
                N = []
                for i in range(4):
                    if not p[s][i]:
                        assert all(not K[i][j]*p[s-1][j] for j in range(4))
                        N.append(0)
                        zeros += 1
                        continue
                    q = [K[i][j]*p[s-1][j]/p[s][i] for j in range(4)]
                    assert sum(q)==1
                    d2 = sum((sqrt(a)-sqrt(b))**2 for a,b in zip(q,K[i]))
                    moment = exp(d2/2)*sum(sqrt(q[j]*K[i][j])*M[j]
                                               for j in range(4))
                    assert moment <= 1+1e-12
                    N.append(moment)
                    rows+=1
                M=N
                steps+=1
                h = [(-1)**i*(i+1)/4 for i in range(4)]
                F = [[h[i]*sqrt(p[t][i]) for i in range(4)] for t in (s-1,s)]
                cross = sum(K[i][j]*(F[1][i]-F[0][j])**2
                            for i,j in product(range(4),repeat=2))
                spatial = sum(K[i][j]*(F[1][i]-F[1][j])**2
                              for i,j in product(range(4),repeat=2))
                assert spatial<=6*cross+1e-12
                traces+=1
    emit("reverse path conditional exponential moment", states=4, steps=steps,
         rows=rows, zero_rows=zeros, gradient_checks=traces, tolerance=1e-12)


def estimates():
    checks = 0
    for m in range(1,10):
        for j in range(1,m+1):
            p = Q(j,m)
            for cap in (1,2,7,10):
                prob = [(1-p)**t*p for t in range(cap-1)] + [(1-p)**(cap-1)]
                assert sum(prob)==1
                mean = sum(t*a for t,a in enumerate(prob,1))
                assert mean==(1-(1-p)**cap)/p
                for R in (1,2,10,100):
                    sq = sum(t*t*a for t,a in enumerate(prob,1))
                    second = (sq+(R-1)*mean**2)/R
                    assert second <= (1+Q(cap**2,R))/p**2
                    checks+=1
    emit("capped waiting time mean and second moment", exact_cases=checks)


if __name__=="__main__":
    edges()
    reversal()
    estimates()
