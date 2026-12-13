"""C1P v2. The public header contains only tags and literal matrix entries.

Call sample(k, first_bits, second_bits). Each callable takes a width and
returns that many independent fair bits as an unsigned integer. The read
callback models a private q-cell interface, with no table introspection.
Slot assembly does not inspect any coefficient to decide where to write.
"""
from dataclasses import dataclass
from itertools import product, accumulate
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "w1"))
from c1_law_v1 import Model, tag, clock_ok, complete


@dataclass(frozen=True)
class Layout:
    A: tuple
    Y: tuple
    runs: tuple
    free: tuple
    rho: int


def layout(m, indices):
    """Return a layout only for good schedules. Caller uses legal indices."""
    r, rem = divmod(len(indices), m.p)
    if rem or r < 2 or not clock_ok(m, indices):
        return None
    if all(i == t % m.p for t, i in enumerate(indices)):
        return None
    A = [[] for _ in range(m.a*m.k)]
    Y = []
    tracks = [[] for _ in range(m.a)]
    for t, i in enumerate(indices):
        kind, j, sign = tag(m, i)
        if kind == "A":
            A[j].append((t, sign))
        elif kind == "Y":
            Y.append(t)
        else:
            tracks[j].append((kind, t, sign))
    if not Y or not all(A):
        return None
    free = sorted(t for group in A for t, _ in group[:-1])
    if len(free) < m.a*m.k:
        return None
    runs = []
    rho = 0
    for track in tracks:
        start = next((h for h, (kind, _, _) in enumerate(track)
                      if kind == "B" and track[h-1][0] == "X"), None)
        if start is None:
            return None
        cyclic = track[start:] + track[:start]
        row = []
        last = None
        for kind, t, sign in cyclic:
            if kind != last:
                row.append([])
                last = kind
            row[-1].append((t, sign))
        assert last == "X" and len(row) % 2 == 0
        runs.append((row[::2], row[1::2]))
        rho += len(row)//2 - 1
    lower = m.a * max(1, ((r-1)//4)//4)
    if not lower <= rho <= 8*m.a*r:
        return None
    return Layout(tuple(A), tuple(Y), tuple(runs), tuple(free), rho)


def noise_parameters(m):
    f = m.k.bit_length()
    h = f*f
    return h, max(1, f//(2*h).bit_length())


def ranges(m):
    _, b = noise_parameters(m)
    for start in range(0, m.a, b):
        yield range(start, min(start+b, m.a))


def capacity(m, L):
    h, _ = noise_parameters(m)
    width = m.k + sum((2*h+1)**len(I) for I in ranges(m))
    return max(L, (L//m.a)*width + m.a)


def dot(u, v, q):
    return sum(x*y for x, y in zip(u, v, strict=True)) % q


def table(m, A, B, D, statistical=False):
    """A is flat and row-major. D is fixed before sampling any word."""
    cells = []
    h, _ = noise_parameters(m)
    end = len(B) - len(B) % m.a
    if statistical:
        cells.extend(B)
    else:
        for t in range(0, end, m.a):
            row = B[t:t+m.a]
            for j in range(m.k):
                cells.append(dot(row, A[j::m.k], m.q))
            for I in ranges(m):
                part = [row[i] for i in I]
                for pattern in product(range(-h, h+1), repeat=len(I)):
                    cells.append(dot(part, pattern, m.q))
        cells.extend(B[end:])
    if len(cells) > D:
        raise ValueError("table overflow")
    cells.extend([0]*(D-len(cells)))
    return tuple(cells)


def draw_view(m, A, rho, take):
    """Independent witnesses on each full block, uniform short tail."""
    h, _ = noise_parameters(m)
    X, witnesses = [], []
    for _ in range(rho//m.a):
        s = tuple(take(m.w) for _ in range(m.k))
        e = tuple(sum(take(1)-take(1) for _ in range(h)) for _ in range(m.a))
        witnesses.append((s, e))
        for j in range(m.a):
            row = A[j*m.k:(j+1)*m.k]
            X.append((dot(row, s, m.q) + e[j]) % m.q)
    X.extend(take(m.w) for _ in range(rho % m.a))
    return tuple(X), witnesses


def witnessed(m, X, witnesses, read):
    """Requires the actual s,e generating each full block of X."""
    h, _ = noise_parameters(m)
    value = addr = 0
    for s, e in witnesses:
        value += dot((read(addr+i) for i in range(m.k)), s, m.q)
        addr += m.k
        for I in ranges(m):
            code = 0
            for i in I:
                code = code*(2*h+1) + e[i]+h
            value += read(addr+code)
            addr += (2*h+1)**len(I)
    for x in X[len(witnesses)*m.a:]:
        value += read(addr)*x
        addr += 1
    return value % m.q


def _put(m, group, total, out, take):
    """Fill an ordered nonempty signed group of slots with prescribed total."""
    for t, sign in group[:-1]:
        out[t] = take(m.w)
        total -= sign*out[t]
    t, sign = group[-1]
    out[t] = (sign*total) % m.q


def put_active(m, plan, values, is_x, out, take):
    pos = 0
    for pair in plan.runs:
        runs = pair[int(is_x)]
        size = len(runs)-1
        seq = values[pos:pos+size]
        pos += size
        if is_x:
            totals = [*seq, -sum(seq)]
        else:
            edges = (0, *seq, 0)
            totals = [edges[i+1]-edges[i] for i in range(size+1)]
        for group, total in zip(runs, totals, strict=True):
            _put(m, group, total, out, take)
    assert pos == len(values)


def project(m, word):
    """Public test for good words. No linear-closure promise on inputs."""
    indices = tuple(i for i, _ in word)
    plan = layout(m, indices)
    if plan is None:
        return None
    A = tuple(word[t][1] for t in plan.free[:m.a*m.k])
    B, X = [], []
    for br, xr in plan.runs:
        sums = lambda groups: [sum(sign*word[t][1] for t, sign in g) % m.q
                               for g in groups[:-1]]
        B.extend(b % m.q for b in accumulate(sums(br)))
        X.extend(sums(xr))
    return A, tuple(B), tuple(X), sum(word[t][1] for t in plan.Y) % m.q


def server(m, r, take, statistical=False):
    L = r*m.p
    D = capacity(m, L)
    digit = (m.p-1).bit_length() + m.k + L.bit_length() + 8
    J = take(digit) % m.p
    free = tuple(take(digit) % m.p for _ in range(L-m.p))
    indices = complete(m, r, J, free)
    plan = layout(m, indices)
    if plan is None:
        indices = tuple(range(m.p))*r
        out = {t: 0 for t, i in enumerate(indices) if tag(m, i)[0] in ("A","B")}
        return (indices, (0,)*(m.a*m.k)), out, (0,)*D
    out = {}
    for group in plan.A:
        _put(m, group, 0, out, take)
    A = tuple(out[t] for t in plan.free[:m.a*m.k])
    B = tuple(take(m.w) for _ in range(plan.rho))
    put_active(m, plan, B, False, out, take)
    return (indices, A), out, table(m, A, B, D, statistical)


def client(m, header, read, take, statistical=False):
    indices, A = header
    plan = layout(m, indices)
    if plan is None:
        return {t: 0 for t, i in enumerate(indices) if tag(m, i)[0] in ("X","Y")}
    if statistical:
        X = tuple(take(m.w) for _ in range(plan.rho))
        Y = dot((read(i) for i in range(plan.rho)), X, m.q)
    else:
        X, witnesses = draw_view(m, A, plan.rho, take)
        Y = witnessed(m, X, witnesses, read)
    out = {}
    put_active(m, plan, X, True, out, take)
    _put(m, [(t, 1) for t in plan.Y], Y, out, take)
    return out


def assemble(m, indices, first, second):
    return tuple((i, (first if tag(m, i)[0] in ("A","B") else second)[t])
                 for t, i in enumerate(indices))


def sample(k, first_bits, second_bits, *, length=None, statistical=False):
    m = Model.at(k)
    if length is None:
        length = m.L
    if type(length) is not int or length < 2*m.p or length % m.p:
        raise ValueError("use at least two full turns")
    header, first, cells = server(m, length//m.p, first_bits, statistical)
    second = client(m, header, cells.__getitem__, second_bits, statistical)
    return assemble(m, header[0], first, second)
