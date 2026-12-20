"""Q108 and Q109 small deterministic checks. Only finite permutation operations."""

from collections import Counter, deque
from itertools import product
import json


def perm(n, *cycles):
    p = list(range(n))
    for cycle in cycles:
        for i, j in zip(cycle, cycle[1:] + cycle[:1]):
            p[i] = j
    return tuple(p)


def inv(f):
    out = list(f)
    for i, j in enumerate(f):
        out[j] = i
    return tuple(out)


def mul(p, q):
    return tuple(p[i] for i in q)


def comm(p, q):
    return mul(mul(p, q), mul(inv(p), inv(q)))


def probe(v, selected, s):
    def row(*labels):
        return perm(len(v), *(tuple(s*i+k for k in labels) for i in selected))
    q = comm(mul(mul(v, row(0, 1, 2)), v), row(0, 3, 4))
    return mul(row(3, 0, 4), inv(comm(q, row(3, 4, 5))))


def probe_check(counts):
    s = 16
    for flags in product((False, True), repeat=6):
        v = perm(s*2, *((i, s+i) for i, on in enumerate(flags) if on))
        assert probe(v, [0], s) == (perm(2*s, (3, 0, 4)) if flags[0] else perm(2*s))
        counts["clean_row_patterns"] += 1
    # Give a defective edge just one endpoint pair in each trial.
    n = s*8
    for mask in range(1, 64):
        v = perm(n, *((s*j+i, s*(j+1)+i)
                      for j in range(0, 8, 2) for i in range(6) if mask >> i & 1))
        expected = perm(n, *((s*j+3, s*j, s*j+4) for j in range(8))) if mask & 1 else perm(n)
        for t in range(4):
            q = probe(v, [2*t, 2*t+1], s)
            for j in range(8):
                if j//2 != t:
                    q = mul(probe(v, [j], s), q)
            for _ in range(8):
                q = mul(q, q)
            for x, y in enumerate(q):
                assert x//(2*s) == y//(2*s)
                assert x//(2*s) == t or expected[x] == y
                assert x % s < 6 or y == x
                if x != y:
                    k, z = 1, y
                    while z != x:
                        k += 1
                        z = q[z]
                    assert k % 2 == 1
            counts["faulty_restrictions"] += int(q != expected)
            counts["powered_trials"] += 1


def word_inverse(w):
    return tuple(-j for j in reversed(w))


def evaluate(gs, word):
    p = perm(len(gs[0]))
    for j in word:
        g = gs[abs(j)-1]
        p = mul(p, g if j > 0 else inv(g))
    return p


def separate(gs, hs, target):
    # Enumerate a subgroup of a pair of finite permutation groups.
    e, f = perm(len(gs[0])), perm(len(hs[0]))
    queue = deque([(e, f, ())])
    seen = {(e, f)}
    while queue:
        a, b, w = queue.popleft()
        if (a, b) == (target, f):
            return w
        for j, (g, h) in enumerate(zip(gs, hs), 1):
            pair = mul(a, g), mul(b, h)
            if pair not in seen:
                queue.append((*pair, w+(j,)))
                seen.add(pair)
    return None


def word_check(counts):
    # Small simple group A5. The general proof is used at m>=8.
    a = perm(5, (0, 1, 2))
    b = perm(5, (0, 3, 4))
    ident = perm(5)
    targets = [(a, b, a), (a, b, b), (a, a, b)]
    rejects = [(a, ident, ident), (a, a, a), (a, inv(a), a),
               (perm(4, (0, 1, 2)), perm(4, (0, 2, 3)), perm(4))]
    final = ()
    for h, gs in enumerate(targets):
        others = rejects + targets[:h] + targets[h+1:]
        others.append(others[0])

        def restrict(cycle, exclusions):
            if len(exclusions) == 1:
                leaf = separate(gs, exclusions[0], perm(5, cycle))
                assert leaf is not None
                return leaf
            x, y, z = cycle
            c, d = sorted(set(range(5)) - set(cycle))
            mid = len(exclusions)//2
            left = restrict((x, y, c), exclusions[:mid])
            right = restrict((x, z, d), exclusions[mid:])
            return left+right+word_inverse(left)+word_inverse(right)

        # Only the second target has the second value as majority.
        final += restrict((0, 3, 4) if h == 1 else (0, 1, 2), others)
    for gs in targets + [(b, a, a), (b, a, b), (b, b, a)]:
        assert evaluate(gs, final) == Counter(gs).most_common()[0][0]
        counts["finite_majorities"] += 1
    for gs in rejects:
        assert evaluate(gs, final) == perm(len(gs[0]))
        counts["small_image_rejections"] += 1
    counts["finite_word_length"] = len(final)


def bits(x, n):
    return tuple(map(int, format(x, f"0{n}b")))


def routing_check(counts):
    # The first side supplies a suffix of the main coordinates and
    # the second a prefix. Both supply fixed tag coordinates.
    for n, b in ((6, 3), (7, 3), (8, 4)):
        m, l = n-b, b+(b+1)//2
        data = [bits(x, n) for x in range(1 << n)]
        true = {bits(x, n): bits((x*5+7) % (1 << n), n) for x in range(1 << n)}
        for rev in (0, 1):
            if rev:
                true = {y: x for x, y in true.items()}
            fake = {x: (data[0] if j % 3 == 0 else y) for j, (x, y) in enumerate(true.items())}
            err = [x for x in data if fake[x] != true[x]]
            lx = (l+1)//2 if rev else l//2
            for i in range(m):
                xmain = tuple(range(i+1, m)) if not rev else tuple(range(i))
                ymain = tuple(range(i)) if not rev else tuple(range(i+1, m))
                if len(xmain)+lx < len(ymain)+l-lx:
                    continue
                pos = xmain + tuple(range(m, m+lx))
                other = ymain + tuple(range(m, m+l-lx))
                missing = sorted(set(range(n))-set(pos))
                assert len(missing) >= len(ymain)

                def address(x, y):
                    return tuple(x[j] for j in pos) + tuple(y[j] for j in other)

                def allowed(x, y):
                    return not all(x[-b:-1]) and not all(y[-b:-1]) and x[0] == y[-1]

                expected = Counter(address(x, y) for x, y in true.items() if allowed(x, y))
                corrections = Counter(address(x, y) for x in err for y in (true[x], fake[x])
                                      if allowed(x, y))
                counts["correction_terms"] += corrections.total()
                assert corrections.total() <= 2*len(err)
                images = {}
                for query in product((0, 1), repeat=len(pos)+len(other)):
                    v = query[len(pos):len(pos)+len(ymain)]+(0,)*(len(missing)-len(ymain))
                    tag = query[len(xmain):len(pos)] + query[len(pos)+len(ymain):]
                    tally, slot_inputs = 0, set()
                    for w in product((0, 1), repeat=len(missing)):
                        x = [0]*n
                        for j, val in zip(pos, query):
                            x[j] = val
                        for j, z, u in zip(missing, v, w):
                            x[j] = z ^ u
                        x = tuple(x)
                        used = images.setdefault((w, tag), set())
                        assert x not in used
                        used.add(x)
                        assert x not in slot_inputs
                        slot_inputs.add(x)
                        y = fake[x]
                        tally += address(x, y) == query and allowed(x, y)
                        counts["injected_inputs"] += 1
                    assert (tally+corrections[query]) % 2 == expected[query] % 2
                    counts["corrected_counts"] += 1
                    counts["changed_parities"] += (tally % 2 != expected[query] % 2)


if __name__ == "__main__":
    counts = Counter()
    probe_check(counts)
    word_check(counts)
    routing_check(counts)
    print(json.dumps(dict(counts), sort_keys=True, indent=2))
