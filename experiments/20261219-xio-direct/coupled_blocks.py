"""Q212: exact module sieve for a coset of coupled blocks."""
from itertools import product
from binary_transport import color, compress, identity, intersect, inv, mul, on_two, split


def marker(bits):
    return tuple(i ^ bits[i//2] for i in range(2*len(bits)))


def lift(gens):
    return tuple(on_two(g, marker([int(i == j) for j in range(len(gens))]))
                 for i, g in enumerate(gens))


def acts(p, i, n):
    return tuple(p[j]-n*i for j in range(n*i, n*(i+1)))


def members(gens, p):
    one = identity(len(p))
    return color(one, gens, p, one) is not None


def interface(one, gens, prefix, suffix, cap):
    joined = compress((*prefix, *suffix))
    states = [one]
    for c in states:
        for a in gens:
            alt = mul(a, c)
            if not any(members(joined, mul(inv(d), alt)) for d in states):
                if len(states) >= cap:
                    raise OverflowError("interface cap")
                states.append(alt)
    return states


def find_order(n, m, gens, cap, run_cap):
    """Keep one witness per reachable subset with bounded width and intervals."""
    assert cap >= 1 and run_cap >= 1
    one = identity(n*m)
    queue = [frozenset()]
    seen = set(queue)
    order = {queue[0]: ()}
    for done in queue:
        if len(done) == m:
            return order[done]
        for j in range(m):
            trial = done | {j}
            if trial in seen:
                continue
            seen.add(trial)
            if sum(i-1 not in trial for i in trial) > run_cap:
                continue
            a = tuple(i+1 if i//n in trial else 0 for i in one)
            b = tuple(i+1 if i//n not in trial else 0 for i in one)
            prefix = color(one, gens, b, b)[1]
            suffix = color(one, gens, a, a)[1]
            try:
                interface(one, gens, prefix, suffix, cap)
            except OverflowError:
                continue
            queue.append(trial)
            order[trial] = (*order[done], j)
    return None


def trellis(n, m, gens, cap):
    """Enumerate interfaces, not the group. Return layers of transition cosets."""
    degree = n*m + 2*len(gens)
    one = identity(degree)
    big = lift(gens)
    old, prev_suffix = [one], big
    layers, widths = [], [1]

    def support(lo, hi):
        labels = tuple(i+1 if lo <= i < hi else 0 for i in one)
        return color(one, big, labels, labels)[1]

    for cut in range(1, m+1):
        prefix = support(n*cut, n*m)
        suffix = support(0, n*cut)
        states = interface(one, big, prefix, suffix, cap)
        edges = []
        for i, c in enumerate(old):
            for j, d in enumerate(states):
                hit = intersect((one, prev_suffix), (mul(inv(c), d), prefix))
                if hit is not None:
                    edges.append((i, j, c, *hit))
        layers.append(edges)
        widths.append(len(states))
        old, prev_suffix = states, suffix
    assert widths[-1] == 1
    return layers, widths


class Module:
    """Leading columns at nonunit pivots also need their annihilator rows."""

    def __init__(self, q):
        self.q = q
        self.basis = {}

    def add(self, v):
        q = self.q
        stack = [v]
        changed = False
        while stack:
            x = stack.pop()
            for i in range(len(x)):
                if not x[i]:
                    continue
                old = self.basis.get(i)
                if old is not None and x[i] % old[i] == 0:
                    k = x[i] // old[i]
                    x = tuple((a-k*b) % q for a, b in zip(x, old))
                    continue
                low = x[i] & -x[i]
                k = pow(x[i]//low, -1, q)
                x = tuple(a*k % q for a in x)
                self.basis[i] = x
                changed = True
                if old is not None:
                    stack.append(old)
                if low > 1:
                    stack.append(tuple(a*(q//low) % q for a in x))
                break
        return changed

    def close(self, gens, apply):
        queue = list(self.basis.values())
        for v in queue:
            for g in gens:
                w = apply(g, v)
                if self.add(w):
                    queue.append(w)

    def tags(self, target, t):
        p = len(target)
        w = (*target, *(0 for _ in range(t)))
        for i in range(p):
            if w[i]:
                x = self.basis.get(i)
                if not x or w[i] % x[i]:
                    return None
                w = tuple((a - (w[i]//x[i])*b) % self.q for a, b in zip(w, x))

        def decode(z):
            assert all(i in (0, self.q//2) for i in z[p:])
            return tuple(int(bool(i)) for i in z[p:])

        return decode(w), tuple(decode(v) for i, v in self.basis.items() if i >= p)


def matrix(p):
    # Row-major with row y, column x for the image p[x]=y.
    return (1, *(int(v == y) for y in range(len(p)) for v in p))


def transport(v, a, tags, q):
    n = len(a)
    tail = v[n*n+1:]
    rows = (z for i in inv(a) for z in v[1+i*n:1+i*n+n])
    return (v[0], *rows, *((x+v[0]*b*(q//2)) % q for x, b in zip(tail, tags)))


def sieve(target, r, gens, q, cap):
    n, t = len(target), len(gens)
    m = len(r)//n
    assert m and n*m == len(r) and q >= 2 and q & (q-1) == 0
    layers, widths = trellis(n, m, gens, cap)
    states = [Module(q)]
    states[0].add((*matrix(identity(n)), *(0 for _ in gens)))
    for i, edges in enumerate(layers):
        nxt = [Module(q) for _ in range(widths[i+1])]

        def advance(g, v):
            tags = tuple(g[j] % 2 ^ j % 2 for j in range(n*m, n*m+2*t, 2))
            return transport(v, acts(g, i, n), tags, q)

        for s, d, c, a, subgroup in edges:
            local = Module(q)
            for x in states[s].basis.values():
                local.add(x)
            local.close(subgroup, advance)
            base = mul(acts(r, i, n), acts(c, i, n))
            for x in local.basis.values():
                nxt[d].add(transport(advance(a, x), base, (0,)*t, q))
        states = nxt
    return states[0].tags(matrix(target), t), widths


def contraction(n, runs, j):
    """Insert action j, composing adjacent intervals in the original order."""
    pieces = sorted([*runs, (j, j)])
    next_runs = []
    for lo, hi in pieces:
        if next_runs and next_runs[-1][1]+1 == lo:
            next_runs[-1] = (next_runs[-1][0], hi)
        else:
            next_runs.append((lo, hi))
    edges = []
    size = n*n
    for pos, digits in enumerate(product(range(size), repeat=len(pieces))):
        labels = dict(zip([*runs, (j, j)], digits))
        dst = 0
        last = None
        for lo, hi in pieces:
            y, x = divmod(labels[lo, hi], n)
            if lo == last:
                if dst // n % n != x:
                    break
                dst += n*(y-x)
            else:
                dst = dst*size + y*n + x
            last = hi+1
        else:
            edges.append((pos+1, dst+1))
    return next_runs, edges


def reordered(target, r, gens, q, cap, order, run_cap):
    n, m, t = len(target), len(order), len(gens)
    assert sorted(order) == list(range(m)) and len(r) == n*m
    change = tuple(j*n+i for j in order for i in range(n))
    renamed = [mul(inv(change), mul(g, change)) for g in gens]
    layers, widths = trellis(n, m, renamed, cap)
    runs = []
    states = [Module(q)]
    states[0].add((1, 1, *(0 for _ in gens)))
    for i, (edges, j) in enumerate(zip(layers, order)):
        if len(runs)+1 > run_cap and not any(j in (a-1, b+1) for a, b in runs):
            raise OverflowError("interval cap")
        runs, join = contraction(n, runs, j)
        output_size = (n*n)**len(runs)
        nxt = [Module(q) for _ in range(widths[i+1])]

        def append(v):
            data = (z*b for z in v[1:len(v)-t] for b in matrix(identity(n))[1:])
            return (v[0], *data, *v[len(v)-t:])

        def advance(g, v):
            a = inv(acts(g, i, n))
            tags = tuple(g[k] % 2 ^ k % 2 for k in range(n*m, n*m+2*t, 2))
            data = (v[off+n*y+x] for off in range(1, len(v)-t, n*n)
                    for y in a for x in range(n))
            return (v[0], *data, *((x+v[0]*b*(q//2)) % q
                                   for x, b in zip(v[len(v)-t:], tags)))

        for s, d, c, a, subgroup in edges:
            local = Module(q)
            for x in states[s].basis.values():
                local.add(append(x))
            local.close(subgroup, advance)
            base = mul(acts(r, j, n), acts(c, i, n))
            move = list(a)
            move[i*n:(i+1)*n] = [i*n+k for k in mul(base, acts(a, i, n))]
            for x in local.basis.values():
                v = advance(move, x)
                out = [v[0]] + [0]*output_size
                for src, dst in join:
                    out[dst] = (out[dst]+v[src]) % q
                nxt[d].add((*out, *v[len(v)-t:]))
        states = nxt
    return states[0].tags(matrix(target), t), widths


def restrict(r, gens, tags):
    if tags is None:
        return None
    n, t = len(r), len(gens)
    base, directions = tags
    if len(directions) == t:
        return r, gens
    one = identity(n)
    allowed = tuple(on_two(g, identity(2*t)) for g in gens)
    allowed += tuple(on_two(one, marker(w)) for w in directions)
    hit = intersect((identity(n+2*t), lift(gens)), (on_two(one, marker(base)), allowed))
    if hit is None:
        return None
    v, new = hit
    return mul(r, v[:n]), compress(h[:n] for h in new)


def act(n, r):
    p = identity(n)
    for i in range(len(r)//n):
        p = mul(acts(r, i, n), p)
    return p


def bisect(gens):
    a = next(i for i, x in enumerate(gens[0]) if i != x)
    points, queue = {a}, [a]
    for x in queue:
        for g in gens:
            if g[x] not in points:
                points.add(g[x])
                queue.append(g[x])
    _, offset, kernel = split(frozenset(points), gens)
    return offset, kernel


def solve(target, r, gens, q, cap, nodes):
    """Return a checked element. Overflow and exhaustion are distinct."""
    todo = [(r, compress(gens))]
    history = []
    while todo:
        if len(history) >= nodes:
            raise OverflowError("node cap")
        v, gs = todo.pop()
        if act(len(target), v) == target:
            return v, history
        if not gs:
            history.append(("empty", 1))
            continue
        tags, widths = sieve(target, v, gs, q, cap)
        kept = restrict(v, gs, tags)
        if kept is None:
            action = "reject"
        elif len(tags[1]) < len(gs):
            action = "force"
            todo.append(kept)
        else:
            action = "split"
            offset, kernel = bisect(gs)
            todo.extend(((mul(v, offset), kernel), (v, kernel)))
        history.append((action, max(widths)))
    return None, history
