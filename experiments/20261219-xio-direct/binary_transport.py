"""Generator-based 2-group operations for Q211. Permutations act on the left."""
from itertools import product


def identity(n):
    return tuple(range(n))


def inv(x):
    out = [None] * len(x)
    for a, b in enumerate(x):
        out[b] = a
    return tuple(out)


def mul(a, b):
    return tuple(a[i] for i in b)


def on_two(a, b):
    return a + tuple(len(a)+i for i in b)


def square(p):
    n = len(p)//2
    return tuple(p[i]*n + p[j]-n for i in range(n) for j in range(n, 2*n))


def compress(gens):
    # A generating list, not a complete stabilizer chain.
    seen = {}
    for g in gens:
        for i in range(len(g)):
            if g[i] == i:
                continue
            key = i, g[i]
            if key not in seen:
                seen[key] = g
                break
            g = mul(inv(seen[key]), g)
    return tuple(seen.values())


def split(points, gens):
    """Two-block system for a transitive nontrivial 2-group orbit."""
    root = min(points)
    sides = {x: x for x in points}

    def join(labels, x, y):
        a, b = labels[x], labels[y]
        if a != b:
            labels.update({i: a for i, j in labels.items() if j == b})

    for q in sorted(points):
        if sides[q] == sides[root]:
            continue
        trial = sides.copy()
        join(trial, root, q)
        # Close the proposed equivalence under each generating action.
        again = True
        while again:
            again = False
            for g in gens:
                for x in trial:
                    a, b = g[x], g[trial[x]]
                    if trial[a] != trial[b]:
                        join(trial, a, b)
                        again = True
        if len(set(trial.values())) > 1:
            sides = trial
    assert len(set(sides.values())) == 2
    first = frozenset(i for i in points if sides[i] == sides[root])
    assert len(first)*2 == len(points)
    one = identity(len(gens[0]))
    swap = next(g for g in gens if g[root] not in first)
    steps = (*gens, *map(inv, gens))
    kernel = []
    for v, t in product(steps, (one, swap)):
        vt = mul(v, t)
        kernel.append(vt if vt[root] in first else mul(inv(swap), vt))
    return first, swap, compress(kernel)


def color(rep, gens, before, after, points=None):
    """All matches within rep * <gens>, as a left coset, or None."""
    if points is None:
        points = frozenset(range(len(rep)))
    if len(points) <= 1 or not gens:
        ok = all(before[x] == after[rep[x]] for x in points)
        return (rep, gens) if ok else None
    if len({before[x] for x in points}) == 1:
        col = before[next(iter(points))]
        if all(after[rep[x]] == col for x in points):
            return rep, gens
        return None
    fixed = {x for x in points if all(g[x] == x for g in gens)}
    if fixed:
        if any(before[x] != after[rep[x]] for x in fixed):
            return None
        return color(rep, gens, before, after, points-fixed)
    # Balance unions of whole orbits; peeling one at a time overflows
    # the Python stack on products with many independent actions.
    remaining = set(points)
    orbits = []
    while remaining:
        root = min(remaining)
        remaining.remove(root)
        queue = [root]
        for x in queue:
            for g in gens:
                if g[x] in remaining:
                    remaining.remove(g[x])
                    queue.append(g[x])
        orbits.append(queue)

    def both(t, inside, left):
        hit = color(t, inside, before, after, left)
        if hit is None:
            return None
        return color(*hit, before, after, points-left)

    if len(orbits) > 1:
        a, b = set(), set()
        for orbit in sorted(orbits, key=len, reverse=True):
            (a if len(a) <= len(b) else b).update(orbit)
        return both(rep, gens, frozenset(a))
    left, swap, kernel = split(points, gens)
    a = both(rep, kernel, left)
    b = both(mul(rep, swap), kernel, left)
    if a is None or b is None:
        return a or b
    residual = mul(inv(a[0]), b[0])
    return a[0], compress((*a[1], residual))


def intersect(left, right):
    s, gs = left
    t, gt = right
    n = len(s)
    one = identity(n)
    actions = [square(on_two(g, one)) for g in gs]
    actions.extend(square(on_two(one, g)) for g in gt)
    diagonal = tuple(i//n == i % n for i in range(n*n))
    hit = color(square(on_two(s, t)), tuple(actions), diagonal, diagonal)
    if hit is None:
        return None

    def first(p):
        return tuple(p[n*i]//n for i in range(n))

    return first(hit[0]), tuple(map(first, hit[1]))


def conjugate(gens, z):
    back = inv(z)
    return tuple(mul(back, mul(g, z)) for g in gens)


def binary_group(n, slots, terminal=()):
    """Slots: (permutation, optional) in execution order; optional means involution."""
    one = identity(n)
    gens = tuple(on_two(g, g) for g in terminal)
    for a, optional in reversed(slots):
        z = on_two(a, one)
        conj = conjugate(gens, z)
        if not optional:
            gens = conj
            continue
        assert inv(a) == a
        if conj != gens:
            _, gens = intersect((identity(2*n), gens), (identity(2*n), conj))
        gens = compress((*gens, z))
    return gens


def general_coset(n, slots, offset, terminal=()):
    """Bounded coset slots given by their whole lists of allowed letters."""
    one = identity(n)
    rep = on_two(offset, offset)
    gens = tuple(on_two(g, g) for g in terminal)
    for choices in reversed(slots):
        letters = tuple(on_two(a, one) for a in choices)
        parts = []
        for answers in product(letters, repeat=len(letters)):
            part = None
            for raw, reply in zip(letters, answers):
                coset = (mul(inv(reply), mul(rep, raw)), conjugate(gens, raw))
                part = coset if part is None else intersect(part, coset)
                if part is None:
                    break
            if part is not None:
                parts.append(part)
        if not parts:
            return None
        # The union is a coset by the unrestricted winning-group argument.
        rep = parts[0][0]
        gens = compress(g for t, hs in parts for g in (*hs, mul(inv(rep), t)))
    return rep, gens


def puncture(r, omit):
    n = len(r)
    back = inv(r)
    return tuple(i not in omit and back[i] == j
                 for i in range(n) for j in range(n))


def match(left, right, relation):
    if relation is None:
        return False
    rep, gens = relation
    return color(square(rep), tuple(map(square, gens)), left, right) is not None


def grow(target, schedule, terminal=(), omit=()):
    """Exact finite check uses no frontier cap. Grow a prefix in execution order."""
    n = len(target)
    live = {identity(n): ()}
    profile = []
    for i, a in enumerate(schedule):
        candidates = {}
        for r, word in live.items():
            for flag in (0, 1):
                candidates.setdefault(mul(a, r) if flag else r, (*word, flag))
        outside = [(b, True) for b in schedule[i+1:]] + [(inv(target), False)]
        relation = identity(2*n), binary_group(n, outside, terminal)
        live, kept = {}, []
        for r, word in candidates.items():
            graph = puncture(r, omit)
            if not any(match(graph, old, relation) for old in kept):
                live[r] = word
                kept.append(graph)
        profile.append((len(candidates), len(live)))
    chosen = min(live, key=lambda r: sum(a != b for a, b in zip(r, target)))
    return chosen, live[chosen], profile


def probe_tree(n, slots, points, wanted):
    """Pruned binary decision tree as a layered DAG. Exact address tests."""
    layers = []
    states = {tuple(points)}
    for letters in slots:
        assert 1 <= len(letters) <= 2
        layer = {s: tuple((a, tuple(a[i] for i in s)) for a in letters)
                 for s in sorted(states)}
        states = {t for children in layer.values() for _, t in children}
        layers.append(layer)
    end = tuple(wanted[i] for i in points)
    live = {end} & states
    for layer in reversed(layers):
        for s in tuple(layer):
            layer[s] = tuple((a, t) for a, t in layer[s] if t in live)
            if not layer[s]:
                del layer[s]
        live = set(layer)
    if not live:
        return None
    return (n, tuple(points), layers, end)


def tree_coset(first, second, terminal=(), offset=None):
    """Win by an isomorphism of the two pruned trees, not a DAG bijection."""
    if first is None or second is None:
        return None
    n, root, left, end = first
    other_n, start, right, finish = second
    assert n == other_n and len(left) == len(right)
    one = identity(n)
    if offset is None:
        offset = one
    wins = {(end, finish): (on_two(offset, offset),
                            tuple(on_two(g, g) for g in terminal))}
    for a, b in zip(reversed(left), reversed(right)):
        parent = {}
        for x, y in product(a, b):
            if len(a[x]) != len(b[y]):
                continue
            parts = []
            for replies in (b[y], b[y][::-1]) if len(b[y]) == 2 else (b[y],):
                part = None
                for (raw, s), (reply, t) in zip(a[x], replies):
                    if (s, t) not in wins:
                        break
                    rep, gens = wins[s, t]
                    v = on_two(raw, one)
                    w = on_two(reply, one)
                    c = (mul(inv(w), mul(rep, v)), conjugate(gens, v))
                    part = c if part is None else intersect(part, c)
                    if part is None:
                        break
                else:
                    parts.append(part)
            if parts:
                base = parts[0][0]
                gen = compress(g for t, hs in parts for g in (*hs, mul(inv(base), t)))
                parent[x, y] = base, gen
        wins = parent
    return wins.get((root, start))
