"""Exact bridge trials and literal subsequence extraction. Zero-based labels.

Entropy interface: pass an object with an unbiased randrange(upper) method.
The large constants make this a reference implementation, not a tuned sampler.
"""
from dataclasses import dataclass
from itertools import combinations
from math import factorial, isqrt

FAIL = None


def inv(p):
    z = [0]*len(p)
    for i, x in enumerate(p):
        z[x] = i
    return tuple(z)


def mul(p, q):
    return tuple(p[j] for j in q)


def product(n, w):
    p = list(range(n))
    for a, b in w:
        p[a], p[b] = p[b], p[a]
    return tuple(p)


def edge(i, j):
    return (i, j) if i < j else (j, i)


def cycle_type(p):
    out, seen = [], set()
    for i in range(len(p)):
        if i not in seen:
            s = 0
            while i not in seen:
                s += 1
                seen.add(i)
                i = p[i]
            out.append(s)
    return tuple(sorted(out))


def canonical(shape):
    p = []
    for s in shape:
        a = len(p)
        p.extend(range(a+1, a+s))
        p.append(a)
    return tuple(p)


def choose(weights, rng):
    r = rng.randrange(sum(weights))
    for i, x in enumerate(weights):
        if r < x:
            return i
        r -= x
    raise AssertionError('invalid integer choice')


def constraints(n, g, deck, free):
    # For p Q=g require Q(g^{-1}(p(i)))=i outside the free positions.
    h = inv(g)
    target = tuple(i for i in range(n) if i not in free)
    start = tuple(h[deck[i]] for i in target)
    return start, target


class Tail:
    """Count and sample by ordered tuples, or by cycle types on a full fallback."""
    def __init__(self, n, length, start, target):
        self.n, self.length = n, length
        self.edges = tuple(combinations(range(n), 2))
        self.start, self.target = start, target
        self.full = len(target) == n
        if not target:
            self.count = len(self.edges)**length
            return
        if self.full:
            self.start = inv(start)  # target is (0,1,...,n-1)
            assert target == tuple(range(n))
        # Iterative orbit exploration, then exact continuation tables.
        key = self.key(self.start)
        transitions = {}
        todo = [key]
        while todo:
            x = todo.pop()
            if x in transitions:
                continue
            p = canonical(x) if self.full else x
            row = tuple(self.key(self.step(p, a, b)) for a, b in self.edges)
            transitions[x] = row
            todo.extend(y for y in row if y not in transitions)
        final = self.key(target)
        layer = {x: int(x == final) for x in transitions}
        self.table = [layer]
        for _ in range(length):
            layer = {x: sum(layer[y] for y in row) for x, row in transitions.items()}
            self.table.append(layer)
        self.count = layer[key]

    def key(self, x):
        return cycle_type(x) if self.full else x

    @staticmethod
    def step(p, a, b):
        return tuple(b if i == a else a if i == b else i for i in p)

    def sample(self, rng):
        if not self.target:
            return tuple(self.edges[rng.randrange(len(self.edges))] for _ in range(self.length))
        p, w = self.start, []
        for l in range(self.length-1, -1, -1):
            row = [self.step(p, *e) for e in self.edges]
            j = choose([self.table[l][self.key(q)] for q in row], rng)
            p = row[j]
            w.append(self.edges[j])
        assert p == self.target
        # The tuple walk applies swaps in reverse word order. In full
        # fallback we started at the inverse, so reverse that convention.
        return tuple(w if self.full else reversed(w))


@dataclass(frozen=True)
class Schedule:
    n: int
    groups: int
    size: int
    t: int
    u: int

    @classmethod
    def standard(cls, n):
        assert n >= 2
        k = max(1, isqrt(n)//2)
        t = n*n.bit_length()
        return cls(n, k, k, t, 5*t)

    def counts(self):
        """The two binomial modes. Only their sum is tested."""
        def mode(t, copies):
            return ((t+1)*(self.n-1))//(self.n-1+copies)
        return mode(self.t, self.groups), mode(self.u, 1)


def threshold(n):
    return 8*n*n.bit_length()


def raw_tape(s, rng):
    for length, colors in [(s.t, s.groups), (s.u, 1)]:
        for _ in range(length):
            i = rng.randrange(s.n)
            z = rng.randrange(s.n-1+colors)
            if z >= s.n-1:
                yield i, i, z-s.n+1
            else:
                yield i, z+int(z >= i), -1


@dataclass
class Record:
    log: tuple
    deck: tuple
    free: frozenset
    # Extra public data for exact history-fiber tests.
    public: tuple

    def recover(self, endpoint):
        p, ix, first, second = list(endpoint), list(inv(endpoint)), [], []
        for i, j, incoming, phase in reversed(self.log):
            if j < 0:
                j = ix[incoming]
            if j != i:
                (first if phase == 0 else second).append(edge(i, j))
                ix[p[i]], ix[p[j]] = j, i
                p[i], p[j] = p[j], p[i]
        assert p == list(range(len(p)))
        return tuple(reversed(first)), tuple(reversed(second))


def record(s, tape, diagnostics=False):
    """Expose a transcript. Only the complement of free in deck is public."""
    n = s.n
    p, log, public = list(range(n)), [], []
    color, sizes = [s.groups]*n, [0]*s.groups
    winner = None
    late = True
    for b, (i, j, tag) in enumerate(tape):
        phase = int(b >= s.t)
        if b == s.t:
            if winner is not None:
                color = [0 if c == winner else 1 for c in color]
                sizes = [s.size]
                if diagnostics:
                    public.append(('retain', winner, tuple(None if c == 0 else p[z] for z,c in enumerate(color))))
        if b == s.t + s.u//2 and winner is not None:
            late = 10*sizes[0] < 9*n
        active = (not phase and winner is None) or (phase and winner is not None)
        if active:
            c = tag if i == j else color[j]
        if active and c < color[i]:
            # Insert i into c. Hide j, including whether j=i.
            if color[i] < len(sizes):
                sizes[color[i]] -= 1
            sizes[c] += 1
            color[i] = c
            log.append((i, -1, p[i], phase))
            if diagnostics:
                public.append(('insert', c, i, p[i]))
            if not phase and sizes[c] == s.size:
                winner = c
        else:
            color[i], color[j] = color[j], color[i]
            log.append((i, j, -1, phase))
            if diagnostics:
                public.append(('plain', i, j, tag))
        p[i], p[j] = p[j], p[i]
    free = frozenset(i for i,c in enumerate(color) if c == 0) if winner is not None else frozenset()
    if winner is None or late or n-len(free) > s.size:
        free = frozenset()
    if diagnostics:
        public.append(('end', tuple(None if i in free else p[i] for i in range(n))))
    # The sampled order on free slots will never be used again.
    return Record(tuple(log), tuple(p), free, tuple(public))


def trial(s, m, g, rng):
    """One exact unnormalised trial. Requires a parity-smoothed tail.

    The caller uses a common schedule for both sides of any coin race.
    """
    n = s.n
    a, b = s.counts()
    ell = m-a-b
    assert ell >= 0
    rec = record(s, raw_tape(s, rng))
    st, target = constraints(n, g, rec.deck, rec.free)
    tail = Tail(n, ell, st, target)
    total = (n*(n-1)//2)**ell
    top = tail.count*factorial(n)
    bot = 4*total*factorial(len(rec.free))
    assert 0 <= top <= bot
    if rng.randrange(bot) >= top:
        return FAIL
    w = tail.sample(rng)
    endpoint = mul(g, inv(product(n, w)))
    f, h = rec.recover(endpoint)
    if len(f)+len(h) != a+b:
        return FAIL
    return f+h+w


def bridge(n, m, g, rng):
    if n < 2 or sorted(g) != list(range(n)):
        raise ValueError('bad degree or permutation')
    b = n-len(cycle_type(g))
    if m < b or (m-b)%2:
        raise ValueError('infeasible length')
    if m < threshold(n):
        # Exact for tests and tiny cases, no polynomial claim here.
        return Tail(n, m, inv(g), tuple(range(n))).sample(rng)
    s = Schedule.standard(n)
    while True:
        w = trial(s, m, g, rng)
        if w is not FAIL:
            return w


def ratio_coin(n, a, g, b, h, rng):
    """Return true with probability h_a(g)/(4*h_b(h)), h a walk probability."""
    assert min(a, b) >= threshold(n)
    if n <= 8:
        # Fixed small degrees admit a much cheaper exact integer shortcut.
        e = tuple(range(n))
        d = n*(n-1)//2
        u = Tail(n, a, inv(g), e).count * d**b
        v = Tail(n, b, inv(h), e).count * d**a
        return rng.randrange(4*v) < u
    s = Schedule.standard(n)
    return race_coin(lambda: trial(s, a, g, rng) is not FAIL,
                     lambda: trial(s, b, h, rng) is not FAIL, rng)


def race_coin(top, bottom, rng):
    """Exact ratio top/(4*bottom), for positive means with ratio <= 3/4."""
    level, j, num, den = 0, 1, 1, 4
    while True:
        bound = 512 << level
        while 0 < j < bound:
            while True:
                down = rng.randrange(num+den) < num
                if (top if down else bottom)():
                    break
            j += -1 if down else 1
        if not j:
            return True
        scale = 32 << level
        if rng.randrange((scale+1)**bound) >= scale**bound:
            return False
        num *= scale+1
        den *= scale
        level += 1


def greedy(reservoir, target):
    hits = []
    for j, t in enumerate(reservoir):
        if len(hits) == len(target):
            break
        if t == target[len(hits)]:
            hits.append(j)
    return tuple(hits) if len(hits) == len(target) else FAIL


def extract(n, host, m, rng):
    """Increasing zero-based indices, or None. Assumes a uniform identity host."""
    b, d = threshold(n), n*(n-1)//2
    if m < b or m%2 or len(host) < m+2*d*b or len(host)%2:
        raise ValueError('outside the extraction theorem')
    cut, end = m-b, m-b+2*d*b
    g = inv(product(n, host[:cut]))
    h = inv(product(n, host[:end]))
    if not ratio_coin(n, b, g, len(host)-end, h, rng):
        return FAIL
    hits = greedy(host[cut:end], bridge(n, b, g, rng))
    if hits is FAIL:
        return FAIL
    return tuple(range(cut))+tuple(cut+j for j in hits)


def extract_with_sampler(n, host, m, draw, rng):
    """Match an independent draw() of an m-gate word, preserving its law.

    On failure discard the host. This version also works below threshold,
    given a sampler for that length. The target must use the same alphabet.
    """
    if n < 2 or m < 0 or m%2 or len(host)%2:
        raise ValueError('bad identity length or degree')
    if m == 0:
        return ()
    b = threshold(n)
    end = n*(n-1)*m
    if len(host) < end+b:
        raise ValueError('insufficient slack')
    h = inv(product(n, host[:end]))
    e = tuple(range(n))
    if not ratio_coin(n, b, e, len(host)-end, h, rng):
        return FAIL
    word = draw()
    if len(word) != m or product(n, word) != e:
        raise ValueError('invalid draw')
    return greedy(host[:end], word)


def witness_tables(n, host, m):
    """Count m-position witnesses in a fixed host. Up to N! states per layer."""
    base = [{tuple(range(n)): 1}] + [{} for _ in range(m)]
    tables = [base]
    for a,b in reversed(host):
        old = tables[-1]
        new = [row.copy() for row in old]
        for j in range(1,m+1):
            for x,count in old[j-1].items():
                y = Tail.step(x,a,b)
                new[j][y] = new[j].get(y,0) + count
        tables.append(new)
    return tables


def uniform_witness(n, host, m, rng):
    """Exact uniform successful index set for this host. Exponential worst case."""
    x = tuple(range(n))
    tables = witness_tables(n, host, m)
    if not tables[-1][m].get(x):
        return FAIL
    ids = []
    for i,(a,b) in enumerate(host):
        if not m:
            break
        below = tables[-2-i]
        y = Tail.step(x,a,b)
        if choose((below[m].get(x,0), below[m-1].get(y,0)),rng):
            ids.append(i)
            x = y
            m -= 1
    assert not m and x == tuple(range(n))
    return tuple(ids)
