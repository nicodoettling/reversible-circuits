"""Finite controls for consequences.tex, decisions.tex. All laws are exact."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from math import lcm
from check import gate, emit, apply, comm


def cancel():
    # A small ordinary length-5 example. All matching quadruples, both parity
    # options for the suffix length, and arbitrary letters at the join.
    sigma = [gate(a, b, j) for j in range(3)
             for a, b in [tuple(k for k in range(3) if k != j)]]
    for l in (2, 4):
        for m in (4, 5, 6):
            cases = 0
            U = (sigma[0],)*l
            for V in product(sigma, repeat=l):
                if any(apply(V, z) != z for z in range(8)):
                    continue
                for tail in product(sigma, repeat=m-l):
                    a = V
                    for i, g in enumerate(tail):
                        pos = l+i
                        a = a[:pos]+(g, g)+a[pos:]
                        assert len(a) <= 2*m
                    assert a == V+tail+tail[::-1]
                    # Replace the length-l prefix by a single legal padded edit.
                    assert l <= 4 and m >= 4
                    assert all(apply((U+tail)[:4], x) ==
                               apply((V+tail)[:4], x) for x in range(8))
                    a = U+a[l:]
                    for i in reversed(range(m-l)):
                        pos = l+i
                        assert a[pos] == a[pos+1]
                        a = a[:pos]+a[pos+2:]
                    assert a == U
                    assert 2*(m-l)+l//2 <= 2*m
                    cases += 1
            emit("temporary cancellation", prefix=l, length=m, cases=cases)


def isolate():
    for k in (1, 2, 3):
        count = 0
        # The ith one-letter controlled toggle is isolated by its selector.
        A = [gate(3*i, 3*i+1, 3*i+2) for i in range(k)]
        for order in permutations(A):
            for i in range(k):
                B = [gate(3*i, 3*i+2, 3*k)]
                W = comm(list(order), B)
                out = [gate(3*i, 3*i+1, 3*k)]
                for x in range(1 << (3*k+1)):
                    assert apply(W, x) == apply(out, x)
                    count += 1
        emit("isolation bracket", blocks=k, all_assignments=count)


def masks():
    # Enumerate arbitrary maps including constant and many-to-one maps.
    for seed, m in ((1, 3), (1, 4), (2, 5)):
        universe = range(2**m)
        if seed == 2:
            samples = ((0, i, j, k) for i,j,k in product(universe, repeat=3))
        else:
            samples = product(universe, repeat=2**seed)
        total = 0
        counts = Counter()
        for G in samples:
            diff = {a ^ b for a,b in product(G, repeat=2)}
            assert len(diff) <= 2**(2*seed)
            assert all((a in diff)==any((a ^ b) in G for b in G)
                       for a in universe)
            for a in universe:
                if a not in diff:
                    assert all(a ^ b != c for b,c in product(G, repeat=2))
            counts[len(diff)] += 1
            total += 1
        emit("mask relation", bits=m, seed=seed, maps=total,
             first_output_zero=(seed==2), difference_histogram=dict(counts))
    for k in range(1,8):
        for i in range(17):
            p = Q(i,16)
            assert (p**k if p < Q(1,2) else (1-p)**k) <= Q(1,2**k)
        emit("two alternatives", k=k, probabilities=17)


def rank_maps():
    gates = [gate(a, b, j) for j in range(3)
             for a, b in [tuple(k for k in range(3) if k != j)]]
    classes = defaultdict(list)
    for u in product(gates, repeat=4):
        classes[tuple(apply(u,z) for z in range(8))].append(u)
    hist = Counter(map(len,classes.values()))
    period = lcm(*hist)
    for k in hist:
        for i in range(k):
            hits = Counter()
            for a in range(period):
                j=(a-i)%k
                assert (a-j)%k == i
                hits[j] += 1
            assert len(hits)==k and set(hits.values())=={period//k}
    emit("rank involutions", words=81, histogram=dict(hist), period=period)


def scores():
    # Synthetic law with two truth classes. Enumerate every ternary rule and
    # every Boolean test. Include fixed points and both types of false class.
    for fibre in ((1,1), (2,2), (3,2), (4,1), (3,3)):
        u,v = fibre
        m = u+v
        for weights in product((0,1,2), repeat=u):
            den = sum(weights)
            if not den:
                continue
            p = [Q(w,den) for w in weights]+[Q(0)]*v
            q = [Q(1,u)]*u+[Q(0)]*v
            beta = sum(max(x-y,0) for x,y in zip(p,q))
            odd_best = Q(0)
            for a in range(lcm(u,v)):
                tau = [(a-i)%u for i in range(u)]+[u+(a-i)%v for i in range(v)]
                assert all(tau[tau[i]] == i for i in range(m))
                opt = sum(max(p[i]-p[tau[i]], 0) for i in range(u))
                assert opt <= 2*beta
                odd_best = max(odd_best, opt)
            assert beta <= odd_best
        count=0
        for a in range(lcm(u,v)):
            tau = [(a-i)%u for i in range(u)]+[u+(a-i)%v for i in range(v)]
            for score in product((-1,0,1), repeat=m):
                if any(score[i]+score[tau[i]]>0 for i in range(u,m)):
                    continue
                c = [int(score[i]+score[tau[i]]>0) for i in range(m)]
                assert not any(c[u:])
                for i in range(m):
                    assert 2*score[i]<=2*c[i]+score[i]-score[tau[i]]
                assert sum(score[i]-score[tau[i]] for i in range(u)) == 0
                count+=1
        emit("paired scores", positive_fiber=u, negative_fiber=v,
             nonempty_laws=3**u-1, admissible_ternary_scores=count)


if __name__ == "__main__":
    cancel()
    isolate()
    masks()
    rank_maps()
    scores()
