"""Deterministic checks for (OM.5), (LR.15), (LW.6), (SC.2), (AL.1) and examples."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, prod

from check import cycles, report, swap


def triple(endpoint, rows, expected):
    """Build allowed outer pairs without using the separation into cases."""
    n = len(endpoint)
    gates = list(combinations(range(n), 2))
    identity = tuple(range(n))
    letters = {swap(identity, t) for t in gates}
    words = []
    for a, b in product(gates, repeat=2):
        left = swap(identity, a)
        middle = tuple(left[x] for x in swap(endpoint, b))
        if middle in letters:
            words.append((a, b))
    left = sorted({a for a, _ in words})
    right = sorted({b for _, b in words})
    assert left == right
    matrix = [[int((a, b) in words) for b in right] for a in left]
    assert ["".join(map(str, row)) for row in matrix] == rows
    r = list(map(sum, matrix))
    c = list(map(sum, zip(*matrix)))
    # Evaluate the quadratic form on the weighted-mean-zero subspace.

    def form(x):
        y = x + [-Q(sum(a*b for a, b in zip(x, r)), r[-1])]
        sums = [sum(a*b for a, b in zip(y, col)) for col in zip(*matrix)]
        return (Q(4, 9) * sum(a*a*b for a, b in zip(y, r))
                - sum(a*a/b for a, b in zip(sums, c)))

    k = len(r) - 1
    basis = [[int(i == j) for j in range(k)] for i in range(k)]
    block = [[(form([a+b for a, b in zip(x, y)]) - form(x) - form(y))/2
              for x in basis] for y in basis]
    pivots = []
    while block:
        p = block[0][0]
        assert p > 0
        pivots.append(str(p))
        block = [[v - a*row[0]/p for v, a in zip(row[1:], block[0][1:])]
                 for row in block[1:]]
    assert pivots == expected
    report(test="outer", endpoint=endpoint, rows=rows, pivots=pivots)


def determinant(a):
    """Use the Leibniz formula on the nonempty rows only."""
    total = Q(0)
    for p in permutations(range(len(a))):
        sign = (-1)**(len(a) - len(cycles(p)))
        total += sign * prod(a[i][j] for i, j in enumerate(p))
    return total


def partitions(n, cap):
    if not n:
        yield ()
    for i in range(1, min(n, cap) + 1):
        for rest in partitions(n-i, i):
            yield (i,) + rest


def term(part, values):
    return determinant([[values.get(size-i+j, 0) for j in range(len(part))]
                        for i, size in enumerate(part)])


def formula(n, types):
    """Extract monomials by differences on the integer grids of (LW.6)."""
    coeff = {t: [0]*9 for t in types}
    parts = list(partitions(n, n))
    reciprocal = {i: Q(1, factorial(i)) for i in range(2*n+1)}
    for part in parts:
        factor = factorial(n) * term(part, reciprocal)
        scale = sum(comb(a, 2)-i*a for i, a in enumerate(part))
        for t in types:
            nu = Counter(t)
            count = Q(0)
            for x in product(*(range(nu[i]+1) for i in range(1, n+1))):
                sign = (-1)**(len(t)-sum(x))
                mult = prod(comb(nu[i], a) for i, a in enumerate(x, start=1))
                h = {0: Q(1)}
                for j in range(1, 2*n+1):
                    h[j] = sum(a*h[j-i] for i, a in enumerate(x[:j], start=1))/j
                count += sign*mult*term(part, h)
            for b in range(9):
                coeff[t][b] += factor*scale**b*count*prod(t)/factorial(n)
    return coeff


def return_weights(n, counts):
    d = comb(n, 2)
    weights = []
    for i in range(d+1):
        coeff = [Q(1)]
        for k in range(d+1):
            if k != i:
                coeff = [(x-k*k*y)/(i*i-k*k)
                         for x, y in zip([Q(0)]+coeff, coeff+[Q(0)])]
        weights.append(sum(a*b for a, b in zip(coeff, counts)))
    assert min(weights) >= 0 and sum(weights) == 1
    assert weights[d] == Q(2, factorial(n))
    for j, value in enumerate(counts):
        assert sum(p*i**(2*j) for i, p in enumerate(weights)) == value
    report(test="moments", n=n, moments=len(counts), extra=len(counts)-d-1)


def direct(n):
    states = list(permutations(range(n)))
    index = {x: i for i, x in enumerate(states)}
    types = [tuple(sorted(cycles(x))) for x in states]
    table = formula(n, set(types))
    gates = list(combinations(range(n), 2))
    rows = [[index[swap(x, t)] for t in gates] for x in states]
    counts = [1] + [0]*(len(states)-1)
    even = []
    returns = []
    for b in range(61):
        returns.append(counts[0])
        if b <= 8:
            assert all(table[t][b] == c for t, c in zip(types, counts))
        if b % 2 == 0:
            even.append(counts[0])
        counts = [sum(counts[y] for y in row) for row in rows]
    if n >= 2:
        return_weights(n, even)
    report(test="cycle_polynomial", n=n, types=len(table), word_counts=9*len(states))
    return returns


def component_product(n, length, component, rest):
    """Distinguish the component of label 1, then choose its gate positions."""
    return sum(comb(n - 1, size - 1) * comb(length, j)
               * component[size, j] * rest[n - size, length - j]
               for size in range(1, n + 1) for j in range(length + 1))


def components(returns, limit=16):
    """Recover connected counts by subtraction, without using (SC.2) or (AL.1)."""
    z = {(0, t): int(t == 0) for t in range(limit + 1)}
    colored = dict(z)
    connected = {}
    decorated = {}
    for n, counts in returns.items():
        for t in range(limit + 1):
            z[n, t] = counts[t]
            connected[n, t] = 0
            c = counts[t] - component_product(n, t, connected, z)
            assert c >= 0
            connected[n, t] = c
            decorated[n, t] = 2 * sum(
                comb(t, h) * n**h * connected[n, t - h] for h in range(2, t + 1, 2)
            )
            colored[n, t] = component_product(n, t, decorated, colored)
            # Lower words on n-1 labels count both colors of every component.
            assert n * c == colored[n - 1, t]
            if n >= 2:
                rhs = sum(
                    comb(n, a) * a * (n - a)**2 * comb(t, h) * a**h
                    * comb(t - h, i) * connected[a, i] * connected[n - a, t - h - i]
                    for a in range(1, n) for h in range(2, t + 1, 2)
                    for i in range(t - h + 1)
                )
                assert n**2 * (n - 1) * c == 2 * rhs
        minimum = 2 * n - 2
        expected = 1 if n == 1 else factorial(minimum) * Q(n)**(n - 3)
        assert connected[n, minimum] == expected
        report(test="connected", n=n, through=limit, minimal=connected[n, minimum])


def evaluate(n, word):
    state = tuple(range(n))
    for edge in word:
        state = swap(state, edge)
    return state


def worked_examples():
    gates = list(combinations(range(3), 2))
    words = [w for w in product(gates, repeat=4) if evaluate(3, w) == (0, 1, 2)]
    constant = {w for w in words if len(set(w)) == 1}
    flow = Q(0)
    for w in constant:
        for i in range(3):
            block = [u for u in words if u[:i] == w[:i] and u[i + 2:] == w[i + 2:]]
            flow += Q(len(set(block) - constant), len(words) * 2 * 3 * len(block))
    mass = Q(len(constant), len(words))
    assert flow == Q(1, 27) and flow / (mass * (1 - mass)) == Q(3, 8)
    report(test="example_cut", mass=str(mass), flow=str(flow), ratio="3/8")
    examples = [
        "12 34 56 12 34 56",
        "12 23 24 12 34 14",
        "12 23 34 24 12 34",
    ]
    for example in examples:
        word = [(int(i) - 1, int(j) - 1) for i, j in example.split()]
        assert evaluate(6, word) == tuple(range(6))
    report(test="forest_examples", words=examples)


if __name__ == "__main__":
    triple((1, 2, 3, 0), ["000111", "100001", "110100", "011001", "001100", "101010"],
           ["4/3", "16/27", "31/48", "20/31", "16/45"])
    triple((1, 2, 0, 4, 3), ["0011", "1001", "0101", "1110"], ["35/54", "49/90", "1/2"])
    triple((1, 0, 3, 2, 5, 4), ["011", "101", "110"], ["7/9", "7/12"])
    components({n: direct(n) for n in range(1, 8)})
    worked_examples()
