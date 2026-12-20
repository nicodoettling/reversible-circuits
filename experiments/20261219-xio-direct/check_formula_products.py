"""Q130: separator compression on explicitly wired formula graphs."""

from collections import Counter, defaultdict
from itertools import product
import json


def build(node):
    # Weights are parallel truth-table bits. Each node creates a bag.
    gate, *children = node
    below = [build(child) for child in children]
    i = len(bags)
    s, t = 2*i, 2*i+1
    bags[i] = {s, t}
    for child in below:
        adj[i].add(child)
        adj[child].add(i)
        bags[i].update((2*child, 2*child+1))

    def wire(u, v, weight=ones):
        edges[i].append((u, v, weight))

    if not children:
        wire(s, t, inputs[gate])
        y = inputs[gate]
    elif gate == "not":
        a, = [2*j for j in below]
        wire(s, a)
        wire(a+1, t)
        wire(s, t)
        y = ones ^ values[a//2]
    elif gate == "mux":
        u, a, b = [2*j for j in below]
        wire(s, u)
        wire(u+1, a)
        wire(u+1, b)
        wire(s, b)
        wire(a+1, t)
        wire(b+1, t)
        z, x, v = [values[j] for j in below]
        y = (z & x) ^ ((ones ^ z) & v)
    else:
        a, b = [2*j for j in below]
        wire(s, a)
        wire(b+1, t)
        x, v = [values[j] for j in below]
        if gate == "and":
            wire(a+1, b)
            y = x & v
        else:
            wire(a+1, t)
            wire(s, b)
            y = x ^ v
    values[i] = y
    return i


def parity(arcs, s, t):
    outgoing = defaultdict(list)
    for u, v, w in arcs:
        outgoing[u].append((v, w))
    memo = {t: ones}

    def visit(i):
        if i not in memo:
            y = 0
            for j, a in outgoing[i]:
                y ^= a & visit(j)
            memo[i] = y
        return memo[i]
    return visit(s)


def grouped(nodes, table, s, t, k):
    answer = parity([e for i in nodes for e in table[i]], s, t)
    if len(nodes) <= k:
        return answer
    root = min(nodes)
    marked = set()

    def mark(i, parent):
        total = 1+sum(mark(j, i) for j in (adj[i] & nodes)-{parent})
        if k*total > len(nodes):
            marked.add(i)
            return 0
        return total

    mark(root, None)
    assert 0 < len(marked) < k
    live = nodes.copy()
    while True:
        leaves = {i for i in live-marked if len(adj[i] & live) <= 1}
        if not leaves:
            break
        live -= leaves
    branches = {i for i in live if len(adj[i] & live) >= 3}
    stats["added_marks"] += len(branches-marked)
    marked |= branches
    boundary = {s, t}.union(*(bags[i] for i in marked))
    arcs = [e for i in marked for e in table[i]]
    remaining = nodes-marked
    while remaining:
        part = set()
        queue = {min(remaining)}
        while queue:
            i = queue.pop()
            part.add(i)
            queue |= adj[i] & (remaining-part)
        remaining -= part
        assert k*len(part) <= len(nodes)
        assert len(set.union(*(adj[i] for i in part)) & marked) <= 2
        ends = boundary & set.union(*(bags[i] for i in part))
        assert len(ends) <= 18
        for a, b in product(ends, repeat=2):
            if a == b:
                continue
            banned = boundary-{a, b}
            sub = {i: [e for e in table[i] if not banned.intersection(e[:2])]
                   for i in part}
            if not any(u == a for row in sub.values() for u, v, w in row):
                continue
            if not any(v == b for row in sub.values() for u, v, w in row):
                continue
            z = grouped(part, sub, a, b, k)
            if z:
                arcs.append((a, b, z))
    assert answer == parity(arcs, s, t)
    stats["compressed_graphs"] += 1
    return answer


def balanced(h, i=0):
    if not h:
        return (i % 4,)
    return (("and", "xor", "mux")[h % 3],
            *(balanced(h-1, i+j) for j in range(3 if h % 3 == 2 else 2)))


ones = (1 << 16)-1
inputs = [sum(((x >> i) & 1) << x for x in range(16)) for i in range(4)]
stats = Counter()
for h in range(2, 7):
    line = (0,)
    for i in range(7*h):
        line = ("mux", (i % 4,), ("not", line), ((i+1) % 4,))
    for tree in (balanced(h), line, ("xor", line, balanced(h))):
        adj = defaultdict(set)
        bags, edges, values = {}, defaultdict(list), {}
        j = build(tree)
        for k in (3, 5, 9):
            assert grouped(set(bags), edges, 2*j, 2*j+1, k) == values[j]
            stats["root_graphs"] += 1
            stats["input_checks"] += 16
assert stats["added_marks"] > 0
print(json.dumps(stats, indent=2, sort_keys=True))
