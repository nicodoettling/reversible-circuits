"""Full interpolation, with actual pair paths for every splice, on tiny cores."""
from collections import Counter, deque
from functools import lru_cache
import itertools as it
import json
from pathlib import Path
import platform
import random

from check_clock import connector, instruction, inv, mul, rotated, trajectory
from check_supply import edges, left, product, right

square = ((0, 1),)*2


def decode(code, p):
    w = []
    for s in code:
        p, e = instruction(p, s)
        if e:
            w.append(e)
    return p, tuple(w)


def encode(n, rng, w, k):
    """Sample compatible instructions with literal success checks."""
    decks = list(it.permutations(range(n)))
    l = len(w)
    while True:
        p = rng.choice(decks)
        code = []
        used = 0
        while used < l:
            if rng.randrange(n) == 0:
                j = rng.randrange(n)
                s = p[j], j
            else:
                a, b = w[used]
                if rng.randrange(2):
                    a, b = b, a
                s = p[a], b
                used += 1
            p, e = instruction(p, s)
            if e:
                assert e == w[used-1]
            code.append(s)
        n0 = len(code)
        if n0 > 2*k+8*l:
            continue
        code = tuple(code)+tuple((rng.randrange(n), rng.randrange(n)) for _ in range(2*k+8*l-n0))
        if any(len({decode(code[t:t+k], p)[0] for p in decks}) != 1 for t in (0, k)):
            continue
        if any(len(decode(code[t:t+4*l], p)[1]) < l for p in decks for t in (2*k, 2*k+4*l)):
            continue
        return code, n0


@lru_cache(None)
def path(n, old, new):
    """BFS within one short window using the literal pair rule."""
    q = deque([old])
    prior = {old: ()}
    while new not in prior:
        w = q.popleft()
        for i in range(len(w)-1):
            g = product(n, w[i:i+2])
            for pair in it.product(edges(n), repeat=2):
                if product(n, pair) != g:
                    continue
                z = w[:i]+pair+w[i+2:]
                if z not in prior:
                    prior[z] = prior[w]+(z,)
                    q.append(z)
    return prior[new]


def rotated_path(w, j):
    z = square+w
    out = [z]
    for b in range(j):
        z = right(z, b+1, b+2)
        out.append(z)
        z = right(z, b, b+1)
        out.append(z)
    for _ in range(j):
        for i in range(len(z)-1):
            z = left(z, i+1, i)
            out.append(z)
    return out


def splice(s, t, g, cut, stats):
    if len(t) > len(s):
        return list(reversed(splice(t, s, g, cut, stats)))
    n = len(g)
    p, a = trajectory(s, g, cut)
    q, b = trajectory(t, g, cut)
    assert p == q
    def before(row):
        return rotated_path(tuple(filter(bool, row)), sum(map(bool, row[:cut])))
    out, back = before(a), before(b)
    a = rotated(a, g, cut)
    b = rotated(b+(None,)*(len(a)-len(b)), g, cut)
    i = j = 0
    z = out[-1]
    for x, y in zip(a, b):
        p, q = instruction_swap(p, x), instruction_swap(q, y)
        i += bool(x)
        stop = 2+i
        start = j
        j += bool(y)
        r = 2+i-j
        new = ((y,) if y else ())+connector(mul(inv(q), p), r)
        assert len(new) == stop-start <= 5
        for word in path(n, z[start:stop], new):
            z = z[:start]+word+z[stop:]
            out.append(z)
            stats['splice_pair_steps'] += 1
    for i in reversed(range(len(z)-2)):
        z = left(z, i+1, i)
        out.append(z)
        z = left(z, i+2, i+1)
        out.append(z)
    assert z == back[-1]
    out.extend(reversed(back[:-1]))
    stats['comparisons'] += 1
    return out


def instruction_swap(p, x):
    if not x:
        return p
    a, b = x
    z = list(p)
    z[a], z[b] = z[b], z[a]
    return tuple(z)


def run(seed, n, odd, identity):
    rng = random.Random(seed+n+int(odd))
    k = 3*n
    l = 2*k+4+int(odd)
    def draw():
        return tuple(rng.choices(edges(n), k=l))
    x = draw()
    while (product(n, x) == tuple(range(n))) != identity:
        x = draw()
    g = product(n, x)
    y = draw()
    while product(n, y) != g:
        y = draw()
    a, ta = encode(n, rng, x, k)
    b, tb = encode(n, rng, y, k)
    stats = Counter()
    z = square+x
    def step(s, t, cut):
        nonlocal z
        route = splice(s, t, g, cut, stats)
        assert z == route[0]
        for u in route[1:]:
            assert len(u) == l+2 and product(n, u) == g
            diff = [i for i in range(l+2) if z[i] != u[i]]
            if diff:
                assert diff == [diff[0], diff[0]+1]
                j = diff[0]
                assert product(n, z[j:j+2]) == product(n, u[j:j+2])
                stats['actual_changes'] += 1
            z = u
    def first(s, cut):
        for i in range(2*k, len(s)+1):
            if sum(map(bool, trajectory(s[:i], g, cut)[1])) == l:
                return i
        raise AssertionError('missing hitting level')
    for j in range(len(a)):
        cut = 2*k if j < k else k
        s, t = b[:j]+a[j:], b[:j+1]+a[j+1:]
        u, v = first(s, cut), first(t, cut)
        if j == 0:
            for i in range(ta, u, -1):
                step(s[:i], s[:i-1], cut)
                stats['initial_tie'] += 1
        if j >= u and j >= v:
            continue
        if u < v:
            for i in range(u, v-1):
                step(s[:i], s[:i+1], cut)
            step(s[:v-1], t[:v], cut)
        elif u > v:
            step(s[:u], t[:u-1], cut)
            for i in range(u-1, v, -1):
                step(t[:i], t[:i-1], cut)
        else:
            step(s[:u], t[:v], cut)
        if u != v:
            stats['shift'] += 1
    for i in range(first(b, k), tb):
        step(b[:i], b[:i+1], k)
        stats['final_tie'] += 1
    assert z == square+y
    return dict(seed=seed, n=n, m=l+2, g=g, **stats)


if __name__ == '__main__':
    data = [run(seed, n, odd, identity) for seed in (71, 991, 1543)
            for n in (3, 4) for odd, identity in [(False, True), (False, False), (True, False)]]
    Path(__file__).with_name('interpolation.json').write_text(
        json.dumps(dict(python=platform.python_version(), runs=data), indent=2)+'\n')
    print({k: sum(row.get(k, 0) for row in data)
           for k in ('comparisons', 'actual_changes', 'splice_pair_steps', 'shift', 'initial_tie', 'final_tie')})
