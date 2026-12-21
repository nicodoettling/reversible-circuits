"""Forward algebraic checks for Q222. No randomness or crypto premises."""

from collections import deque
import json

from product_closure import Limit, ProductGrammar, compose


def elementary(n, target, controls=0):
    return tuple(x ^ target if x & controls == controls else x for x in range(1 << n))


def marker(n, j, left):
    t = (1, 0, 2, 4, 3, 5, 6, 7)
    return tuple((x & ~7) | t[x & 7] if (x >> 3 < j) == left else x
                 for x in range(1 << n))


def stack(first, m):
    node = first + m
    for i in range(1, m + 1):
        node = (first + m - i, node, first + m + i)
    return node


def instance(n, gates):
    m = len(gates)
    count = 1 << (n - 3)
    mid = 2*m + 1
    tree = (stack(0, m), stack(mid, m))
    slots = [(tuple(range(1 << n)), g) for g in gates]
    alphabet = []
    rules = []
    for side in (0, 1):
        alphabet.extend(reversed(slots))
        center = side*mid + m
        alphabet.append([marker(n, j, side == 0) for j in range(count+1)])
        alphabet.extend(slots)
        for k in range(1, m+1):
            # Turns mirrored pairs on/off only with this center dormant.
            edit = {center-k: {0: 1, 1: 0}, center+k: {0: 1, 1: 0},
                    center: {side*count: side*count}}
            rules.append((edit, ()))
    for j in range(count):
        for a, b in ((j, j+1), (j+1, j)):
            rules.append(({m: {a: b}, m+mid: {a: b}}, ()))

    def start(mask):
        bits = tuple((mask >> i) & 1 for i in range(m))
        return (0,)*mid + bits[::-1] + (0,) + bits

    return tree, alphabet, rules, start


def value(alphabet, w):
    return compose([a[token] for a, token in zip(alphabet, w)])


def bfs(alphabet, start, rules):
    reached = {start}
    q = deque(reached)
    base = value(alphabet, start)
    while q:
        w = q.popleft()
        for edit, guards in rules:
            assert not guards
            if any(w[k] not in d for k, d in edit.items()):
                continue
            v = list(w)
            for k, d in edit.items():
                v[k] = d[w[k]]
            v = tuple(v)
            if v not in reached and value(alphabet, v) == base:
                reached.add(v)
                q.append(v)
    return reached


def accepts(grammar, w):
    keys = []
    for i, children in enumerate(grammar.children):
        if children:
            record = tuple(keys[j] for j in children)
            key = compose(record)
        else:
            p = grammar.positions[i]
            key = grammar.alphabet[p][w[p]]
            record = (w[p],)
        if record not in grammar.tables[i].get(key, ()):
            return False
        keys.append(key)
    return True


def test(n, gates):
    tree, alphabet, rules, start = instance(n, gates)
    m = len(gates)
    maximum = largest = extra = repeats = checks = 0
    known = {}
    for mask in range(1 << m):
        w = start(mask)
        grammar = ProductGrammar(tree, alphabet, w, cap=2**(2*m+n))
        grammar.saturate(rules)
        width = max(map(len, grammar.tables))
        maximum = max(width, maximum)
        size, least = grammar.sizes()
        assert value(alphabet, least) == grammar.action
        largest = max(largest, size)
        reached = bfs(alphabet, w, rules)
        assert all(accepts(grammar, u) for u in reached)
        checks += len(reached)
        assert size >= len(reached)
        extra += size - len(reached)
        # Equality of full J is sufficient, not merely equality of its
        # conjugate of T: the sweep uses individual rows.
        key = value(alphabet[-m:], w[-m:])
        if key in known:
            repeats += 1
            prev, old = known[key]
            assert prev in reached and old == grammar.tables
        known[key] = (w, grammar.tables)
        if mask == 0:
            reverse = ProductGrammar(tree, alphabet, w, cap=width)
            reverse.saturate(list(reversed(rules)))
            assert reverse.tables == grammar.tables
            if width > 1:
                try:
                    ProductGrammar(tree, alphabet, w, cap=width-1).saturate(rules)
                except Limit:
                    pass
                else:
                    raise AssertionError("cap did not trigger")
    return dict(n=n, slots=m, roots=2**m, repeated_actions=repeats,
                checked_reachable=checks, max_width=maximum,
                largest_grammar_language=largest, extra_words=extra)


def dormant(n, m):
    # Exponentially many different partial products in a linear scan;
    # every nested parent has just one product in this grammar.
    first = [elementary(n, 1 << i) for i in range(n)]
    gates = (first + [elementary(n, 1, 2), elementary(n, 2, 1)])*(m//(n+2)+1)
    tree, alphabet, rules, start = instance(n, gates[:m])
    g = ProductGrammar(tree, alphabet, start(0), cap=2)
    g.saturate(rules[:m])
    count, least = g.sizes()
    assert count == 2**m and least == start(0)
    assert all(len(table) == 1 for i, table in enumerate(g.tables) if g.children[i])
    return dict(n=n, slots=m, dormant_words=count, max_internal_width=1)


if __name__ == "__main__":
    runs = []
    for n in (4, 5):
        x, y = elementary(n, 1), elementary(n, 2)
        c, z = elementary(n, 2, 1), elementary(n, 8, 1)
        for gates in ((x, x), (x, y, c), (x, c, x, c, y), (x, z, z, x)):
            runs.append(test(n, gates))
    print(json.dumps({"sweeps": runs, "dormant": dormant(4, 80)}, indent=2))
