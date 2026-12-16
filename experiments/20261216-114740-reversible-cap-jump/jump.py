"""Reversible capped-component jump on ordered transposition identity words.

Labels are 0,...,N-1, edges are sorted pairs, and products act rightmost
first. The caller supplies an RNG supporting unbiased randrange. Construction
of a proposal uses integer unranking so small state tests can exhaust all
codes, including invalid ones. The work per attempt is polynomial in N,m.
"""
from functools import lru_cache
from itertools import combinations, product
from small_support import Tables
from math import comb, factorial


def edge(a, b):
    return (a, b) if a < b else (b, a)


def conjugate(t, by):
    a, b = by
    x, y = t
    def image(i):
        return b if i == a else a if i == b else i
    return edge(image(x), image(y))


def value(labels, w):
    p = {i: i for i in labels}
    for a, b in w:
        p[a], p[b] = p[b], p[a]
    return p


def groups(w):
    """Lists of positions, ordered by first occurrence of each component."""
    parent = {}
    def root(a):
        parent.setdefault(a, a)
        while a != parent[a]:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for a, b in w:
        parent[root(a)] = root(b)
    parts = {}
    for i, (a, _) in enumerate(w):
        parts.setdefault(root(a), []).append(i)
    return list(parts.values())


def support(w):
    return tuple(sorted({x for t in w for x in t}))


def tree_positions(w):
    parent = {}
    def root(x):
        parent.setdefault(x, x)
        while x != parent[x]:
            x = parent[x]
        return x
    chosen = []
    for i, (a, b) in enumerate(w):
        u, v = root(a), root(b)
        if u != v:
            chosen.append(i)
            parent[u] = v
    return tuple(chosen)


def choose(items, size, rank):
    """Combination in lexicographic order."""
    out = []
    for j, x in enumerate(items):
        if not size:
            break
        count = comb(len(items)-j-1, size-1)
        if rank < count:
            out.append(x)
            size -= 1
        else:
            rank -= count
    assert rank == 0 and size == 0
    return tuple(out)


def digits(rank, alphabet, count):
    out = []
    for _ in range(count):
        rank, i = divmod(rank, len(alphabet))
        out.append(alphabet[i])
    assert rank == 0
    return tuple(out)


def tree(labels, code):
    seq = digits(code, labels, len(labels)-2)
    avail = set(labels)
    result = []
    for j, x in enumerate(seq):
        leaf = min(avail.difference(seq[j:]))
        result.append(edge(leaf, x))
        avail.remove(leaf)
    return result + [tuple(sorted(avail))]


def ordered_tree(labels, code):
    code, order = divmod(code, factorial(len(labels)-1))
    remaining = tree(labels, code)
    out = []
    while remaining:
        order, k = divmod(order, len(remaining))
        out.append(remaining.pop(k))
    return tuple(out)


def tree_for_product(labels, cycle, code):
    """The parent edge of vertex i has index i. Root 0 goes to min(labels)."""
    v = len(labels)
    nbr = [[] for _ in labels]
    for i, j in tree(tuple(range(v)), code):
        nbr[i].append(j)
        nbr[j].append(i)
    parent = {0: 0}
    queue = [0]
    for u in queue:
        for x in nbr[u]:
            if x not in parent:
                parent[x] = u
                queue.append(x)
    w = tuple(edge(i, parent[i]) for i in range(1, v))
    p = value(range(v), w)
    x, y = 0, labels[0]
    rename = {}
    for _ in range(v):
        rename[x] = y
        x, y = p[x], cycle[y]
    if len(set(rename.values())) != v:
        return None
    return tuple(edge(rename[i], rename[j]) for i, j in w)


def correction(labels, prefix, slots):
    p = value(labels, prefix)
    out = []
    for x in labels:
        if p[x] != x:
            y = next(y for y in labels if p[y] == x)
            out.append(edge(x, y))
            p[x], p[y] = p[y], p[x]
    assert len(out) <= slots and (slots-len(out)) % 2 == 0
    return tuple(out)+(labels[:2],)*(slots-len(out))


@lru_cache(maxsize=1)
def triples():
    labels = (0,1,2)
    return tuple(w for w in product(combinations(labels, 2), repeat=4)
                 if len(support(w))==3 and tuple(value(labels,w).values())==labels)


@lru_cache(maxsize=16384)
def component_size(k, v):
    if v == 2:
        return 1
    if (k,v) == (2,3):
        return len(triples())
    return comb(2*k, v-1)*comb(v, 2)**(2*k-v+1)*v**(v-2)


def component(labels, k, code):
    if len(labels) == 2:
        return (labels,)*(2*k)
    v = len(labels)
    if (k,v) == (2,3):
        return tuple((labels[a],labels[b]) for a,b in triples()[code])
    code, tree_code = divmod(code, v**(v-2))
    code, tail_code = divmod(code, comb(v, 2)**(2*k-v+1))
    pos = choose(range(2*k), v-1, code)
    tail = digits(tail_code, list(combinations(labels, 2)), 2*k-v+1)
    head = tree_for_product(labels, value(labels, reversed(tail)), tree_code)
    if head is None:
        return None
    w = list(head+tail)
    # Undo the extraction braids, last chosen position first.
    for i in reversed(range(v-1)):
        for j in range(i, pos[i]):
            a, b = w[j:j+2]
            w[j:j+2] = conjugate(b, a), a
    return tuple(w) if tree_positions(w) == pos else None


class Caps:
    """Padded code counts. Invalid reverse codes trigger a fresh landing."""
    def __init__(self, n, h, kmax):
        self.kmax = kmax
        self.mass = {(u, 0): 1 for u in range(n+1)}
        for j in range(1, h+1):
            for u in range(n+1):
                self.mass[u, j] = sum(b for _, _, b in self.branches(u, j))
        self.size = self.mass[n, h]

    def branches(self, n, h):
        for k in range(1, min(self.kmax, h)+1):
            for v in range(2, min(k+1, n)+1):
                ways = (comb(2*h-1, 2*k-1)*comb(n, v)*component_size(k, v)
                        * self.mass[n-v, h-k])
                if ways:
                    yield k, v, ways

    def decode(self, labels, h, code):
        word = [None]*(2*h)
        free = list(range(2*h))
        while h:
            n = len(labels)
            for k, v, count in self.branches(n, h):
                if code < count:
                    break
                code -= count
            else:
                raise ValueError('bad rank')
            code, rest = divmod(code, self.mass[n-v, h-k])
            code, cc = divmod(code, component_size(k, v))
            code, ls = divmod(code, comb(n, v))
            sub = choose(labels, v, ls)
            pos = (free[0],)+choose(free[1:], 2*k-1, code)
            chunk = component(sub, k, cc)
            if chunk is None:
                return None
            for i, t in zip(pos, chunk):
                word[i] = t
            labels = tuple(i for i in labels if i not in sub)
            free = [i for i in free if i not in pos]
            h -= k
            code = rest
        return tuple(word)


def destination_size(n, r, s):
    return (comb(n, s)*s**(s-2)*factorial(s-1)
            * comb(s, 2)**(r-2*s+2))


def destination(labels, r, s, code):
    code, mid = divmod(code, comb(s, 2)**(r-2*s+2))
    code, tc = divmod(code, s**(s-2)*factorial(s-1))
    subset = choose(labels, s, code)
    w = ordered_tree(subset, tc)+digits(mid, list(combinations(subset, 2)), r-2*s+2)
    return w+correction(subset, w, s-1)


def pairs(labels, a, b):
    if a == b:
        return [(e, e) for e in combinations(labels, 2)]
    if not set(a).intersection(b):
        return [(a, b), (b, a)]
    c = conjugate(b, a)
    return [(a, b), (b, c), (c, a)]


@lru_cache(maxsize=4)
def destinations(n, r, cap, cutoff):
    best = max((destination_size(n,r,s),s) for s in range(3,min(n,r//2+1)+1))
    # A capped word needs at least two labels per nontrivial component.
    limit = min(n, cutoff, 2*((r//2+cap-1)//cap)-1)
    if limit >= 3:
        tables = Tables()
        alt = max((tables.size(n,r,s),s) for s in range(3,limit+1))
        if alt[0] > best[0]:
            return (*alt,tables)
    return (*best,None)


class Fiber:
    """A fixed priority order is valid. Optionally redraw independently."""
    def __init__(self, n, w, budget, cap, priority=None, cutoff=None):
        self.w = w
        self.mode = 'other'
        self.cap = cap
        parts = groups(w)
        if priority is not None:
            rank = {p: i for i,p in enumerate(priority)}
            parts.sort(key=lambda c: min(rank[i] for i in c))
        frozen = set()
        for block in parts:
            if len(w)-len(frozen) <= budget:
                break
            if len(block) > 2*cap:
                return
            frozen.update(block)
        self.pos = tuple(i for i in range(len(w)) if i not in frozen)
        self.active = tuple(w[i] for i in self.pos)
        r = self.r = len(self.pos)
        self.labels = tuple(sorted(set(range(n)).difference(support(w[i] for i in frozen))))
        u = len(self.labels)
        if r <= 2*cap or r < 4 or u < 3:
            return
        limit = 4*(u+r).bit_length()
        self.D, s, self.tables = destinations(u, r, cap, limit if cutoff is None else min(limit,cutoff))
        actual = support(self.active)
        if all(len(c) <= 2*cap for c in groups(self.active)):
            self.mode = 'cap'
        elif self.tables is not None and len(actual) == s:
            first = list(combinations(actual,2)).index(self.active[0])
            self.mode = 'arrival' if first<comb(s,2)//2 else 'extended'
        elif len(actual) == s and len(tree_positions(self.active[:s-1])) == s-1:
            self.mode = 'arrival' if self.active[-(s-1):] == correction(
                actual, self.active[:r-s+1], s-1) else 'extended'
        self.s = s

    def put(self, active):
        if active is None:
            return self.w
        out = list(self.w)
        for i, x in zip(self.pos, active):
            out[i] = x
        return tuple(out)

    def landing(self, rank):
        if self.tables is not None:
            return self.put(self.tables.decode(self.labels,self.r,self.s,rank,choose))
        return self.put(destination(self.labels, self.r, self.s, rank))

    def target(self, table, rank):
        """None requests an independent uniform landing, only on the B side."""
        if self.mode == 'cap':
            return self.landing(rank) if rank < self.D else self.w
        if self.mode != 'arrival':
            return self.w
        if rank < table.size:
            active = table.decode(self.labels, self.r//2, rank)
            if active is not None:
                return self.put(active)
        return None

    def jump(self, table, rng):
        y = self.target(table, rng.randrange(max(table.size, self.D)))
        return self.landing(rng.randrange(self.D)) if y is None else y

    def scatter(self):
        if self.mode not in ('arrival', 'extended'):
            return [self.w]
        if self.tables is not None:
            # Swap the first edge with each possible edge via a fixed
            # involution. Reverse uses the same permutation.
            a,b = self.active[0]
            options = []
            for x,y in combinations(support(self.active),2):
                left = sorted({a,b}-{x,y})
                right = sorted({x,y}-{a,b})
                rename = dict(zip(left,right))
                rename.update(zip(right,left))
                options.append(self.put(tuple(edge(rename.get(i,i),rename.get(j,j))
                                              for i,j in self.active)))
            return options
        return [self.put(self.active[:-2]+ab)
                for ab in pairs(support(self.active), *self.active[-2:])]


def step(n, w, budget, cap, rng, priority=None, cutoff=None, extra_period=1):
    """One exact step. Input w is an identity word of sorted pairs."""
    if not w:
        return w
    if len(w) % 2 or not (2 <= budget <= len(w)) or cap < 1 or extra_period < 1:
        raise ValueError('invalid length, budget, cap or period')
    coin = rng.randrange(8)
    if coin < 4:
        return w
    if coin < 6:
        i = rng.randrange(len(w)-1)
        opts = pairs(range(n), w[i], w[i+1])
        return w[:i]+opts[rng.randrange(len(opts))]+w[i+2:]
    if extra_period > 1 and rng.randrange(extra_period):
        return w
    f = Fiber(n, w, budget, cap, priority, cutoff)
    if coin == 6:
        if f.mode not in ('cap', 'arrival'):
            return w
        table = Caps(len(f.labels), f.r//2, cap)
        return f.jump(table, rng)
    opts = f.scatter()
    return opts[rng.randrange(len(opts))]
