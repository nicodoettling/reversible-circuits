"""Small exact checks of lazy instructions, level crossings and physical splices."""
import itertools as it
import json
import platform
import math
import random
from collections import Counter
from functools import lru_cache
from pathlib import Path
from check_supply import product, edges, left, right


def mul(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def apply(p, e):
    if e is None:
        return p
    a, b = e
    q = list(p)
    q[a], q[b] = q[b], q[a]
    return tuple(q)


def instruction(p, s):
    i, j = s
    u = p.index(i)
    gate = None if u == j else tuple(sorted((u, j)))
    return apply(p, gate), gate


def length(p):
    seen = set()
    count = len(p)
    for i in p:
        if i not in seen:
            count -= 1
            while i not in seen:
                seen.add(i)
                i = p[i]
    return count


def literal(n):
    states = list(it.permutations(range(n)))
    cases = 0
    for s in it.product(range(n), repeat=2):
        image = {p: instruction(p, s) for p in states}
        for p in states:
            u, a = image[p]
            for q in states:
                v, b = image[q]
                assert length(mul(inv(u), v))+abs(bool(a)-bool(b)) <= length(mul(inv(p), q))
                bad = {i for i in range(n) if p[i] != q[i]}
                j = s[1]
                if a and j in bad:
                    bad.add(p.index(s[0]))
                bad.discard(j)
                assert {i for i in range(n) if u[i] != v[i]} <= bad
                cases += 1
    return cases


def free_sets(n):
    """Enumerate all sets of decks obtainable by freezing partial assignments."""
    decks = list(it.permutations(range(n)))
    cases = 0
    for s in range(2, n+1):
        for fixed_positions in it.combinations(range(n), n-s):
            pools = {}
            for p in decks:
                key = tuple(p[i] for i in fixed_positions)
                pools.setdefault(key, []).append(p)
            for fixed_labels, pool in pools.items():
                drops = 0
                for i, j in it.product(range(n), repeat=2):
                    out = {instruction(p, (i, j))[0] for p in pool}
                    drop = i not in fixed_labels and j not in fixed_positions
                    drops += drop
                    assert len(out) == math.factorial(s-int(drop))
                    fixed = [h for h in range(n) if len({p[h] for p in out}) == 1]
                    assert len(fixed) == (n if len(out)==1 else n-s+int(drop))
                    cases += 1
                assert drops == s*s
    return cases


def trajectory(code, g, root):
    """Code in original order. Root cut after an unchanged common anchor."""
    n = len(g)
    p = tuple(range(n))
    for j in (*range(root, len(code)), *range(root)):
        if j == 0:
            p = mul(p, inv(g))
        p, _ = instruction(p, code[j])
    pivot = p
    gates = [None]*len(code)
    for j in (*range(root, len(code)), *range(root)):
        if j == 0:
            p = mul(p, inv(g))
        p, gates[j] = instruction(p, code[j])
    assert p == pivot
    assert product(n, filter(bool, gates)) == g
    return pivot, tuple(gates)


def twist(g, e):
    if not e:
        return None
    h = inv(g)
    return tuple(sorted(h[i] for i in e))


def rotated(gates, g, root):
    return gates[root:]+tuple(twist(g, e) for e in gates[:root])


@lru_cache(None)
def connector(g, r):
    # Cut cycles directly, keeping the spelling order explicit.
    z = g
    word = []
    for i in range(len(g)):
        if z[i] != i:
            a = tuple(sorted((i, z.index(i))))
            z = apply(z, a)
            word.append(a)
    assert r >= len(word) and (r-len(word)) % 2 == 0
    result = tuple(reversed(word))+((0, 1),)*(r-len(word))
    assert product(len(g), result) == g
    return result


def rotate_square(gates, g, root):
    w = tuple(filter(bool, gates))
    j = sum(map(bool, gates[:root]))
    sq = ((0, 1),)*2
    z = sq+w
    for b in range(j):
        z = right(z, b+1, b+2)
        z = right(z, b, b+1)
    assert z == w[:j]+sq+w[j:]
    for _ in range(j):
        # Forward Hurwitz carries the first to the end, conjugating it.
        for b in range(len(z)-1):
            z = left(z, b+1, b)
    assert z == sq+tuple(filter(bool, rotated(gates, g, root)))


def link(g, root, code1, code2, counts, density=None):
    if len(code1) < len(code2):
        code1, code2 = code2, code1
    n = len(g)
    assert len(code1)-len(code2) <= 1
    assert sum(a != b for a, b in zip(code1, code2)) <= 1
    p, a = trajectory(code1, g, root)
    q, b = trajectory(code2, g, root)
    assert p == q
    l = sum(map(bool, a))
    assert l == sum(map(bool, b))
    if counts['rotations'] < 500:
        rotate_square(a, g, root)
        rotate_square(b, g, root)
        counts['rotations'] += 2
    a = rotated(a, g, root)
    b = rotated(b+(None,)*(len(a)-len(b)), g, root)
    if len(code1) != len(code2) and code1[:-1] != code2:
        counts['double_edit'] += 1
    old = tuple(filter(bool, a))
    new = tuple(filter(bool, b))
    i = j = 0
    for t in range(len(a)+1):
        r = 2+i-j
        assert 0 <= r <= 4
        counts['connector_'+str(r)] += 1
        z = new[:j]+connector(mul(inv(q), p), r)+old[i:]
        assert len(z) == l+2 and product(n, z) == g
        if density is not None:
            density[t, z] += 1
        if t:
            end = j+r
            assert end == last_end
            assert z[:last_j] == prev[:last_j] and z[end:] == prev[end:]
            assert end-last_j <= 5
            assert product(n, prev[last_j:end]) == product(n, z[last_j:end])
        if t < len(a):
            last_end = j+r+int(bool(a[t]))
            last_j, prev = j, z
            p, q = apply(p, a[t]), apply(q, b[t])
            i += int(bool(a[t]))
            j += int(bool(b[t]))
    assert p == q and i == j == l
    counts['links'] += 1


def exhaustive():
    # S3, conditioned only by selecting events from the FULL uniform
    # product. Two instruction anchor slots, two other slots, one resampled.
    n = 3
    states = list(it.permutations(range(n)))
    alphabet = list(it.product(range(n), repeat=2))
    counts = Counter()
    ratios = []
    for g in states:
        density = Counter()
        for u, v in it.product(alphabet, repeat=2):
            if len({instruction(instruction(p, u)[0], v)[0] for p in states}) != 1:
                continue
            for a, b, c in it.product(alphabet, repeat=3):
                x = (u, v, a, b)
                y = (u, v, c, b)
                f = [sum(map(bool, trajectory(x[:i], g, 2)[1])) for i in (3, 4)]
                h = [sum(map(bool, trajectory(y[:i], g, 2)[1])) for i in (3, 4)]
                assert f[1]-f[0] in (0, 2) and h[1]-h[0] in (0, 2)
                assert all(abs(i-j) <= 2 for i, j in zip(f, h))
                if f[-1] == h[-1]:
                    link(g, 2, x, y, counts, density)
                if f[0] == h[1] and h[0] < f[0]:
                    link(g, 2, x[:3], y, counts)
        # Fixed length and cut. Split by connector length for the sharper
        # test using the deterministic two-slot starting/ending connector.
        for (t, z), mass in density.items():
            r = 2 if t in (0, 4) else 4
            numerator = mass * 3**max(0, len(z)-r)
            denominator = 6 * len(alphabet)**5
            assert numerator <= denominator
            ratios.append(numerator/denominator)
    return dict(counts=dict(counts), codes_per_endpoint=len(alphabet)**5,
                splice_cells=len(ratios), max_bound_ratio=max(ratios))


def run(seed):
    rng = random.Random(seed)
    counts = Counter()
    for _ in range(600):
        n = rng.randrange(3, 8)
        g = list(range(n))
        rng.shuffle(g)
        g = tuple(g)
        const = list(it.permutations(range(n))) if n <= 4 else []
        # An anchor ending with a complete placement sweep is constant.
        root = rng.choice((n, 2*n))
        draw = lambda: (rng.randrange(n), rng.randrange(n))
        code = [draw() for _ in range(2*n+40)]
        order = list(range(n))
        rng.shuffle(order)
        labels = list(range(n))
        rng.shuffle(labels)
        code[root-n:root] = zip(labels, order)
        if const:
            for s in code[root-n:root]:
                const = [instruction(p, s)[0] for p in const]
            assert len(set(const)) == 1
        j = rng.choice([i for i in range(2*n+6) if not root-n <= i < root])
        other = code.copy()
        other[j] = draw()
        l = 2*n+6+length(g)%2
        xs = []
        for string in (code, other):
            hits = []
            prev = -1
            for t in range(2*n, len(code)+1):
                f = sum(map(bool, trajectory(tuple(string[:t]), g, root)[1]))
                if prev >= 0:
                    assert f-prev in (0, 2)
                prev = f
                if f == l:
                    hits.append(t)
                if f > l:
                    break
            assert hits and hits == list(range(hits[0], hits[-1]+1))
            xs.append((hits, string))
        (a, x), (b, y) = sorted(xs, key=lambda pair: pair[0][0])
        assert a[-1] >= b[0]-1
        if len(a) > 1:
            counts['ties'] += 1
        if a[0] != b[0]:
            counts['shifted'] += 1
        counts['max_shift'] = max(counts['max_shift'], b[0]-a[0])
        for t in range(a[0], max(a[-1], b[0]-1)):
            link(g, root, tuple(x[:t]), tuple(x[:t+1]), counts)
        link(g, root, tuple(x[:max(a[0], b[0]-1)]), tuple(y[:b[0]]), counts)
    return dict(seed=seed, **counts)


def boundaries():
    rows = []
    for n, m in [(2, 0), (2, 2), (2, 4), (3, 1), (3, 2), (3, 4), (4, 4), (4, 6)]:
        e = tuple(range(n))
        words = [w for w in it.product(edges(n), repeat=m) if product(n, w) == e]
        for w in words:
            for t in range(m):
                assert product(n, w[t:]+w[:t]) == e
        rows.append([n, m, len(words)])
    assert [r[-1] for r in rows] == [1, 1, 1, 0, 3, 27, 120, 3936]
    return rows


if __name__ == '__main__':
    data = dict(free_assignment_cases={n: free_sets(n) for n in range(2, 7)},
                python=platform.python_version(), boundaries=boundaries(),
                literal={n: literal(n) for n in (2, 3, 4, 5)},
                exhaustive=exhaustive(), routes=[run(s) for s in (71, 991, 1543)])
    print(json.dumps(data, sort_keys=True))
    Path(__file__).with_name('clock.json').write_text(json.dumps(data, indent=2)+'\n')
