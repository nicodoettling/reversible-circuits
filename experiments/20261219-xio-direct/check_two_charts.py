"""Directional witnesses and root counts on four-bit split permutations."""

import json
from collections import Counter
from itertools import combinations, permutations, product


def image(A, x):
    result = 0
    for bit, v in enumerate(A):
        if x >> bit & 1:
            result ^= v
    return result


def inv(P):
    return [P.index(x) for x in range(len(P))]


def letter(gate, x):
    if gate is None:
        return x
    a, b, t = gate
    return x ^ (1 << t if x >> a & 1 and x >> b & 1 else 0)


def good(gate):
    return [1 << i for i in range(4) if not gate or i not in gate[:2]]


def signature(colors, start):
    order = [start]
    index = {start: 0}
    out = []
    for x in order:
        for p in colors:
            y = p[x]
            if y not in index:
                index[y] = len(order)
                order.append(y)
            out.append(index[y])
    return tuple(out)


def tables():
    points = range(16)
    letters = [None] + [(a, b, t) for t in range(4)
                        for a, b in combinations([i for i in range(4) if i != t], 2)]
    changes = [[image(rows, x) ^ c for x in points] for rows, c in (
        ((3, 6, 12, 8), 3), ((1, 3, 6, 12), 10),
        ((9, 2, 6, 8), 4), ((8, 3, 2, 12), 5))]
    L, M, U, V = changes
    IL = inv(L)
    counts = Counter()
    checks = witnesses = 0
    for left, middle, right in product(letters, repeat=3):
        F1 = [M[letter(left, L[x])] for x in points]
        F2 = [letter(middle, x) for x in points]
        F3 = [V[letter(right, U[x])] for x in points]
        P = [F3[F2[F1[x]]] for x in points]
        I, undo = inv(P), inv(F1)
        A = [IL[t] ^ IL[0] for t in good(left)]
        B = [V[t] ^ V[0] for t in good(right)]
        K = good(middle)
        colors = [[x ^ a for x in points] for a in A]
        colors += [[I[P[x] ^ b] for x in points] for b in B]
        roots = [signature(colors, x) for x in points]
        T = len(set(roots))
        assert T <= 16 >> len(K)
        counts[T] += 1
        for t in range(1 << len(K)):
            u = image(K, t)
            sym = [undo[F1[x] ^ u] for x in points]
            for x in points:
                assert roots[x] == roots[sym[x]]
                witnesses += 1
                for c in colors:
                    assert sym[c[x]] == c[sym[x]]
                    checks += 1
        # Independently root the two-sided graph, with translations
        # extended by the identity on the other side.
        bip = [[x ^ a for x in points]+list(range(16, 32)) for a in A]
        bip += [list(points)+[16+(x ^ b) for x in points] for b in B]
        bip += [[16+y for y in P]+I]
        split = [signature(bip, x) for x in points]
        assert all((roots[x] == roots[y]) == (split[x] == split[y])
                   for x in points for y in points)
    return dict(counts), witnesses, checks


def double_cosets():
    # One side may have rows with smaller or unrelated stabilizers.
    group = list(permutations(range(4)))
    e = group[0]

    def mul(x, y):
        return tuple(x[i] for i in y)

    def reverse(x):
        return tuple(x.index(i) for i in e)

    def product_of(A, B):
        return {mul(a, b) for a in A for b in B}

    def complement(B, D):
        F = {e}
        for b in sorted(B):
            if b not in product_of(F, D):
                F |= {mul(b, x) for x in F}
        assert product_of(F, D) == B and F & D == {e}
        return F

    def cosets(H0, H):
        reps = []
        codes = {}
        for r in group:
            if r not in codes:
                codes.update({mul(z, r): (len(reps), z) for z in H0})
                reps.append(r)
        seen = set()
        rows = set()
        output = set()
        count = 0
        for g in group:
            if g in seen:
                continue
            def conj(x):
                return mul(g, mul(x, reverse(g)))
            D = {x for x in H if conj(x) in H0}
            E = complement(H0, {conj(d) for d in D})
            F = complement(H, D)
            for x in E:
                rows.add(frozenset(product_of({mul(x, g)}, H)))
            for f in F:
                i, offset = codes[mul(g, f)]
                assert i not in output
                output.add(i)
                for x, d in product(E, D):
                    element = mul(mul(x, g), mul(d, f))
                    assert element not in seen
                    seen.add(element)
                    name = mul(mul(x, conj(d)), offset)
                    assert codes[element] == (i, name)
                    count += 1
        assert set(group) == seen
        assert len(rows)*len(H) == len(group)
        assert len(output) == len(reps) <= len(rows)
        shifts = 0
        for x, h in product(group, repeat=2):
            i, z = codes[x]
            j, c = codes[mul(reps[i], h)]
            assert codes[mul(x, h)] == (j, mul(z, c))
            shifts += 1
        return count, shifts

    # All elementary abelian subgroups in S4 have rank at most two.
    invol = [x for x in group if mul(x, x) == e]
    spaces = {frozenset({e, a, b, mul(a, b)}) for a, b in product(invol, repeat=2)
              if mul(a, b) == mul(b, a)}
    records = [cosets(H0, H) for H0, H in product(spaces, repeat=2)
               if len(H0) >= len(H)]
    S = {e: ()}
    schedule = []
    while 2*len(S) <= len(group):
        g = max(group, key=lambda a: len(set(S) | product_of(S, [a])))
        S.update({mul(s, g): S[s]+(len(schedule),) for s in list(S)})
        schedule.append(g)
    for h in group:
        x = next(s for s in S if mul(s, h) in S)
        path = [reverse(schedule[i]) for i in reversed(S[x])]
        path += [schedule[i] for i in S[mul(x, h)]]
        for u in group:
            y = u
            for g in path:
                y = mul(y, g)
            assert y == mul(u, h)
    return len(spaces), len(records), sum(r[0] for r in records), sum(r[1] for r in records), len(schedule)


def budgets():
    # Zero-cost NOTs do not change capacities. Include both boundary
    # layouts that can lose one control slot at an outer cut.
    count = tight = rounded = 0
    for m in range(1, 8):
        stack = [((), 0)]
        while stack:
            w, cost = stack.pop()
            middle = list(w)
            left = right = 0
            while middle and left+middle[0] <= m:
                left += middle.pop(0)
            while middle and right+middle[-1] <= m:
                right += middle.pop()
            assert max(left, right, sum(middle)) <= m
            assert middle.count(2) <= m//2
            count += 1
            tight += cost == 3*m-2
            rounded += bool(middle and left == right == m-1 and sum(middle) == m)
            for x in (1, 2):
                if cost+x <= 3*m-2:
                    stack.append((w+(x,), cost+x))
    return count, tight, rounded


if __name__ == "__main__":
    print(json.dumps({"splits": tables(), "alignment": double_cosets(),
                      "weights": budgets()}, sort_keys=True))
