"""Anonymous current game and word map. No full Cayley representation is needed."""

from collections import Counter, defaultdict, deque
from itertools import permutations, product
from math import factorial, prod
from secrets import randbits

SYMBOLS = tuple(
    (h, i, j, c) for h, i, j, c in product(range(6), range(3), range(3), "IABG")
    if i != j
)
ID = {symbol: index for index, symbol in enumerate(SYMBOLS)}
AXIS_TRIPLES = tuple(permutations(range(6), 3))
ROOTS = tuple(permutations(range(3), 2))


def comm(x, y):
    return x + y + x[::-1] + y[::-1]


def shear(h, i, j, expression):
    if isinstance(expression, str):
        return (ID[h, i, j, expression],)
    k = 3 - i - j
    left, right = expression
    return comm(shear(h, i, k, left), shear(h, k, j, right))


def header(h, i, j):
    p = ("B", "A")
    return shear(h, i, j, ((p, "G"), p))


def batched(h, i, j):
    t = tuple(ID[a, 0, 1, "I"] for a in range(6) if a != h)
    v = tuple(ID[a, 1, 0, "I"] for a in range(6) if a != h)
    g = header(h, i, j)
    return g + shear(h, i, j, ("B", "A")) + comm(comm(g, t), v)


def controlled(h, i, j, a, r):
    return comm(header(h, i, j), (ID[a, 0, r, "I"],))


def triangle(h, k, t):
    a = controlled(h, 0, 1, k, 1)
    b = controlled(k, 1, 2, t, 1)
    c = controlled(h, 0, 1, t, 2)
    f = controlled(t, 2, 1, k, 2)
    return comm(a, b) + comm(c, f)


def choice(count, safety, bits):
    if count <= 0:
        raise ValueError("empty rank interval")
    if count == 1:
        return 0
    return bits((count-1).bit_length() + safety) % count


def undirected_transitions(edges):
    steps = defaultdict(dict)
    for u, a, v in edges:
        for src, dst in ((u, v), (v, u)):
            if a in steps[src] and steps[src][a] != dst:
                raise ValueError("symbol is not a partial involution")
            steps[src][a] = dst
    return steps


def canonical(root, edges):
    steps = undirected_transitions(edges)
    renamed = {root: 0}
    todo = deque([root])
    while todo:
        v = todo.popleft()
        for a in sorted(steps[v]):
            w = steps[v][a]
            if w not in renamed:
                renamed[w] = len(renamed)
                todo.append(w)
    if len(renamed) != len(steps):
        raise ValueError("disconnected current")
    return Counter({(renamed[u], a, renamed[v]): n for (u, a, v), n in edges.items()})


def fold(root, edges):
    """Least equivalence forced by deterministic inverse-labeled arcs."""
    vertices = {v for u, a, w in edges for v in (u, w)}
    parent = {v: v for v in vertices}

    def rep(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    while True:
        merged = False
        dest = {}
        for u, a, v in edges:
            for src, dst in ((u, v), (v, u)):
                key = (rep(src), a)
                target = rep(dst)
                if key in dest and rep(dest[key]) != target:
                    parent[target] = rep(dest[key])
                    merged = True
                else:
                    dest[key] = target
        if not merged:
            break
    result = Counter()
    for (u, a, v), n in edges.items():
        result[rep(u), a, rep(v)] += n
    return canonical(rep(root), result)


def polygon(word):
    n = len(word)
    edges = Counter((i, a, (i + 1) % n) for i, a in enumerate(word))
    return fold(0, edges)


def real_current(s, bits=randbits):
    if type(s) is not int or s < 15:
        raise ValueError("s must be an integer at least 15")
    m = 36*s
    safety = 18*s + (m+1).bit_length() + 8
    draw = lambda n: choice(n, safety, bits)
    if draw(2) == 0:
        word = batched(draw(6), *ROOTS[draw(6)])
    else:
        word = triangle(*AXIS_TRIPLES[draw(len(AXIS_TRIPLES))])
    edges = polygon(word)
    for _ in range((m-len(word))//2):
        steps = undirected_transitions(edges)
        u, a = draw(len(steps)), draw(144)
        v = steps[u].get(a, len(steps))
        edges[u, a, v] += 1
        edges[v, a, u] += 1
        edges = canonical(0, edges)
    return edges


def determinant(matrix):
    """Bareiss elimination of an integer matrix, including singular cofactors."""
    n = len(matrix)
    if not n:
        return 1
    mat = [row.copy() for row in matrix]
    sign, previous = 1, 1
    for k in range(n-1):
        if not mat[k][k]:
            pivot = next((i for i in range(k+1, n) if mat[i][k]), None)
            if pivot is None:
                return 0
            mat[k], mat[pivot] = mat[pivot], mat[k]
            sign = -sign
        value = mat[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                mat[i][j] = (mat[i][j] * value - mat[i][k] * mat[k][j]) // previous
            mat[i][k] = 0
        previous = value
    return sign * mat[-1][-1]


def arborescences(root, rows):
    """Directed, toward root, parallel arcs distinguished. Contract forced exits."""
    outgoing = {u: Counter() for u in rows}
    for u, arcs in rows.items():
        if u != root:
            for a, v, n in arcs:
                if u != v:
                    outgoing[u][v] += n
    factor = 1
    while True:
        vertex = next((u for u, row in outgoing.items() if u != root and len(row) <= 1), None)
        if vertex is None:
            break
        row = outgoing.pop(vertex)
        if not row:
            return 0
        target, weight = next(iter(row.items()))
        factor *= weight
        for u, other in outgoing.items():
            count = other.pop(vertex, 0)
            if count and u != target:
                other[target] += count
    vertices = [u for u in outgoing if u != root]
    matrix = []
    for u in vertices:
        matrix.append([sum(outgoing[u].values()) if v == u else -outgoing[u][v] for v in vertices])
    return factor * determinant(matrix)


def current_rows(edges, length):
    if sum(edges.values()) != length or not edges:
        raise ValueError("invalid current mass")
    if any(n < 1 or a < 0 or a >= 144 for (u, a, v), n in edges.items()):
        raise ValueError("invalid arc")
    steps = undirected_transitions(edges)
    rows = {u: [] for u in sorted(steps)}
    balance = Counter()
    for (u, a, v), n in sorted(edges.items()):
        rows[u].append((a, v, n))
        balance[u] += n
        balance[v] -= n
    if any(balance.values()) or 0 not in rows:
        raise ValueError("unbalanced or rootless current")
    # BFS also checks connectedness and that the names have the required format.
    if canonical(0, edges) != edges:
        raise ValueError("noncanonical vertices")
    return rows


def euler_count(edges):
    rows = current_rows(edges, sum(edges.values()))
    exits = [factorial(sum(n for a,v,n in row) - (u != 0)) for u, row in rows.items()]
    numerator = arborescences(0, rows) * prod(exits)
    denominator = prod(factorial(n) for n in edges.values())
    total, rem = divmod(numerator, denominator)
    if rem:
        raise ArithmeticError("Euler count is not integral")
    return total


def last_exit_types(rows, draw):
    """Select the types of a uniform occurrence-labeled directed in-tree."""
    restricted = rows.copy()
    remaining = draw(arborescences(0, restricted))
    selected = {}
    for u, row in rows.items():
        if u == 0:
            continue
        allowed = [arc for arc in row if arc[1] != u]
        if len(allowed) == 1:
            restricted[u] = allowed
            selected[u] = allowed[0][:2]
            continue
        for arc in allowed:
            restricted[u] = [arc]
            count = arborescences(0, restricted)
            if remaining < count:
                selected[u] = arc[:2]
                break
            remaining -= count
        else:
            raise ArithmeticError("no last exit")
    return selected


def euler_word(edges, s, bits=randbits, *, test_length=None):
    """The keyword test_length exercises short references only."""
    m = 36*s if test_length is None else test_length
    rows = current_rows(edges, m)
    safety = 18*s + (m+1).bit_length() + 8
    draw = lambda n: choice(n, safety, bits)
    last = last_exit_types(rows, draw)
    stacks = {}
    for u, row in rows.items():
        entries = [(a,v) for a,v,n in row for _ in range(n)]
        if u != 0:
            entries.remove(last[u])
        for i in range(len(entries)-1, 0, -1):
            j = draw(i+1)
            entries[i], entries[j] = entries[j], entries[i]
        # pop() chooses the next exit, so the last exit is first in this stack.
        stacks[u] = ([last[u]] if u != 0 else []) + entries
    pos, word = 0, []
    for _ in range(m):
        a, pos = stacks[pos].pop()
        word.append(a)
    if pos != 0:
        raise ArithmeticError("open tour")
    return tuple(word)


def sample(s, bits=randbits):
    return euler_word(real_current(s, bits), s, bits)
