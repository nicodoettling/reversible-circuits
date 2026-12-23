"""Checkable positive translations from positive.pdf. Words here use execution order."""
from itertools import chain


def gate(a, b, t):
    assert len({a, b, t}) == 3
    return (min(a, b), max(a, b), t)


def wires(mask):
    return [i for i in range(mask.bit_length()) if (mask >> i) & 1]


def mc(n, ones, zeros, t):
    """XOR a literal conjunction into t. Requires two positives and a spare."""
    ones, zeros = sorted(ones), sorted(zeros)
    assert len(set(ones + zeros + [t])) == len(ones) + len(zeros) + 1
    assert len(ones) >= 2 and len(ones) + len(zeros) <= n - 2
    neg = [gate(*ones[:2], x) for x in zeros]
    controls = ones + zeros

    def ladder(c, target):
        if len(c) == 2:
            return [gate(*c, target)]
        aux = [x for x in range(n) if x not in c and x != target][:len(c)-2]
        assert len(aux) == len(c)-2
        steps = [gate(*c[:2], aux[0])]
        steps += [gate(a, b, d) for a, b, d in zip(aux, c[2:], aux[1:]+[target])]
        return steps + steps[-2::-1] + steps[1:] + steps[-2:0:-1]

    if len(controls) == 2:
        return ladder(controls, t)
    split = (len(controls)+1)//2
    j = next(x for x in range(n) if x not in controls and x != t)
    p = ladder(controls[:split], j)
    q = ladder(controls[split:]+[j], t)
    return neg + (p+q)*2 + neg[::-1]


def cycle(n, x, y, z):
    """Exactly x -> y -> z -> x."""
    assert len({x, y, z}) == 3 and min(i.bit_count() for i in (x,y,z)) >= 2
    assert max(x, y, z) < 1 << n
    diff = lambda a, b: wires(a ^ b)[0]
    points = [x,y,z]
    inside = sorted(set(chain(*(wires(u)[:2] for u in points),
                              [diff(x,y), diff(y,z), diff(z,x)])))
    outside = [i for i in range(n) if i not in inside]
    assert len(outside) >= 2
    prefix = []
    for u in points:
        chosen = set(wires(u)[:2] + [diff(u,v) for v in points if u != v])
        ones = chosen.intersection(wires(u))
        for t in outside:
            if not (u >> t) & 1:
                prefix += mc(n, ones, chosen - ones, t)
    # Map x to the all-ones word. Reduce the two differences by row operations.
    prefix += [gate(*outside[:2], t) for t in inside if not (x >> t) & 1]
    mask = sum(1 << i for i in inside)
    d, e = (x ^ y) & mask, (x ^ z) & mask

    def add(i, j):
        nonlocal d, e
        # Add deviations from ones, so x stays all ones.
        prefix.extend([gate(outside[0], i, j), gate(*outside[:2], j)])
        d ^= ((d >> i) & 1) << j
        e ^= ((e >> i) & 1) << j

    b = wires(d)[0]
    for j in wires(d)[1:]:
        add(b, j)
    c = wires(e & ~(1 << b))[0]
    for j in wires(e):
        if j != c:
            add(c, j)
    assert d == 1 << b and e == 1 << c
    p, q = [i for i in range(n) if i not in (b,c)][:2]
    first = mc(n, set(range(n)) - {b,p}, [], b)
    second = mc(n, set(range(n)) - {c,q}, [], c)
    # Executing first then second twice moves center x to z.
    return prefix + (second + first)*2 + prefix[::-1]


def flip(n, t, literals, spare):
    """3-bit edge conditioned on >=2 spectators, ignoring spare."""
    assert len(literals) == 2 and len({*literals, t, spare}) == 4
    spectators = [i for i in range(n) if i not in (*literals, t, spare)]
    word = []
    for pos, a in enumerate(spectators):
        stages = [(x, True, True) for x in spectators[pos+1:]]
        stages += [(x, True, False) for x in spectators[:pos]]
        stages += [(x, not positive, False) for x, positive in literals.items()]
        h = len(stages)//2

        def block(stages, output, multiply):
            avoid = set([a, t, spare]+[x for x, _, _ in stages])
            aux = [x for x in range(n) if x not in avoid][:len(stages)-1]
            assert len(aux) == len(stages)-1

            def sweep(live):
                source = spare if (live and multiply) else None
                work = []
                for (x, neg, inject), dest in zip(stages, aux+[output]):
                    row = []
                    if source is not None:
                        row.append(gate(x, source, dest))
                        if neg:
                            row.append(gate(a, source, dest))
                    if live and not multiply and inject:
                        row.append(gate(a, x, dest))
                    if dest == output:
                        return work + row + work[::-1]
                    work += row
                    source = dest

            return sweep(True) + sweep(False)

        u = block(stages[:h], spare, False)
        v = block(stages[h:], t, True)
        word += block(stages[h:], t, False) + (u+v)*2
    return word


def run(x, word):
    for a, b, t in word:
        x ^= ((x >> a) & (x >> b) & 1) << t
    return x


def parity_swaps(p):
    """Execution-order transpositions of a sparse permutation."""
    assert set(p) == set(p.values())
    done, out = set(), []
    for i in sorted(p):
        if i not in done:
            done.add(i)
            j = p[i]
            while i != j:
                out.append((i, j))
                done.add(j)
                j = p[j]
    return out


def sparse(n, p):
    s = parity_swaps(p)
    assert len(s) % 2 == 0
    assert all(x.bit_count() >= 2 for x in p if p[x] != x)
    result = []
    for (a,b), (c,d) in zip(s[::2], s[1::2]):
        common = set((a,b)).intersection((c,d))
        if not common:
            # (a,b), (b,c), (b,c), (c,d)
            result += cycle(n, a, c, b) + cycle(n, b, d, c)
        elif len(common) == 1:
            t, = common
            x, = set((a,b)) - common
            y, = set((c,d)) - common
            result += cycle(n, t, x, y)
    return result


def correction(n, z):
    lows = [0] + [1 << i for i in range(n)]
    assert len(set(z)) == len(z) == len(lows)
    p = dict(zip(z, lows))
    missing = sorted(set(lows) - set(z))
    p.update(zip(missing, sorted(set(z) - set(lows))))
    if len(parity_swaps(p)) % 2:
        x, y = [t for t in range(len(p)+2) if t not in p][:2]
        p[x], p[y] = y, x
    return {i:j for i,j in p.items() if i != j}


def edge(n, t, literals, spare, z):
    """Return positive implementation of C_(g z) g C_z^-1 for one cube edge."""
    def g(x):
        return x ^ (int(all((x >> i) & 1 == b for i,b in literals.items())) << t)

    raw = flip(n, t, literals, spare)
    start = correction(n, z)
    inverse = {v:k for k,v in start.items()}
    w = list(map(g, z))
    end = correction(n, w)
    support = set(end).union(map(g, start))
    four = [t, *literals, spare]
    for bits in range(16):
        x = sum(((bits >> j) & 1) << k for j,k in enumerate(four))
        support.add(x)
        support.update(x | (1 << k) for k in range(n) if k not in four)
    diff = {}
    for u in support:
        v = run(u, raw[::-1])
        v = g(inverse.get(v, v))
        diff[u] = end.get(v, v)
    return raw + sparse(n, diff), w
