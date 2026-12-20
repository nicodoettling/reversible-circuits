"""Small certificate tools. Words act rightmost first. Only positive Toffolis."""
from collections import defaultdict, deque
from functools import lru_cache
from itertools import combinations


def T(x, y, z):
    """x,y control the target z."""
    assert len({x,y,z}) == 3
    return (min(x,y), max(x,y), z)


def inv(w):
    return w[::-1]


def bracket(a,b):
    return a+b+inv(a)+inv(b)


def apply(w, x):
    for a,b,c in reversed(w):
        if (x >> a) & (x >> b) & 1:
            x ^= 1 << c
    return x


@lru_cache(None)
def same(p, q):
    """Check all assignments on the actual union of active wires."""
    active = sorted({i for g in p+q for i in g})
    indices = {x:i for i,x in enumerate(active)}
    def small(w):
        return tuple(tuple(indices[i] for i in g) for g in w)
    a, b = small(p), small(q)
    return all(apply(a,x) == apply(b,x) for x in range(1 << len(active)))


def alphabet(n):
    return tuple(T(x,y,z) for x,y in combinations(range(n),2)
                 for z in range(n) if z != x and z != y)


def relay(x, i, j, k):
    return (T(x,i,j), T(x,j,k))*2


def expansion(g, n):
    x,i,k = g
    j = next(r for r in range(n) if r not in g)
    return relay(x,i,j,k)


def pentagon_graph(n):
    """Bipartite edges are witnessed by five-gate identities."""
    graph = defaultdict(dict)
    for x in range(n):
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if len({x,i,j,k}) < 4:
                        continue
                    w = relay(x,i,j,k)+(T(x,i,k),)
                    assert same(w, ())
                    for t in range(5):
                        u = w[t:] + w[:t]
                        a,b = (0,u[0]),(1,u[-1])
                        graph[a][b] = graph[b][a] = u
    return graph


def bfs(graph, start):
    parents = {start:None}
    depths = {start:0}
    queue = deque([start])
    while queue:
        v = queue.popleft()
        for u in graph[v]:
            if u not in parents:
                parents[u] = v
                depths[u] = depths[v]+1
                queue.append(u)
    return parents, depths


def pentagon_path(graph, a, b):
    """Consecutive identity words share their first or last symbol."""
    assert len(a) == len(b) == 5 and same(a,()) and same(b,())
    u, v = (0,a[0]),(0,b[0])
    parents, _ = bfs(graph,u)
    path = [b]
    while u != v:
        path.append(graph[v][parents[v]])
        v = parents[v]
    return [a]+path[::-1]


class Tape:
    """Replay only contiguous changes of at most four literal gates."""
    def __init__(self, n, word):
        self.n, self.word, self.steps = n, word, []
        self.graph = pentagon_graph(n)

    def put(self, i, w):
        k = len(w)
        assert k <= 4 and 0 <= i <= len(self.word)-k
        assert same(self.word[i:i+k], w)
        if self.word[i:i+k] != w:
            self.steps.append((i,self.word[i:i+k],w))
            self.word = self.word[:i]+w+self.word[i+k:]

    def five(self, i, w):
        path = pentagon_path(self.graph,self.word[i:i+5],w)
        for a,b in zip(path,path[1:]):
            if a[0] == b[0]:
                self.put(i+1,b[1:])
            else:
                assert a[-1] == b[-1]
                self.put(i,b[:-1])

    def slide_five_left(self, i):
        """Move the marked length-five identity at i across its left neighbor."""
        g = self.word[i-1]
        self.five(i, expansion(g,self.n)+(g,))
        assert same(self.word[i-1:i+4],()) and self.word[i+4] == g

    def contract(self, i, j):
        """Replace a four-gate relay at i by its value, using a square at j."""
        assert j >= i+4 and self.word[j] == self.word[j+1]
        for p in range(j-1,i+3,-1):
            self.put(p, self.word[p+1:p+3]+(self.word[p],))
        a,b = self.word[i:i+2]
        x = next(iter(set(a[:2]) & set(b[:2])))
        src = next(iter(set(a[:2])-{x}))
        g = T(x,src,b[2])
        assert self.word[i:i+4] == (a,b)*2 and same((a,b)*2,(g,))
        self.put(i+4,(g,g))
        for p in range(i+3,i-1,-1):
            self.put(p,(g,g,self.word[p]))
        assert self.word[i] == g and same(self.word[i+1:i+6],())
        # Undo slides of a five-word by applying the reflected path.
        for p in range(i+1,j-2):
            h = self.word[p+5]
            self.five(p,(h,)+expansion(h,self.n))
            assert self.word[p] == h and same(self.word[p+1:p+6],())

    def erase_two_fives(self, i, filler):
        """Turn two five-word buffers into five squares."""
        w = self.word[i:i+5]
        self.five(i+5, inv(w))
        for t in range(5):
            p = i+4-t
            assert self.word[p] == self.word[p+1]
            self.put(p,(filler,filler))
            for j in range(p, i+8-2*t):
                self.put(j,(self.word[j+2],filler,filler))
        assert self.word[i:i+10] == (filler,)*10


def path_word(labels, path):
    """Balanced product of linear forms. Each form lists XOR summands."""
    assert len(path) == len(labels)+1 and labels
    if len(labels) == 1:
        return tuple(T(x,path[0],path[1]) for x in labels[0])
    r = len(labels)//2
    return bracket(path_word(labels[:r],path[:r+1]),
                   path_word(labels[r:],path[r:]))


def lift(A, work, output, selector, second, i, j, k, scratch, prefix=()):
    """One guarded Boolean output. Work starts at zero only on the active slice."""
    labels = ((selector,), (second,)) + tuple((selector,x) for x in work) + prefix
    path = (i,) + tuple(scratch[:len(labels)-1]) + (j,)
    u = path_word(labels,path)
    v = inv(A) + (T(output,j,k),) + A
    return bracket(u,v)


def hybrid_path(A, B, guards, leaves, evaluator, prefix=()):
    """Macro-level illustrative bridge, yielding circuit states lazily.

    guards(prefix) gives the common selector word. evaluator(A) returns V_A.
    leaves(prefix) gives the common minterm effect. This is a semantic check
    of the recursion. It does NOT turn a macro into a physical local edge.
    """
    u = guards(prefix)
    yield bracket(u,evaluator(A))
    if len(prefix) == leaves[0]:
        yield leaves[1](prefix)
    else:
        l,r = prefix+(0,),prefix+(1,)
        x,y = guards(l),guards(r)
        yield bracket(x+y,evaluator(A))
        for w in hybrid_path(A,B,guards,leaves,evaluator,r):
            yield x + w + inv(x) + bracket(x,evaluator(A))
        for w in hybrid_path(A,B,guards,leaves,evaluator,l):
            yield x + bracket(y,evaluator(B)) + inv(x) + w
        yield bracket(x+y,evaluator(B))
    yield bracket(u,evaluator(B))
