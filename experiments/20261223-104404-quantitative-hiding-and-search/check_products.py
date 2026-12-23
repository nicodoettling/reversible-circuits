"""Exact tests of compression, not of asymptotic security."""
from fractions import Fraction as Q
from math import comb, factorial, isqrt
from collections import Counter, defaultdict
from itertools import product
from check_prefix import emit
from check_stationarity import S, I, A, cross, K, w, mul


def positive_product(word):
    # At width three each gate is the transposition of 111 with one neighbor.
    perm = list(range(8))
    for target in word:
        neighbor = 7 ^ (1 << target)
        perm[7], perm[neighbor] = perm[neighbor], perm[7]
    return tuple(perm)


def components(length):
    words = list(product(range(3), repeat=length))
    parent = {u: u for u in words}

    def find(u):
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    for j in range(length-3):
        lookup = {}
        for u in words:
            label = (u[:j], positive_product(u[j:j+4]), u[j+4:])
            first = lookup.setdefault(label, u)
            parent[find(u)] = find(first)
    distribution = defaultdict(Counter)
    comp = {}
    for u in words:
        record = positive_product(u[:4]), positive_product(u[4:])
        assert comp.setdefault(record, find(u)) == find(u)
        assert positive_product(find(u)) == positive_product(u)
        distribution[find(u)][record] += 1
    unequal = 0
    largest = 0
    for counts in distribution.values():
        probabilities = [Q(c, sum(counts.values())) for c in counts.values()]
        assert sum(probabilities) == 1
        unequal += len(set(probabilities)) > 1
        largest = max(largest, len(counts))
    assert unequal > 0
    emit("positive Toffolis on three wires", length=length, words=len(words),
         component_count=len(distribution), product_pairs=len(comp),
         unequal_weight_components=unequal, max_pairs=largest)


def difference(a, b):
    return [[x-y for x, y in zip(l, r)] for l, r in zip(a, b)]


def inverse(a):
    mat = [list(row)+list(rhs) for row, rhs in zip(a, I)]
    for j in S:
        i = next(i for i in range(j, len(S)) if mat[i][j])
        mat[j], mat[i] = mat[i], mat[j]
        mat[j] = [Q(v, mat[j][j]) for v in mat[j]]
        for k in S:
            if k != j:
                mat[k] = [v-mat[k][j]*x for v, x in zip(mat[k], mat[j])]
    return [row[len(S):] for row in mat]


def local():
    B = mul(A, mul(cross, A))
    assert all(v >= Q(1, len(S)**3) for row in B for v in row if v)
    H = [[Q(1, len(S)) for y in S] for x in S]
    J = difference(I, B)
    J_plus_H = [[x+y for x, y in zip(l, r)] for l, r in zip(J, H)]
    G = difference(inverse(J_plus_H), H)
    assert mul(G, J) == difference(I, H)
    assert mul(J, mul(G, difference(I, cross))) == difference(I, cross)
    assert mul(A, K) != mul(K, A)
    emit("finite inverse", states=len(S), entries=len(S)**2, noncommuting=True,
         max_abs=str(max(abs(v) for row in G for v in row)))


def two_sides():
    # The joint kernel on pairs acts by the average of left and right evolution.
    def step(v):
        a, b = mul(v, K), mul(K, v)
        return [[(x+y)/2 for x, y in zip(l, r)] for l, r in zip(a, b)]

    def square(v):
        return [[x*x for x in row] for row in v]

    def project(v):
        return mul(A, mul(v, A))

    def mean(q, v):
        return sum(q[x][y]*v[x][y] for x in S for y in S)

    law = [[Q(i, len(S)) for i in row] for row in I]
    ratios = inequalities = 0
    for t in range(6):
        assert step(law) == mul(law, K) == mul(K, law)
        ref = project(law)
        y_full = mul(A, law)
        for x, y in product(S, repeat=2):
            if law[x][y]:
                u, v = x & 2, y & 2
                denom = sum(law[i][y] for i in S if i & 2 == u)
                both = sum(law[i][j] for i in S for j in S
                           if i & 2 == u and j & 2 == v)
                left = 4*law[x][y]/denom
                right = 4*denom/both
                assert left*right == law[x][y]/ref[x][y]
                assert y_full[x][y] == ref[x][y]*right
                ratios += 1
        for offset in range(12):
            h = [[int((x*13 + y*17 + x*y*offset) % (offset+3) < 3)
                  for y in S] for x in S]
            loss = mean(ref, difference(step(square(h)), square(step(h))))
            assert 4*w*loss >= mean(ref, square(difference(h, project(h))))
            inequalities += 1
        law = step(law)
    emit("joint law", factorizations=ratios, variance_checks=inequalities, lags=6)


def extrapolation():
    size = polys = 0
    for r in range(1, 21):
        for a in range(1, 8):
            b = 7
            nodes = [a + 1024*b*r*i*i for i in range(r)]
            weights = []
            for x in nodes:
                q = Q(1)
                for y in nodes:
                    if y != x:
                        q *= Q(y, y-x)
                weights.append(q)
            assert sum(map(abs, weights)) <= 1 + Q(1, 64*r)
            assert sum(map(abs, weights[1:])) <= Q(1, 128*r)
            for i, q in enumerate(weights[1:], 1):
                k = r-1
                assert abs(q/weights[0]) == Q(2*a*factorial(k)**2,
                    nodes[i]*factorial(k-i)*factorial(k+i))
            for j in range(r):
                assert sum(q*x**j for q, x in zip(weights, nodes)) == (j == 0)
                polys += 1
            size += 1
    diffs = 0
    f = [((j**5 + 2*j + 19) % 23) - 16 for j in range(32)]
    levels = [f]
    for _ in range(1, 17):
        v = levels[-1]
        levels.append([y-x for x, y in zip(v, v[1:])])
    for r in range(1, 17):
        for j in range(len(f)):
            p = sum(comb(j, i)*levels[i][0] for i in range(r))
            remainder = sum(comb(j-v-1, r-1)*levels[r][v] for v in range(j-r+1))
            assert f[j]-p == remainder
            diffs += 1
    emit("squared nodes", layouts=size, moments=polys, remainders=diffs)


def clocks():
    ratios = tails = outside = 0
    for t in (64, 81, 128, 256, 361):
        for s in (1, 2, 4):
            for r in (1, 2, 3):
                cutoff = (t + isqrt(36*t*r))//2
                if cutoff >= t or (2*(cutoff+1) - t - s)**2 < 16*r*(t+s):
                    continue
                q = Q(1)
                for v in range(1, s+1):
                    q *= Q(t+v, 2*(t+v-cutoff))
                for j in range(cutoff+1):
                    actual = Q(comb(t+s, j), (2**s)*comb(t, j))
                    assert actual <= q
                    ratios += 1
                # (4/11) < 1/e. Check a slightly smaller upper bound in these cases.
                tail = Q(sum(comb(t+s, j) for j in range(cutoff+1, t+s+1)), 2**(t+s))
                assert tail < Q(4, 11)**(8*r)
                outside += s
                tails += 1
    assert ratios and tails
    emit("shifted binomial", ratios=ratios, tails=tails, unsupported_counts=outside)


if __name__ == "__main__":
    components(5)
    components(8)
    local()
    two_sides()
    extrapolation()
    clocks()
