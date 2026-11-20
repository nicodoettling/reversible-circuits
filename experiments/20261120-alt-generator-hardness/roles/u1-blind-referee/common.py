"""Shared exact routines for the u1 blind referee (stdlib only).

Conventions: permutations of [N] = {0..N-1} as tuples p with p[i] = image of i;
products act rightmost first, so (p*q)[i] = p[q[i]].  Words are tuples of
transpositions (a, b) with a < b.
"""
from math import comb, factorial
from functools import lru_cache


# ---------------------------------------------------------------- partitions
def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def hook_dim(lam):
    """f^lambda via the hook length formula."""
    n = sum(lam)
    if n == 0:
        return 1
    conj = [sum(1 for r in lam if r > j) for j in range(lam[0])]
    prod = 1
    for i, r in enumerate(lam):
        for j in range(r):
            prod *= (r - j - 1) + (conj[j] - i - 1) + 1
    assert factorial(n) % prod == 0
    return factorial(n) // prod


def content_sum(lam):
    return sum(j - i for i, r in enumerate(lam) for j in range(r))


@lru_cache(maxsize=None)
def char_data(N):
    return tuple((hook_dim(l) ** 2, content_sum(l)) for l in partitions(N))


def omega_char(N, m):
    """Method 1: |Omega(N,m)| = (1/N!) sum_lambda (f^lambda)^2 c(lambda)^m."""
    if N <= 1:
        return 1 if m == 0 else 0
    tot = sum(f2 * c ** m for f2, c in char_data(N))
    assert tot % factorial(N) == 0
    return tot // factorial(N)


# ---------------------------------------------------------- class-algebra DP
@lru_cache(maxsize=None)
def class_transitions(mu):
    """For g of cycle type mu (desc tuple), count transpositions t with
    type(g t) = nu.  Returns tuple of (nu, count)."""
    parts = list(mu)
    L = len(parts)
    res = {}
    for i in range(L):
        for j in range(i + 1, L):
            a, b = parts[i], parts[j]
            new = parts[:i] + parts[i + 1:j] + parts[j + 1:] + [a + b]
            key = tuple(sorted(new, reverse=True))
            res[key] = res.get(key, 0) + a * b
    for i in range(L):
        a = parts[i]
        for j in range(1, a // 2 + 1):
            cnt = a if j != a - j else a // 2
            new = parts[:i] + parts[i + 1:] + [j, a - j]
            key = tuple(sorted(new, reverse=True))
            res[key] = res.get(key, 0) + cnt
    return tuple(res.items())


def omega_classdp(N, m):
    """Method 2: walk on conjugacy classes with transition multiplicities."""
    if N <= 1:
        return 1 if m == 0 else 0
    ident = (1,) * N
    vec = {ident: 1}
    for _ in range(m):
        new = {}
        for mu, c in vec.items():
            for nu, k in class_transitions(mu):
                new[nu] = new.get(nu, 0) + c * k
        vec = new
    return vec.get(ident, 0)


# ------------------------------------------------------- group-element DP
def transpositions(N):
    return [(a, b) for a in range(N) for b in range(a + 1, N)]


def perm_of_transposition(N, t):
    p = list(range(N))
    a, b = t
    p[a], p[b] = b, a
    return tuple(p)


def compose(p, q):
    """(p*q)[i] = p[q[i]]  (q acts first)."""
    return tuple(p[i] for i in q)


def inverse(p):
    inv = [0] * len(p)
    for i, x in enumerate(p):
        inv[x] = i
    return tuple(inv)


def omega_groupdp(N, m):
    """Method 3 (small N): meet in the middle over group elements.
    c_j(g) = # words of length j with product g;  |Omega| = sum c_j(g) c_{m-j}(g^-1)."""
    if N <= 1:
        return 1 if m == 0 else 0
    ts = [perm_of_transposition(N, t) for t in transpositions(N)]
    ident = tuple(range(N))
    layers = [{ident: 1}]
    j1 = m // 2
    j2 = m - j1
    for _ in range(max(j1, j2)):
        new = {}
        for g, c in layers[-1].items():
            for t in ts:
                h = compose(g, t)
                new[h] = new.get(h, 0) + c
        layers.append(new)
    A, B = layers[j1], layers[j2]
    return sum(c * B.get(inverse(g), 0) for g, c in A.items())


def word_product(N, word):
    """Product t_1 ... t_m acting rightmost first, as a permutation tuple."""
    p = list(range(N))
    # compute image of each i under t_1 ... t_m: apply t_m first
    res = []
    for i in range(N):
        x = i
        for (a, b) in reversed(word):
            if x == a:
                x = b
            elif x == b:
                x = a
        res.append(x)
    return tuple(res)


def is_identity_word(N, word):
    for i in range(N):
        x = i
        for (a, b) in reversed(word):
            if x == a:
                x = b
            elif x == b:
                x = a
        if x != i:
            return False
    return True


# ---------------------------------------------------------- misc arithmetic
def dfact(n):
    """double factorial with (-1)!! = 0!! = 1."""
    r = 1
    while n > 1:
        r *= n
        n -= 2
    return r


def falling(x, k):
    r = 1
    for i in range(k):
        r *= (x - i)
    return r


def A_count(N, m):
    """|A(N,m)| = (m-1)!! N!/((N-m)! 2^(m/2)), zero if N < m."""
    if m % 2:
        return 0
    if N < m:
        return 0
    num = dfact(m - 1) * falling(N, m)
    assert num % (2 ** (m // 2)) == 0
    return num // 2 ** (m // 2)
