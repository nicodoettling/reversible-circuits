#!/usr/bin/env python3
"""Exact counting routines for Statement A (transposition control).

Role: u1-author-a.  Python 3 standard library only; run with ``python3 -B``.
Everything that is claimed exactly is computed with ``int`` or
``fractions.Fraction``; no floating point enters an exact claim.

Conventions (as in u1/statements.md)
------------------------------------
* Points are 0..N-1 inside the code (the statements use 1..N; only the names
  of the points differ).
* A transposition is a pair (a, b) with a < b.
* Products act rightmost first:  ev(t_1,...,t_m)(x) = t_1(t_2(...t_m(x))).
  ``word_product`` implements exactly this map.

Three independent ways to count |Omega(N,m)| are provided:

  W_brute(N, m)     literal enumeration of T_N^m (tiny cases only)
  W_walk(N, m)      closed-walk count on the Cayley graph of S_N (vector
                    iteration over all N! group elements, N <= 8)
  W_cycle_dp(N, m)  dynamic programme over cycle types (join/cut counts);
                    works for every N, including astronomically large N
  W_char(N, m)      Frobenius character formula
                    (1/N!) sum_lambda (f^lambda)^2 content(lambda)^m

W_char relies on a classical imported formula; it is used only as a numerical
cross-check and is validated here against the three elementary methods.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from math import comb, factorial


# --------------------------------------------------------------------------
# basic objects
# --------------------------------------------------------------------------
def transpositions(N):
    """All transpositions of S_N as pairs (a, b), a < b, in lexicographic order."""
    return [(a, b) for a in range(N) for b in range(a + 1, N)]


def word_product(word, N):
    """Return the tuple p with p[x] = t_1(t_2(...t_m(x))) (rightmost first).

    Swapping the *entries* at positions a, b of the image array replaces p by
    p o (a b); processing the word left to right therefore builds
    id o t_1 o t_2 o ... o t_m.
    """
    p = list(range(N))
    for (a, b) in word:
        p[a], p[b] = p[b], p[a]
    return tuple(p)


def is_identity_word(word, N):
    p = list(range(N))
    for (a, b) in word:
        p[a], p[b] = p[b], p[a]
    for i in range(N):
        if p[i] != i:
            return False
    return True


def double_factorial_odd(n):
    """(n)!! for odd n >= -1, with (-1)!! = 1."""
    assert n % 2 == 1 or n == -1
    r = 1
    while n > 1:
        r *= n
        n -= 2
    return r


def falling(n, k):
    """Falling factorial n(n-1)...(n-k+1); zero when k > n >= 0."""
    r = 1
    for i in range(k):
        r *= (n - i)
    return r


def size_A(N, m):
    """|A(N,m)| = (m-1)!! (N)_m / 2^(m/2)  (claim A1); zero when N < m."""
    assert m % 2 == 0 and m >= 0
    num = double_factorial_odd(m - 1) * falling(N, m)
    assert num % (2 ** (m // 2)) == 0
    return num // (2 ** (m // 2))


# --------------------------------------------------------------------------
# method 1: literal enumeration
# --------------------------------------------------------------------------
def identity_words_brute(N, m):
    """Yield every word in Omega(N,m) (as a tuple of transpositions).

    Enumerates the first m-1 letters and solves for the last one, then checks
    the solution literally, so the output is exactly Omega(N,m).
    """
    T = transpositions(N)
    if m == 0:
        yield ()
        return
    for prefix in product(T, repeat=m - 1):
        p = list(range(N))
        for (a, b) in prefix:
            p[a], p[b] = p[b], p[a]
        moved = [i for i in range(N) if p[i] != i]
        if len(moved) == 2:
            a, b = moved
            if p[a] == b and p[b] == a:
                w = prefix + ((a, b),)
                assert is_identity_word(w, N)
                yield w


def W_brute(N, m):
    """|Omega(N,m)| by testing every word of T_N^m literally (no shortcut)."""
    T = transpositions(N)
    cnt = 0
    for w in product(T, repeat=m):
        if is_identity_word(w, N):
            cnt += 1
    return cnt


# --------------------------------------------------------------------------
# method 2: closed walks on the Cayley graph (all N! elements)
# --------------------------------------------------------------------------
def W_walk(N, mmax):
    """Return {m: |Omega(N,m)|} for 0 <= m <= mmax by vector iteration on S_N."""
    T = transpositions(N)
    elems = list(permutations(range(N)))
    index = {p: i for i, p in enumerate(elems)}
    # right multiplication table: elems[i] o t
    nbr = []
    for p in elems:
        row = []
        for (a, b) in T:
            q = list(p)
            q[a], q[b] = q[b], q[a]
            row.append(index[tuple(q)])
        nbr.append(row)
    vec = [0] * len(elems)
    id_idx = index[tuple(range(N))]
    vec[id_idx] = 1
    out = {0: 1}
    for step in range(1, mmax + 1):
        new = [0] * len(elems)
        for i, c in enumerate(vec):
            if c:
                for j in nbr[i]:
                    new[j] += c
        vec = new
        out[step] = vec[id_idx]
    return out


# --------------------------------------------------------------------------
# method 3: cycle-type dynamic programme (valid for every N)
# --------------------------------------------------------------------------
def W_cycle_dp(N, m):
    """|Omega(N,m)| from join/cut transition counts between cycle types.

    State = sorted tuple of the lengths (>= 2) of the non-trivial cycles of the
    current prefix product; f = N - sum(state) is the number of fixed points.
    Right-multiplying by a transposition (a b):
      * a, b in different cycles of lengths l1, l2 -> one cycle l1 + l2
        (l1 * l2 transpositions for a given pair of cycles),
      * a, b in the same cycle of length l -> two cycles (j, l - j)
        (l transpositions for each unordered split with j != l - j, and l/2
        when j = l - j).
    A state whose excess sum(l - 1) exceeds the number of remaining steps
    cannot return to the identity and is pruned.
    """
    if m % 2 == 1:
        return 0
    if N < 2:
        return 1 if m == 0 else 0
    cur = {(): 1}
    for step in range(m):
        remaining = m - step - 1
        nxt = {}

        def add(state, w):
            if sum(state) - len(state) <= remaining:
                nxt[state] = nxt.get(state, 0) + w

        for st, cnt in cur.items():
            f = N - sum(st)
            if f < 0:
                continue
            if f >= 2:
                add(tuple(sorted(st + (2,))), cnt * comb(f, 2))
            L = len(st)
            for i in range(L):
                li = st[i]
                rest = st[:i] + st[i + 1:]
                if f >= 1:
                    add(tuple(sorted(rest + (li + 1,))), cnt * f * li)
                for j in range(i + 1, L):
                    lj = st[j]
                    rest2 = st[:i] + st[i + 1:j] + st[j + 1:]
                    add(tuple(sorted(rest2 + (li + lj,))), cnt * li * lj)
                for a in range(1, li // 2 + 1):
                    b = li - a
                    w = li if a != b else li // 2
                    parts = tuple(x for x in (a, b) if x >= 2)
                    add(tuple(sorted(rest + parts)), cnt * w)
        cur = nxt
    return cur.get((), 0)


# --------------------------------------------------------------------------
# method 4: character formula
# --------------------------------------------------------------------------
def partitions(n, maxpart=None):
    """Yield the partitions of n as non-increasing tuples."""
    if maxpart is None or maxpart > n:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(maxpart, 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def hook_dim(lam):
    n = sum(lam)
    if n == 0:
        return 1
    conj = [sum(1 for x in lam if x > j) for j in range(lam[0])]
    prod = 1
    for i, li in enumerate(lam):
        for j in range(li):
            prod *= (li - j - 1) + (conj[j] - i - 1) + 1
    d, r = divmod(factorial(n), prod)
    assert r == 0
    return d


def content_sum(lam):
    return sum(li * (li - 1) // 2 - i * li for i, li in enumerate(lam))


@lru_cache(maxsize=None)
def _content_spectrum(n):
    """Tuple of (content sum, sum of (f^lambda)^2 over lambda with that content sum)."""
    spec = {}
    for lam in partitions(n):
        c = content_sum(lam)
        f = hook_dim(lam)
        spec[c] = spec.get(c, 0) + f * f
    assert sum(spec.values()) == factorial(n)
    return tuple(sorted(spec.items()))


def W_char(N, m):
    """|Omega(N,m)| = (1/N!) sum_lambda (f^lambda)^2 content(lambda)^m."""
    if N < 2:
        return 1 if m == 0 else 0
    tot = sum(w * (c ** m) for c, w in _content_spectrum(N))
    d, r = divmod(tot, factorial(N))
    assert r == 0
    return d


# --------------------------------------------------------------------------
# connected identity words h(v,k) and exact-support counts s(V,m)
# --------------------------------------------------------------------------
class ConnectedCounts:
    """h(v,k) = number of words of length k over T_v with product id whose
    support graph is connected with vertex set all of [v]  (v >= 2).

    Computed from Z(n,t) = |Omega(n,t)| by the least-label decomposition
        Z(n,t) = sum_{v,l} C(n-1,v-1) C(t,l) D(v,l) Z(n-v,t-l),
    where D(1,0) = 1 (the least label is isolated), D(1,l>0) = 0 and
    D(v,l) = h(v,l) for v >= 2: the component of the least label has v
    labels and occupies l positions.  Solving for the term (v,l) = (n,t)
    gives h(n,t).
    """

    def __init__(self, Zfunc):
        self.Zfunc = Zfunc
        self._Z = {}
        self._h = {}

    def Z(self, n, t):
        key = (n, t)
        if key not in self._Z:
            if n <= 1:
                self._Z[key] = 1 if t == 0 else 0
            else:
                self._Z[key] = self.Zfunc(n, t)
        return self._Z[key]

    def D(self, v, l):
        if v == 1:
            return 1 if l == 0 else 0
        return self.h(v, l)

    def h(self, v, k):
        assert v >= 2 and k >= 0
        key = (v, k)
        if key in self._h:
            return self._h[key]
        tot = self.Z(v, k)
        for vv in range(1, v + 1):
            for l in range(0, k + 1):
                if (vv, l) == (v, k):
                    continue
                d = self.D(vv, l)
                if d == 0:
                    continue
                tot -= comb(v - 1, vv - 1) * comb(k, l) * d * self.Z(v - vv, k - l)
        self._h[key] = tot
        return tot


def exact_support_counts(m, Zfunc, Vmax=None):
    """s(V,m) = number of identity words of length m over T_V in which every
    one of the V points is moved by some letter;  s(V,m) = sum_j (-1)^(V-j)
    C(V,j) Z(j,m).  Then |Omega(N,m)| = sum_V C(N,V) s(V,m) for every N."""
    if Vmax is None:
        Vmax = m
    Z = [(1 if m == 0 else 0), (1 if m == 0 else 0)] + [Zfunc(j, m) for j in range(2, Vmax + 1)]
    s = []
    for V in range(0, Vmax + 1):
        s.append(sum((-1) ** (V - j) * comb(V, j) * Z[j] for j in range(0, V + 1)))
    return s


def W_from_support(N, s):
    """|Omega(N,m)| = sum_V C(N,V) s(V,m)."""
    return sum(comb(N, V) * sV for V, sV in enumerate(s) if sV)


# --------------------------------------------------------------------------
# support graph of a word
# --------------------------------------------------------------------------
def component_types(word, N):
    """Sorted tuple of (v_i, k_i) over the connected components of the support
    graph of ``word`` (vertices = points moved by some letter, one edge per
    letter).  Also returns the list of position blocks."""
    parent = list(range(N))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    used = set()
    for (a, b) in word:
        used.add(a)
        used.add(b)
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    verts = {}
    for x in used:
        verts.setdefault(find(x), set()).add(x)
    letters = {}
    for pos, (a, b) in enumerate(word):
        letters.setdefault(find(a), []).append(pos)
    types = tuple(sorted((len(verts[r]), len(letters[r])) for r in verts))
    return types, letters, verts


def in_A(word):
    """Membership in A(N,m): the letters are m/2 distinct pairwise disjoint
    transpositions, each occurring exactly twice."""
    cnt = {}
    for t in word:
        cnt[t] = cnt.get(t, 0) + 1
    if any(c != 2 for c in cnt.values()):
        return False
    pts = [x for t in cnt for x in t]
    return len(pts) == len(set(pts))
