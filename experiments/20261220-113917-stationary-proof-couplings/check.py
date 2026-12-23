"""Exact checks for the full-coset and two-gate controls in the proof note."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
import json
import sys


def report(**data):
    print(json.dumps(data, sort_keys=True), flush=True)


def compose(g, h):
    """Rightmost factor acts first."""
    return tuple(g[i] for i in h)


def inverse(g):
    out = [None] * len(g)
    for i, x in enumerate(g):
        out[x] = i
    return tuple(out)


def swaps(n):
    def transposition(a, b):
        p = list(range(n))
        p[a], p[b] = b, a
        return tuple(p)
    return tuple(transposition(a, b) for a, b in combinations(range(n), 2))


def layers():
    # Low bits 0,1 are controls, bits 2,3 are targets.
    mask_group = tuple(tuple(x ^ (v << 2) if (x & 3) == 3 else x
                             for x in range(16)) for v in range(4))
    for v, g in enumerate(mask_group):
        for w, h in enumerate(mask_group):
            assert compose(g, h) == mask_group[v ^ w]
        for x in range(16):
            y = x
            for b in range(2):
                if (v >> b) & 1 and (y & 3) == 3:
                    y ^= 1 << (b + 2)
            assert y == g[x]
    return mask_group


def endpoint(word, degree):
    g = tuple(range(degree))
    for a in word:
        g = compose(g, a)
    return g


def count_and_scope(n):
    alphabet = swaps(n)
    ident = tuple(range(n))
    products = {ident: 1}
    counts = []
    for m in range(7):
        counts.append(products.get(ident, 0))
        nxt = Counter()
        for g, count in products.items():
            for a in alphabet:
                nxt[compose(g, a)] += count
        products = nxt
    assert counts[0] == 1 and counts[2] == len(alphabet)
    assert counts[1::2] == [0, 0, 0]
    assert counts[4] == {2: 1, 3: 27, 4: 120}[n]
    if n == 4:
        assert counts[6] == 3936
    support = {compose(a, b) for a in alphabet for b in alphabet}
    assert (len(support) == len(alphabet)) == (n in (2, 3))
    report(test='identity_counts', n=n, counts_m0_to_m6=counts,
           alphabet_size=len(alphabet), two_letter_support=len(support))


def check_fibers(name, alphabet):
    degree = len(alphabet[0])
    d = len(alphabet)
    ident = tuple(range(degree))
    spaces = [(ident,)]
    for _ in range(4):
        values = {compose(u, a) for u in spaces[-1] for a in alphabet}
        assert len(values) == d
        spaces.append(tuple(sorted(values)))
    fibers = defaultdict(set)
    for w in product(alphabet, repeat=4):
        fibers[endpoint(w, degree)].add(w)
    assert len(fibers) == d
    for target, literal in fibers.items():
        decoded = set()
        for inside in product(*spaces[1:4]):
            p = (ident,) + inside + (target,)
            w = tuple(compose(inverse(a), b) for a, b in zip(p, p[1:]))
            assert w in literal and w not in decoded
            decoded.add(w)
        assert decoded == literal and len(decoded) == d**3
    report(test='four_letter_fibers', model=name, words=d**4, endpoints=d,
           per_fiber=d**3)


def check_loads(name, d, m):
    # Each coordinate is a rank in the appropriate coset. The last is fixed
    # by a redraw. Count all endpoints with their iid weights.
    alphabet = range(d)
    w = m-3
    width = d**3
    triples = list(product(alphabet, repeat=3))
    cover = [sum(i <= j < i+3 for i in range(w)) for j in range(m-1)]
    first = Counter()
    coupled = Counter()
    edges = {}
    for p in product(alphabet, repeat=m):
        for i in range(w):
            for z in triples:
                a = p
                for j, v in enumerate(z, i):
                    b = a[:j]+(v,)+a[j+1:]
                    if b != a:
                        first[a,b] += 1
                    a = b
                assert a[-1] == p[-1] and a == p[:i]+z+p[i+3:]
        for j in range(m-1):
            for v in alphabet:
                if v == p[j]:
                    continue
                q = p[:j]+(v,)+p[j+1:]
                edges[p,q] = j
                coupled[p,q] += w*width  # holding half of the coupling
                for i in range(w):
                    for z in triples:
                        a = p[:i]+z+p[i+3:]
                        b = q[:i]+z+q[i+3:]
                        assert (a == b) == (i <= j < i+3)
                        if a != b:
                            coupled[a,b] += 1
    assert first.keys() == coupled.keys() == edges.keys()
    for e, j in edges.items():
        # Dividing first by d^m w d^3 and coupled by d^(m+1) 2w d^3
        # gives the two measures in the proof. Reference edge mass d^(-m-1).
        assert first[e] == cover[j]*d**2
        assert coupled[e] == (2*w-cover[j])*width
    ratio = max((Fraction(c, 2*w*width) for c in coupled.values()), default=None)
    if d > 1:
        assert ratio == 1-Fraction(1,2*w)
    report(test='oriented_loads', model=name, M=m, endpoint_included=True,
           words=d**m, edges=len(edges), covered_windows=cover,
           initial_traversals=sum(first.values()), coupled_traversals=sum(coupled.values()),
           maximum_load_ratio=str(ratio) if ratio is not None else None)


def color_paths(l, r):
    return [t for t in product(range(3), repeat=3) if t[0] != l
            and t[0] != t[1] and t[1] != t[2] and t[2] != r]


def eight_paths(name, letters):
    ident = tuple(range(len(letters[0])))
    g = letters[0]
    buffer = (g,) * 8

    def value(w):
        return endpoint(w, len(ident))

    def edit(w, i, replacement):
        j = i + len(replacement)
        assert 0 <= i < j <= len(w) and j-i <= 4
        new = w[:i] + replacement + w[j:]
        start = min(i, len(w)-4)
        assert start <= i and start+4 >= j
        assert value(w[start:start+4]) == value(new[start:start+4])
        assert value(new) == ident
        return new

    def replace8(w, i, block):
        assert len(block) == 8 and value(block) == value(w[i:i+8]) == ident
        out = w[:i] + block + w[i+8:]
        assert value(out) == value(w)
        return out

    for a in letters:
        w = replace8(buffer+(a,), 0, (a,)*8)
        assert replace8(w, 1, buffer) == (a,) + buffer

    count = 0
    for original in product(letters, repeat=8):
        if value(original) != ident:
            continue
        count += 1
        u, v = original[:4][::-1], original[4:]
        assert value(u) == value(v)
        w = replace8(u+buffer, 4, original)
        assert replace8(w, 0, buffer) == buffer+v
        w = edit(original, 0, v[::-1])
        for k in range(3,-1,-1):
            assert w[k] == w[k+1]
            w = edit(w, k, (g,g))
            for i in range(k,2*k):
                assert w[i:i+2] == (g,g)
                w = edit(w, i, (w[i+2],g,g))
        assert w == buffer
    assert count > 0
    report(test='identity_paths', model=name, words=len(letters)**8,
           identities=count, four_slot_steps=11*count, buffer_edits=2*count)


def two_gates():
    # On (s,x,y), toggle x by sy, and toggle y by sx.
    a = tuple(x ^ 2 if (x & 5) == 5 else x for x in range(8))
    b = tuple(x ^ 4 if (x & 3) == 3 else x for x in range(8))
    unit = tuple(range(8))
    c = endpoint((a,b,a), 8)
    even = (unit, compose(a,b), compose(b,a))
    odd = tuple(compose(g,c) for g in even)
    assert len(set(even + odd)) == 6 and compose(c,c) == unit
    for side, other in [(even, odd), (odd, even)]:
        for i, g in enumerate(side):
            assert {compose(g,h) for h in (a,b)} == set(other) - {other[i]}
            fibers = defaultdict(set)
            for w in product((a,b), repeat=4):
                p = g
                seq = []
                for alphabet, h in zip([other, side, other, side], w):
                    p = compose(p,h)
                    seq.append(alphabet.index(p))
                fibers[seq[-1]].add(tuple(seq[:-1]))
            for j in range(3):
                assert fibers[j] == set(color_paths(i,j))
                assert len(fibers[j]) == (6 if i == j else 5)
    report(test='two_gate_coloring', group=len(even + odd),
           starting_prefixes=6, four_words_per_start=16, fibers=18)
    eight_paths('two_gates', (a,b))


def transport(l, ll, r):
    # Change left endpoint l to ll, holding the right endpoint r.
    if l == ll:
        A = color_paths(l,r)
        return {(a,a): Fraction(1,len(A)) for a in A}
    if r == ll:
        return {(b,a): v for (a,b),v in transport(ll,l,r).items()}
    rename = (l, ll, 3-l-ll)
    def decode(s):
        return tuple(rename[int(i)] for i in s)
    if r == l:
        table = [('201','201',5),('202','202',5),('212','212',5),
                 ('121','021',5),('102','012',5)] + [
                     ('101',t,1) for t in ('012','021','201','202','212')]
        denom = 30
    else:
        table = [('201','201',1),('210','210',1),('101','010',1),
                 ('120','020',1),('121','021',1)]
        denom = 5
    return {(decode(a),decode(b)): Fraction(n,denom) for a,b,n in table}


def check_colors():
    def verify(plan, l, r, ll, rr):
        A, B = color_paths(l,r), color_paths(ll,rr)
        rows, cols = Counter(), Counter()
        for (x,y),p in plan.items():
            assert p > 0
            rows[x] += p
            cols[y] += p
        assert rows == {x: Fraction(1,len(A)) for x in A}
        assert cols == {x: Fraction(1,len(B)) for x in B}
        return [sum((p for (x,y),p in plan.items() if x[j] != y[j]),Fraction())
                for j in range(3)]

    for l,r,ll,rr in product(range(3), repeat=4):
        left = transport(l,ll,r)
        right = {(a[::-1],b[::-1]): p for (a,b),p in transport(r,rr,ll).items()}
        L = verify(left,l,r,ll,r)
        R = verify(right,ll,r,ll,rr)
        assert sum(L) <= 1 and L[2] <= Fraction(1,5)
        assert sum(R) <= 1 and R[0] <= Fraction(1,5)
        joined = Counter()
        for (a,z),p in left.items():
            for (zz,b),q in right.items():
                if z == zz:
                    joined[a,b] += p*q*len(color_paths(ll,r))
        costs = verify(joined,l,r,ll,rr)
        assert all(t <= u+v for t,u,v in zip(costs,L,R))
    details = {}
    for r in (0,1,2):
        details[r] = [str(x) for x in verify(transport(0,1,r),0,r,1,r)]
    report(test='two_gate_coupling', endpoint_comparisons=81,
           left_boundary_0_to_1_by_right_color=details)

    bounds = {}
    for m in range(4,13):
        deficits = []
        for j in range(1,m):
            weight = 2 if j in (1,m-1) else 1
            hits = sum(i <= j < i+3 for i in range(1,m-2))
            neighbors = 0
            for i in range(1,m-2):
                if j == i-1 or j == i+3:
                    neighbors += 1
                    near = i if j == i-1 else i+2
                    assert near not in (1,m-1) and i+1 not in (1,m-1)
            deficits.append((weight*hits-Fraction(6,5)*neighbors)/weight)
        assert min(deficits) >= Fraction(2,5)
        bounds[m] = str(1-min(deficits)/(2*(m-3)))
    report(test='two_gate_contraction', lazy_ratio_upper=bounds)



if __name__ == '__main__':
    report(python=sys.version.split()[0], random=False)
    for n in (2, 3, 4):
        count_and_scope(n)
    for name, alphabet, lengths in [('S2', swaps(2), (4, 5)),
                                    ('S3', swaps(3), (4, 5, 6)),
                                    ('two_target_layer', layers(), (4, 5))]:
        check_fibers(name, alphabet)
        for m in lengths:
            check_loads(name, len(alphabet), m)
    two_gates()
    check_colors()
    eight_paths('S3', swaps(3))
