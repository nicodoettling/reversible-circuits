"""Deterministic finite checks of endpoint.tex. Rightmost factor acts first."""
from collections import Counter
import itertools as it
import json
from math import comb


def report(check, **fields):
    print(json.dumps(dict(check=check, **fields), sort_keys=True))


def gate(p, q, t):
    assert len({p, q, t}) == 3
    return (min(p, q), max(p, q), t)


def bracket(a, b):
    return a + b + a[::-1] + b[::-1]


def apply(word, bits):
    out = list(bits)
    for p, q, t in reversed(word):
        out[t] ^= out[p] & out[q]
    return tuple(out)


def tables(n):
    rows = 1 << n
    return tuple(((1 << rows) - 1) // ((1 << (1 << i)) + 1) << (1 << i)
                 for i in range(n))


def extension(factors, i, j, mids):
    if len(factors) == 1:
        return [gate(p, i, j) for p in factors[0]]
    r = len(factors) // 2
    h = next(mids)
    return bracket(extension(factors[:r], i, h, mids),
                   extension(factors[r:], h, j, mids))


def check_swaps():
    # sigma, tau, i, unused, destination, x, guard, scratch registers.
    n = 15
    p, q, s, t, j, x, z = range(7)
    a, b = gate(p, q, s), gate(p, q, t)
    bits = tables(n)
    assert sum((u ^ v).bit_count() for u, v in zip(a, b)) == 1
    assert all((bits[k] >> r) & 1 == (r >> k) & 1
               for k in range(n) for r in range(1 << 8))
    # The predicate is 0, x, 1+x or 1. Selector holds on every tested slice.
    identity_suffix = [gate(12, 13, 14)] * 3
    tails = [identity_suffix, [a], [b], [], [a, b, gate(x, j, p)],
             [gate(x, s, j), gate(p, t, z), gate(q, p, s)]]
    checked = 0
    for table in range(4):
        # sigma*C = c0*sigma xor (c0 xor c1)*sigma*x.
        c0, c1 = table & 1, table >> 1
        e0 = [gate(p, s, 7)] * c0
        e1 = bracket([gate(p, s, 8)], [gate(x, 8, 7)]) * (c0 ^ c1)
        left = e0 + e1
        right = extension([[q], [p, z]], 7, j, iter([9]))
        w = bracket(left, right)  # sigma*C * tau * (sigma+z)
        assert all(m % 2 == 0 for m in Counter(w).values())
        for tail in tails:
            l, r = [a]+w+[b]+tail, [b]+w+[a]+tail
            assert Counter(l) == Counter(r)
            assert sum((u ^ v).bit_count() for g, h in zip(l, r)
                       for u, v in zip(g, h)) == 2
            assert (apply(l, bits) == apply(r, bits)) == (table == 0)
            if tail == identity_suffix:
                assert apply(l[::-1], bits) == apply(r, bits)
                assert apply(l, bits) != bits
                assert apply(l * 4, bits) == bits
                dst = list(bits)
                mask = bits[p] & bits[q] & ~bits[z]
                dst[j] ^= mask & (((-c0) & ~bits[x]) | ((-c1) & bits[x]))
                assert apply(l * 2, bits) == tuple(dst)
            checked += 1 << n
    report("one exchange", wires=n, predicates=4, suffixes=len(tails),
           state_comparisons=checked, inverse_cases=4, changed_bits=2)


def records(word, n):
    return tuple(g for wire in range(n) for g in word if wire in g)


def check_projection():
    n = 14
    sigma, tau, i, h, j, x, y, k0, k1 = range(9)
    bits = tables(n)
    # F = sigma*tau*(x + y). G = (sigma + x)*(sigma + y).
    f = extension([[sigma], [tau], [x, y]], i, h, iter([9, 10]))
    g = extension([[sigma, x], [sigma, y]], h, j, iter([11]))
    words = {}
    choices = list(it.product(range(2), repeat=2))
    for v in choices:
        av = []
        for b, a, k in zip(v, (x, y), (k0, k1)):
            l = gate(sigma, tau, k)
            z = gate(sigma, k, a)
            av += ([l, z] if b == 0 else [z, l]) + [z, l]
        w = bracket(f, av+g+av[::-1])
        words[v] = w
        on = bits[i] & bits[sigma] & bits[tau] & (bits[x] ^ bits[y])
        for a, b in zip((x, y), v):
            on &= bits[a] if b else ~bits[a]
        expected = list(bits)
        expected[j] ^= on
        assert apply(w, bits) == tuple(expected)
    for w in words.values():
        assert Counter(w) == Counter(words[0, 0])
    for u, v in it.combinations(choices, 2):
        if sum(a ^ b for a, b in zip(u, v)) == 1:
            w, z = words[u], words[v]
            changed = [i for i in range(len(w)) if w[i] != z[i]]
            assert len(changed) == 8
            for a, b in zip(changed[::2], changed[1::2]):
                assert b == a + 1 and w[a:b+1] == z[a:b+1][::-1]
    variable = []
    for transform in (lambda w: w, lambda w: records(w, n)):
        tab = [transform(words[v]) for v in choices]
        counts = [0, 0]
        for col in zip(*tab, strict=True):
            if len(set(col)) == 1:
                continue
            tests = [all(c == d for v, c in zip(choices, col)
                         for u, d in zip(choices, col) if v[b] == u[b])
                     for b in range(2)]
            assert sum(tests) == 1
            counts[tests.index(True)] += 1
        variable.append(counts)
    report("commutator projection", wires=n, controls=len(choices),
           state_comparisons=len(choices) * (1 << n), word_length=len(w),
           variable_positions=variable[0], variable_record_positions=variable[1])


def check_path():
    # Explicit short paths in the case where W is already a pair list.
    n = 6
    bits = tables(n)
    a, b = gate(0, 1, 2), gate(0, 1, 3)
    gates = [gate(u, v, t) for t in range(n)
             for u, v in it.combinations(set(range(n)) - {t}, 2)]
    total = 0
    for g, h in it.product(gates, repeat=2):
        mid = [g, g, h, h]
        p = [a]+mid+[b]
        steps = [[g,g,a,h,h,b], mid+[a,b], mid+[b,a],
                 [g,g,b,h,h,a], [b]+mid+[a]]
        for r in steps:
            diff = [u for u in range(len(p)) if p[u] != r[u]]
            left = min(diff[0], len(p)-4) if diff else 0
            assert all(left <= u < left+4 for u in diff)
            assert apply(p[left:left+4], bits) == apply(r[left:left+4], bits)
            total += 1
            p = r
    report("inverse pair slides", wires=n, ordered_cases=len(gates)**2,
           legal_four_slot_comparisons=total)
    for n in (26, 28, 64, 128, 512, 2048):
        d = n * comb(n-1, 2)
        m = 2*n**4+5
        t = m**3
        assert m//2 >= 2*n*d
        l = n
        assert (l//2)*(m+1)+m < t//4
        assert 2*m+m*(l+2)+l+1+l*l < t
        report("budget example with prefix path cost M", n=n, d=d, M=m,
               T=t, equal_pair_mean=(m//2)/d)


if __name__ == "__main__":
    check_swaps()
    check_projection()
    check_path()
