"""Exact finite checks of capped switching, including the off-image points."""
from collections import Counter
from itertools import permutations, product, combinations
from fractions import Fraction
import json


def inv(p):
    q = [0]*len(p)
    for x, y in enumerate(p):
        q[y] = x
    return tuple(q)


def times(a, b):
    return tuple(a[x] for x in b)


def extension(l, r, C):
    a = list(range(len(l)))
    for x in C:
        a[l[x]] = r[x]
    left = {l[x] for x in C}
    right = {r[x] for x in C}
    for x, y in zip(sorted(right-left), sorted(left-right)):
        a[x] = y
    assert len(set(a)) == len(a)
    return tuple(a)


def comps(l, r, active):
    # Independent reference, via all pairs. Count undirected components.
    comp = {v: {v} for v in active}
    for x, y in product(active, repeat=2):
        if l[x] == r[y]:
            c = comp[x] | comp[y]
            for z in c:
                comp[z] = c
    return {tuple(sorted(c)) for c in comp.values()}


def limited(l, r, S, x, cap):
    f = times(inv(r), l)
    b = inv(f)
    seen, todo = {x}, [x]
    while todo:
        v = todo.pop()
        for w in (f[v], b[v]):
            if w in S and w not in seen:
                seen.add(w)
                if len(seen) > cap:
                    return None
                todo.append(w)
    return tuple(sorted(seen))


def program(l, r, parts, cap, t):
    out = {}
    for c in parts:
        for x in c:
            out[x] = (r if len(c) <= cap and min(c) <= t else l)[x]
    assert len(set(out.values())) == len(out)
    return tuple(out[x] for x in sorted(out))


def check(n, size, cap):
    domain = range(n)
    tables = list(permutations(domain))
    counts = Counter()
    # Enumerate assignments l,r. Each choice of the outside order covers the
    # same full product space. Rotate that order deterministically as well.
    for S in combinations(domain, size):
        large = 0
        for seq, (l, r) in enumerate(product(tables, repeat=2)):
            order = tables[(seq+sum(S)) % len(tables)]
            P = times(inv(order), l)
            parts = comps(l, r, S)
            large += any(len(c)>cap for c in parts)
            for c in parts:
                for v in c:
                    assert limited(l,r,S,v,cap) == (c if len(c)<=cap else None)
                if len(c)>cap:
                    counts['capped']+=1
                    continue
                a = extension(l,r,c)
                assert inv(a) == extension(r,l,c)
                P1 = times(times(inv(order), times(a,order)), P)
                l1,r1 = times(order,P1), times(inv(a),r)
                assert comps(l1,r1,S) == parts
                for x in S:
                    assert (l1[x],r1[x]) == ((r[x],l[x]) if x in c else (l[x],r[x]))
                assert (times(extension(l1,r1,c),l1),times(inv(extension(l1,r1,c)),r1)) == (l,r)
                t = min(c)
                before=program(l,r,parts,cap,t-1)
                after=program(l1,r1,parts,cap,t)
                assert before==after
                # One circuit for all fibers, possibly repeated or absent.
                if S:
                    A = [S[j%len(S)] for j in domain]
                    J = tables[seq%len(tables)]
                    assert [before[S.index(A[v])] for v in J]==[after[S.index(A[v])] for v in J]
                if len(c)==1:
                    kind='loop' if l[t]==r[t] else 'isolated'
                else:
                    kind='cycle' if {l[x] for x in c}=={r[x] for x in c} else 'path'
                counts[kind]+=1
            counts['pairs']+=1
        # Exact expected number of ordered distinct paths in a random table.
        factor = Fraction(1)
        for k in range(cap):
            factor *= Fraction(max(0,size-k-1), n-k)
        assert Fraction(large,len(tables)**2) <= size*factor
    print(json.dumps(dict(n=n,size=size,cap=cap,**counts),sort_keys=True))


for n in (2,3,4):
    for size in range(1,n+1):
        for cap in range(1,size+1):
            check(n,size,cap)

