"""Method COMP: support-component recursion (exponential formula).

For a word w over T_v, its support graph has the points as vertices and the
letters as edges.  Letters in different connected components act on
disjoint point sets, so they commute, and w is an identity word iff each
component subword is an identity word.  The same holds for every property X
used in this role that is "component-multiplicative":
  * X = identity words (Omega),
  * X = identity words with every letter of even multiplicity,
  * X = words reducible to the empty word by t t -> empty and commutation of
        disjoint transpositions (set T of C5(ii)); see t_membership.py,
  * weights c(w) = prod_t (n_t - 1)!! (multiplicative over components),
  * the letter-multiplicity profile (multiset union over components).

Let W[v][k] be the (weighted) count of X-words of length k over T_v (points
of [v] may be unused), S[v][k] the count of those using every point of [v],
and C[v][k] the count of those whose support graph is connected and spans
[v].  Then
  S[v][k] = sum_u (-1)^(v-u) binom(v,u) W[u][k],
and rooting at the last position (the component containing position k):
  S[V][K] = sum_{j=0}^{K-1} binom(K-1, j) sum_{i=0}^{V} binom(V, i)
              C[i][j+1] * S[V-i][K-1-j],      S[V][0] = [V = 0].
Finally the count over T_N is  sum_V binom(N, V) S[V][m],  a polynomial in N.

C[v][k] = 0 for v > k/2 + 1 (a connected identity word on v points needs at
least v-1 distinct letters each used at least twice).  Hence seeds W[v][k]
for v <= k/2 + 1 determine the counts for every N.  `connected_from_seeds`
also reports C for larger v when the seeds allow, so that this vanishing is
checked rather than assumed.

Values are elements of a small commutative ring given by (zero, add, mul,
scale); ints by default, or dicts profile -> count (ProfileRing).
"""

from math import comb


class IntRing:
    zero = 0

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def mul(a, b):
        return a * b

    @staticmethod
    def scale(c, a):
        return c * a

    @staticmethod
    def is_zero(a):
        return a == 0


class ProfileRing:
    """Elements: dict sorted-profile-tuple -> int.  Product = multiset union."""

    zero = {}

    @staticmethod
    def add(a, b):
        out = dict(a)
        for k, v in b.items():
            out[k] = out.get(k, 0) + v
        return {k: v for k, v in out.items() if v}

    @staticmethod
    def mul(a, b):
        out = {}
        for ka, va in a.items():
            for kb, vb in b.items():
                k = tuple(sorted(ka + kb, reverse=True))
                out[k] = out.get(k, 0) + va * vb
        return {k: v for k, v in out.items() if v}

    @staticmethod
    def scale(c, a):
        if c == 0:
            return {}
        return {k: c * v for k, v in a.items()}

    @staticmethod
    def is_zero(a):
        return not a


def surjective(W, R=IntRing):
    vmax = len(W) - 1
    kmax = len(W[0]) - 1
    S = [[R.zero for _ in range(kmax + 1)] for _ in range(vmax + 1)]
    for v in range(vmax + 1):
        for k in range(kmax + 1):
            acc = R.zero
            for u in range(v + 1):
                acc = R.add(acc, R.scale((-1) ** (v - u) * comb(v, u), W[u][k]))
            S[v][k] = acc
    return S


def connected_from_surjective(S, R=IntRing):
    vmax = len(S) - 1
    kmax = len(S[0]) - 1
    C = [[R.zero for _ in range(kmax + 1)] for _ in range(vmax + 1)]
    for K in range(1, kmax + 1):
        for V in range(vmax + 1):
            acc = S[V][K]
            for j in range(K):
                bj = comb(K - 1, j)
                for i in range(V + 1):
                    if i == V and j == K - 1:
                        continue
                    cij = C[i][j + 1]
                    if R.is_zero(cij):
                        continue
                    rest = S[V - i][K - 1 - j]
                    if R.is_zero(rest):
                        continue
                    term = R.scale(bj * comb(V, i), R.mul(cij, rest))
                    acc = R.add(acc, R.scale(-1, term))
            C[V][K] = acc
    return C


def surjective_from_connected(C, vmax, kmax, R=IntRing, unit=1):
    """Rebuild S[V][K] for 0<=V<=vmax, 0<=K<=kmax from connected counts.

    C[i][j] is looked up with i <= len(C)-1, j <= len(C[0])-1 and treated as
    zero outside that range.  `unit` is the ring's one (for S[0][0])."""
    ci_max = len(C) - 1
    S = [[R.zero for _ in range(kmax + 1)] for _ in range(vmax + 1)]
    S[0][0] = unit
    for K in range(1, kmax + 1):
        for V in range(vmax + 1):
            acc = R.zero
            for j in range(K):
                bj = comb(K - 1, j)
                for i in range(min(V, ci_max) + 1):
                    cij = C[i][j + 1] if j + 1 < len(C[i]) else R.zero
                    if R.is_zero(cij):
                        continue
                    rest = S[V - i][K - 1 - j]
                    if R.is_zero(rest):
                        continue
                    acc = R.add(acc, R.scale(bj * comb(V, i), R.mul(cij, rest)))
            S[V][K] = acc
    return S


def count_from_surjective(S, n, m, R=IntRing):
    acc = R.zero
    for V in range(min(n, len(S) - 1) + 1):
        acc = R.add(acc, R.scale(comb(n, V), S[V][m]))
    return acc
