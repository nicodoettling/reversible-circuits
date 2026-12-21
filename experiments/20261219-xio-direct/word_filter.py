"""Q187: a bounded table-only weak-word search. Rational reference code.

Symbols are (target, control mask); bit n-1 is the designated output.
None is a no-op. Internally words are in time order; answer words are
returned in rightmost-first notation. Sizes, ranks, and precision are
explicit to permit very small unit checks separate from the theorem.
"""

from fractions import Fraction as Q
from itertools import combinations
from secrets import randbits


def alphabet(n):
    return [None] + [(j, sum(1 << t for t in s))
                     for j in range(n) for degree in range(3)
                     for s in combinations([i for i in range(n) if i != j], degree)]


def act(x, letter):
    if letter is None:
        return x
    j, mask = letter
    return x ^ (1 << j) if x & mask == mask else x


def apply(row, mat):
    out = [0]*len(mat[0])
    for a, vector in zip(row, mat):
        if a:
            for j, b in enumerate(vector):
                if b:
                    out[j] += a*b
    return out


def dot(a, b):
    return sum(x*y for x, y in zip(a, b) if x and y)


def tensor(a, b):
    return [x*y for x in a for y in b]


class Chain:
    def __init__(self, start, layers, end):
        self.start, self.layers, self.end = start, layers, end

    def scaled(self, c):
        return Chain([c*v for v in self.start], self.layers, self.end)

    def product(self, other):
        layers = [[ [tensor(ra, rb) for ra in a for rb in b]
                    for a, b in zip(left, right)]
                  for left, right in zip(self.layers, other.layers)]
        return Chain(tensor(self.start, other.start), layers,
                     tensor(self.end, other.end))

    def plus(self, other):
        def joint(a, b):
            return ([r+[0]*len(b[0]) for r in a]
                    + [[0]*len(a[0])+r for r in b])
        return Chain(self.start+other.start,
                     [[joint(a, b) for a, b in zip(left, right)]
                      for left, right in zip(self.layers, other.layers)],
                     self.end+other.end)

    def value(self, path):
        row = self.start
        for g, layer in zip(path, self.layers):
            row = apply(row, layer[g])
        return dot(row, self.end)

    def grams(self):
        # One Gram of all suffix functions at every time boundary.
        acc = [[a*b for b in self.end] for a in self.end]
        out = [acc]
        for layer in reversed(self.layers):
            dim = len(layer[0])
            nxt = [[0]*dim for _ in range(dim)]
            for mat in layer:
                for i, v in enumerate(mat):
                    left = apply(v, acc)
                    for j in range(i+1):
                        nxt[i][j] += dot(left, mat[j])
                        nxt[j][i] = nxt[i][j]
            out.append(nxt)
            acc = nxt
        return out[::-1]

    def norm2(self):
        return quad(self.start, self.grams()[0])


def quad(row, gram):
    return dot(apply(row, gram), row)


def constant(h, degree):
    return Chain([1], [[[[1]]]*degree]*h, [1])


def score(n, truth, h, gates):
    size = 1 << n
    assert len(truth) == size and all(v in (-1, 1) for v in truth)
    mat = [[[int(y == act(x, g)) for y in range(size)]
            for x in range(size)] for g in gates]
    return Chain([Q(v, size) for v in truth], [mat]*h,
                 [1-2*(x >> (n-1)) for x in range(size)])


def extract(a, c, threshold):
    """C = S A. Maximize the conditional ratio, returning a chronological path."""
    ga, gc = a.grams(), c.grams()
    va, vc = a.start, c.start
    base = quad(va, ga[0])
    if not base or quad(vc, gc[0]) < threshold**2 * base:
        return None
    path = []
    for t, (aa, cc) in enumerate(zip(a.layers, c.layers), 1):
        best = -1
        for i, (ma, mc) in enumerate(zip(aa, cc)):
            u = apply(va, ma)
            weight = quad(u, ga[t])
            if not weight:
                continue
            v = apply(vc, mc)
            ratio = Q(quad(v, gc[t]), weight)
            if ratio > best:
                best = ratio
                winner = i, u, v
        assert best >= threshold**2
        i, va, vc = winner
        path.append(i)
    return path


def project(gram, rows):
    """All row projections onto the independent rows, by elimination."""
    k = len(rows)
    matrix = [[gram[i][j] for j in rows] + gram[i][:] for i in rows]
    for j in range(k):
        assert matrix[j][j] > 0
        matrix[j] = [Q(t, matrix[j][j]) for t in matrix[j]]
        for i in range(k):
            if i != j and matrix[i][j]:
                matrix[i] = [x-matrix[i][j]*y for x, y in zip(matrix[i], matrix[j])]
    return [[row[k+i] for row in matrix] for i in range(len(gram))]


def select(gram, cap):
    chosen = []
    for i, row in enumerate(gram):
        coeff = project(gram, chosen)[i]
        if row[i] > dot(coeff, [row[j] for j in chosen]):
            chosen.append(i)
            if len(chosen) == cap:
                break
    while True:
        coeff = project(gram, chosen)
        pivot = next(((i, j) for i, row in enumerate(coeff)
                      for j, value in enumerate(row) if abs(value) > 2), None)
        if pivot is None:
            break
        i, j = pivot
        chosen[j] = i
    exact = all(gram[i][i] == dot(row, [gram[i][j] for j in chosen])
                for i, row in enumerate(coeff))
    return chosen, coeff, exact


def compress(c, cap, precision=None, norm_limit2=None):
    """Nested suffix projection, returning a chain and a no-rank-loss flag."""
    def rounded(x):
        if precision is None:
            return x
        unit = 1 << precision
        return Q(-((-x*unit+Q(1, 2))//1), unit)

    h, degree = len(c.layers), len(c.layers[0])
    grams = c.grams()
    kept = [c.start]
    layers = []
    full = True
    for t, layer in enumerate(c.layers[:-1], 1):
        rows = [apply(v, mat) for v in kept for mat in layer]
        gram = [[dot(u, r) for r in rows] for u in
                (apply(v, grams[t]) for v in rows)]
        chosen, coeff, exact = select(gram, cap)
        full = full and exact
        if not chosen:
            return constant(h, degree).scaled(0), full
        coeff = [[rounded(x) for x in row] for row in coeff]
        layers.append([coeff[i::degree] for i in range(degree)])
        kept = [rows[j] for j in chosen]
    layers.append([[[rounded(dot(apply(v, mat), c.end))] for v in kept]
                   for mat in c.layers[-1]])
    result = Chain([1], layers, [1])
    if norm_limit2 is not None:
        energy = result.norm2()
        factor = 1
        while energy > factor**2 * norm_limit2:
            factor *= 2
        result = result.scaled(Q(1, factor))
    return result, full


def search(n, truth, h, cap, p, *, gates=None, rounds=None, precision=None,
           exact=False, draw=randbits):
    """Return a literal answer or None. Parameters in Q187; exact mode stops on rank loss."""
    assert h >= 1 and cap >= 1 and 0 < p < Q(1, 4)
    if gates is None:
        gates = alphabet(n)
    degree = len(gates)
    budget = h*(degree-1).bit_length()+n*n
    if rounds is None:
        rounds = budget
    if precision is None:
        precision = 32*(budget+1)**2*(cap.bit_length()+1)
    target = score(n, truth, h, gates)
    a = constant(h, degree)
    for _ in range(rounds):
        c = target.product(a)
        path = extract(a, c, 4*p)
        if path is not None:
            assert abs(target.value(path)) >= 4*p
            return [gates[i] for i in reversed(path) if gates[i] is not None]
        if exact:
            a, full = compress(c, cap)
            if not full:
                return None
        else:
            b, _ = compress(c, cap, precision, (4*p)**2 * degree**h)
            lam = 1 + Q(draw(8*budget), 1 << (8*budget))
            a = b.scaled(1/(6*p)).plus(a.scaled(lam/6))
    return None
