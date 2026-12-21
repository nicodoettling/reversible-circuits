"""Forward identities for the Q226 overlay. Exhaustive, no random draws."""

from itertools import combinations, product
import json

from check_all_arcs_cut import family, inv, mul, table


def cross(a, b):
    return b, mul(inv(b), mul(a, b))


def scan():
    p, d, n = 1, 2, 9
    gates = family(p, d)
    m, count = len(gates), d*d
    eye = tuple(range(1 << n))
    t = tuple((x & ~7) | (1, 0, 2, 4, 3, 5, 6, 7)[x & 7] for x in eye)
    j = [table(n, [g]) for g in gates]
    line = j[::-1] + [t] + j + j[::-1] + [t] + j
    pairs = changed = 0
    for i, (a, b) in enumerate(zip(line, line[1:])):
        for x, y in product((eye, a), (eye, b)):
            for u, v in (cross(x, y), cross(y, x)[::-1]):
                pairs += 1
                assert mul(x, y) == mul(u, v)
                if u in (eye, a) and v in (eye, b) and (u, v) != (x, y):
                    assert i == 2*m and (u, v) == (y, x)
                    changed += 1
    assert changed == 4
    # In the right-hand orientation, check both possible entries
    # crossing every possible permitted payload on the way.
    commuting = 0
    for e, h in product(j[-count:], j+[eye]):
        for x in (eye, e):
            assert cross(x, h) == (h, x)
            assert cross(h, x) == (x, h)
            commuting += 2

    def fill(mask):
        z = eye
        for bit, gate in enumerate(j):
            if (mask >> bit) & 1:
                z = mul(z, gate)
        return z

    tables = [fill(mask) for mask in range(1 << m)]
    trials = direct = after = edits = 0
    for selected in (5, (1 << (m-count))-1):
        assert tables[selected] == eye
        for triples in product((0, 3, 5, 6), repeat=count):
            masks = [0, 0, selected, selected]
            for i, triple in enumerate(triples):
                for b in range(3):
                    masks[b] |= ((triple >> b) & 1) << (m-count+i)

            def valid(right):
                a, b, c, e = (tables[x] for x in masks)
                left = mul(inv(a), eye if right else t)
                middle = mul(b, inv(c))
                end = mul(t if right else eye, e)
                return mul(left, mul(middle, end)) == t

            assert valid(True)
            trials += 1
            direct += valid(False)
            for i, triple in enumerate(triples):
                if triple & 1:
                    b = 1 if not triple & 2 else 2
                    bit = 1 << (m-count+i)
                    assert not masks[b] & bit
                    masks[0] ^= bit
                    masks[b] ^= bit
                    edits += 1
                    assert valid(True)
            after += valid(False)
    assert direct * 2**count == trials == after
    return dict(p=p, d=d, adjacent_cases=pairs, legal_changes=changed,
                commuting=commuting, lines=trials, immediate=direct,
                after_targeting=after, exchanges=edits)


def core():
    j = family(1, 1)[:-1]
    n = 5
    words = range(32)
    eye = tuple(range(1 << n))
    t = tuple((x & ~7) | (1, 0, 2, 4, 3, 5, 6, 7)[x & 7] for x in eye)
    vals = [table(n, [g for i, g in enumerate(j) if u >> i & 1])
            for u in words]
    vertices = set()
    for e in (0, 1):
        half = {}
        for a, b in product(words, repeat=2):
            v = mul(inv(vals[a]), mul(t if e else eye, vals[b]))
            half.setdefault(v, []).append(a | (b << 5))
        for c, d in product(words, repeat=2):
            w = mul(inv(vals[c]), mul(eye if e else t, vals[d]))
            for ab in half.get(mul(t, inv(w)), []):
                vertices.add(ab | (c << 10) | (d << 15)
                             | (e << 20) | ((1-e) << 21))

    def start(u):
        return (u << 10) | (u << 15) | (1 << 21)

    flips = [(1 << a) | (1 << b) for a, b in combinations(range(22), 2)]
    source = start(5)
    assert source in vertices
    dist = {source: 0}
    frontier = [source]
    edges = transfers = 0
    for x in frontier:
        for delta in flips:
            y = x ^ delta
            if y not in vertices:
                continue
            edges += 1
            transfers += delta == (3 << 20)
            if y not in dist:
                frontier.append(y)
                dist[y] = dist[x]+1
    assert dist[start(31)] <= 5
    return dict(all_vertices=len(vertices), component=len(dist),
                edges=edges//2, center_edges=transfers//2,
                eccentricity=max(dist.values()), distance=dist[start(31)])


def transport():
    def embed(e, label):
        order = (3 if e else 0, 1, 2)
        return sum(((label >> i) & 1) << pos for i, pos in enumerate(order))

    def exchange(x, a, b):
        if ((x >> a) ^ (x >> b)) & 1:
            return x ^ (1 << a) ^ (1 << b)
        return x

    labels = (0, 3, 5, 6)
    checks = 0
    for e, v in product((0, 1), labels):
        out = 3 if e else 0
        x = embed(e, v)
        targets = {x ^ (1 << a) ^ (1 << b)
                   for a, b in combinations((out, 1, 2), 2)}
        assert targets == {embed(e, y) for y in labels if y != v}
        partner = None
        if v & 1:
            partner = 1 if not v & 2 else 2
            x = exchange(x, out, partner)
        assert x in (0, 6)
        for end in (0, 1):
            y = x if not partner else exchange(x, 3 if end else 0, partner)
            assert y == embed(end, v)
            checks += 1
    return dict(restorations=checks)


if __name__ == "__main__":
    print(json.dumps(dict(scan=scan(), core=core(), transport=transport()), indent=2))
