"""Independent recomputation for C5(ii) (reviewer u1-reviewer-bc).

Exact counts |Omega(N,m)| (identity words over the transpositions of S_N) and
|T(N,m)| (words reducible to the empty word by tt -> empty and swaps of
adjacent disjoint transpositions), then delta(N,m) = 1 - |T|/|Omega|.

Methods (written without reading the author's or the exact reference's code):
  Omega: cycle-type random-walk DP over partitions, for 2 <= N <= 12, m <= 12;
         binomial-basis polynomial in N by inclusion-exclusion over supports.
  T:     closed walks in the right-angled Coxeter group W_v (v <= 6), with a
         canonical form = lexicographically least linearisation of the reduced
         word (Tits/Matsumoto: reduced words of one element differ by
         commutations), a_j(g)^2 summed over g;
         c_T(7,12) by an independent spanning-tree formula (minimal length);
         connected counts by the exponential formula, re-exponentiated to V<=12.
  Cross-checks: literal BFS over moves (C),(D) on all words for tiny cases;
         Tits' faithful representation of W_4 to validate the normal form;
         Hurwitz's c(v,2v-2) = (2v-2)! v^(v-3) for the Omega side.
Then exact tests of Theorem T10 (a),(b),(c) for N >= 16 m^2.

Run: python3 -B rev_c_transp.py   (writes rev_c_transp.json)
"""

import itertools
import json
import math
import sys
import time
from fractions import Fraction
from math import comb, factorial

T0 = time.time()
OUT = {"python": sys.version.split()[0]}


def log(*a):
    print("[%6.1fs]" % (time.time() - T0), *a, flush=True)


# ---------------------------------------------------------------- Omega side
def partitions_dp_identity_counts(n, mmax):
    """Number of words of length m over transpositions of S_n with product id."""
    start = tuple([1] * n)
    cur = {start: 1}
    res = [1]
    for m in range(1, mmax + 1):
        nxt = {}
        for lam, c in cur.items():
            lam = list(lam)
            L = len(lam)
            # join two distinct cycles i<j: lam[i]*lam[j] transpositions
            for i in range(L):
                for j in range(i + 1, L):
                    w = lam[i] * lam[j]
                    new = lam[:i] + lam[i + 1:j] + lam[j + 1:] + [lam[i] + lam[j]]
                    key = tuple(sorted(new))
                    nxt[key] = nxt.get(key, 0) + c * w
            # split a cycle of length a into (d, a-d)
            for i in range(L):
                a = lam[i]
                for d in range(1, a // 2 + 1):
                    w = a if 2 * d != a else a // 2
                    new = lam[:i] + lam[i + 1:] + [d, a - d]
                    key = tuple(sorted(new))
                    nxt[key] = nxt.get(key, 0) + c * w
        cur = nxt
        res.append(cur.get(start, 0))
    return res


# ---------------------------------------------------------------- W_v normal form
def transpositions(v):
    return [(i, j) for i in range(v) for j in range(i + 1, v)]


class RACG:
    """Right-angled Coxeter group W_v: generators = transpositions of [v],
    commuting iff disjoint.  Elements are canonical tuples."""

    def __init__(self, v):
        self.v = v
        self.gens = transpositions(v)
        n = len(self.gens)
        self.n = n
        self.comm = [[(set(self.gens[a]).isdisjoint(self.gens[b])) for b in range(n)] for a in range(n)]

    def lexmin(self, w):
        """Lexicographically least word in the commutation class of w."""
        rem = list(w)
        out = []
        comm = self.comm
        while rem:
            best = None
            bi = -1
            for i, x in enumerate(rem):
                ok = True
                for j in range(i):
                    if not comm[rem[j]][x]:
                        ok = False
                        break
                if ok and (best is None or x < best):
                    best = x
                    bi = i
            out.append(best)
            del rem[bi]
        return tuple(out)

    def mul(self, x, s):
        comm = self.comm
        for p in range(len(x) - 1, -1, -1):
            y = x[p]
            if y == s:
                return self.lexmin(x[:p] + x[p + 1:])
            if not comm[y][s]:
                break
        return self.lexmin(x + (s,))

    def closed_walk_counts(self, jmax):
        """a_j distributions for j <= jmax; returns |T(v,2j)| = sum a_j(g)^2."""
        cur = {(): 1}
        Tcounts = {0: 1}
        sizes = []
        for j in range(1, jmax + 1):
            nxt = {}
            for x, c in cur.items():
                for s in range(self.n):
                    y = self.mul(x, s)
                    nxt[y] = nxt.get(y, 0) + c
            cur = nxt
            sizes.append(len(cur))
            Tcounts[2 * j] = sum(c * c for c in cur.values())
        return Tcounts, sizes


# ---------------------------------------------------------------- literal BFS check
def literal_T_members(v, m):
    """All words of length m over T_v reducible to empty by (C),(D): BFS from the
    empty word backwards is awkward, so decide each word by exhaustive search."""
    gens = transpositions(v)
    n = len(gens)
    comm = [[set(gens[a]).isdisjoint(gens[b]) for b in range(n)] for a in range(n)]
    memo = {(): True}

    def red(w):
        if w in memo:
            return memo[w]
        memo[w] = False  # guard; (C) moves do not change length, explore class
        # explore the full (C)-class, look for a (D) move anywhere in it
        seen = {w}
        stack = [w]
        found = False
        while stack and not found:
            u = stack.pop()
            for p in range(len(u) - 1):
                if u[p] == u[p + 1]:
                    if red(u[:p] + u[p + 2:]):
                        found = True
                        break
                elif comm[u[p]][u[p + 1]]:
                    t = u[:p] + (u[p + 1], u[p]) + u[p + 2:]
                    if t not in seen:
                        seen.add(t)
                        stack.append(t)
        for u in seen:
            memo[u] = found
        return found

    cnt = 0
    for w in itertools.product(range(n), repeat=m):
        if red(w):
            cnt += 1
    return cnt


def tits_check_W4(maxlen):
    """Validate the normal form: elements of W_4 reached by words of length
    <= maxlen are distinguished identically by the canonical tuple and by
    Tits' faithful representation (B(s,t) = -1 if s,t do not commute, 0 if
    they commute, 1 on the diagonal; sigma_s(e_t) = e_t - 2 B(s,t) e_s)."""
    W = RACG(4)
    n = W.n
    B = [[1 if a == b else (0 if W.comm[a][b] else -1) for b in range(n)] for a in range(n)]
    # matrix of sigma_s acting on column vectors: column t is sigma_s(e_t)
    mats = []
    for s in range(n):
        Mx = [[(1 if i == t else 0) for t in range(n)] for i in range(n)]
        for t in range(n):
            Mx[s][t] -= 2 * B[s][t]
        mats.append(Mx)

    def mm(X, Y):
        return tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(n)) for j in range(n)) for i in range(n))

    ident = tuple(tuple(1 if i == j else 0 for j in range(n)) for i in range(n))
    level = {(): ident}
    pairs = dict(level)
    bad = 0
    for L in range(1, maxlen + 1):
        nl = {}
        for x, Mx in level.items():
            for s in range(n):
                y = W.mul(x, s)
                My = mm(Mx, mats[s])
                if y in nl:
                    if nl[y] != My:
                        bad += 1
                else:
                    nl[y] = My
        level = nl
        for y, My in nl.items():
            if y in pairs and pairs[y] != My:
                bad += 1
            pairs[y] = My
    # injectivity: distinct canonical forms must have distinct matrices
    inv = {}
    for y, My in pairs.items():
        inv.setdefault(My, set()).add(y)
    collisions = sum(1 for s in inv.values() if len(s) > 1)
    return {"elements": len(pairs), "inconsistent": bad, "matrix_collisions": collisions}


# ---------------------------------------------------------------- tree formula
def prufer_trees(v):
    for seq in itertools.product(range(v), repeat=v - 2):
        degree = [1] * v
        for x in seq:
            degree[x] += 1
        edges = []
        seq = list(seq)
        for x in seq:
            for leaf in range(v):
                if degree[leaf] == 1:
                    edges.append((min(leaf, x), max(leaf, x)))
                    degree[leaf] -= 1
                    degree[x] -= 1
                    break
        u, w = [i for i in range(v) if degree[i] == 1]
        edges.append((min(u, w), max(u, w)))
        yield edges


def tree_canon(v, edges):
    adj = {i: [] for i in range(v)}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)

    def enc(x, parent):
        return "(" + "".join(sorted(enc(y, x) for y in adj[x] if y != parent)) + ")"

    return min(enc(r, -1) for r in range(v))


def W_noninterleave(edges):
    """Number of words in which each edge occurs exactly twice and no two edges
    sharing a vertex interleave (pattern e f e f)."""
    n = len(edges)
    adjm = [[(i != j and bool(set(edges[i]) & set(edges[j]))) for j in range(n)] for i in range(n)]
    from functools import lru_cache

    full = (1 << n) - 1

    @lru_cache(maxsize=None)
    def go(open_seq, closed):
        if closed == full and not open_seq:
            return 1
        total = 0
        used = closed
        for e in open_seq:
            used |= 1 << e
        for e in range(n):
            if not (used >> e) & 1:
                total += go(open_seq + (e,), closed)
        for idx, e in enumerate(open_seq):
            if any(adjm[e][f] for f in open_seq[idx + 1:]):
                continue
            total += go(open_seq[:idx] + open_seq[idx + 1:], closed | (1 << e))
        return total

    return go((), 0)


def cT_minimal(v):
    memo = {}
    total = 0
    for edges in prufer_trees(v):
        key = tree_canon(v, edges)
        if key not in memo:
            memo[key] = W_noninterleave(edges)
        total += memo[key]
    return total, len(memo)


# ---------------------------------------------------------------- bivariate EGFs
VMAX = 12
KMAX = 12


def ser_mul(A, B):
    C = [[Fraction(0)] * (KMAX + 1) for _ in range(VMAX + 1)]
    for v1 in range(VMAX + 1):
        for k1 in range(KMAX + 1):
            a = A[v1][k1]
            if a == 0:
                continue
            for v2 in range(VMAX + 1 - v1):
                row = B[v2]
                for k2 in range(KMAX + 1 - k1):
                    b = row[k2]
                    if b:
                        C[v1 + v2][k1 + k2] += a * b
    return C


def ser_zero():
    return [[Fraction(0)] * (KMAX + 1) for _ in range(VMAX + 1)]


def ser_exp(Cs):
    """exp of a series with zero constant term."""
    res = ser_zero()
    res[0][0] = Fraction(1)
    term = ser_zero()
    term[0][0] = Fraction(1)
    for n in range(1, 13):
        term = ser_mul(term, Cs)
        term = [[x / n for x in row] for row in term]
        if all(x == 0 for row in term for x in row):
            break
        for i in range(VMAX + 1):
            for j in range(KMAX + 1):
                res[i][j] += term[i][j]
    return res


def ser_log(S):
    X = [row[:] for row in S]
    X[0][0] -= 1
    res = ser_zero()
    power = ser_zero()
    power[0][0] = Fraction(1)
    for n in range(1, 13):
        power = ser_mul(power, X)
        if all(x == 0 for row in power for x in row):
            break
        sgn = 1 if n % 2 == 1 else -1
        for i in range(VMAX + 1):
            for j in range(KMAX + 1):
                res[i][j] += sgn * power[i][j] / n
    return res


def main():
    # ---------------- Omega counts
    omega_small = {}
    for N in range(2, 13):
        cnts = partitions_dp_identity_counts(N, 12)
        for m in range(0, 13):
            omega_small[(N, m)] = cnts[m]
    omega_small.update({(0, m): (1 if m == 0 else 0) for m in range(13)})
    omega_small.update({(1, m): (1 if m == 0 else 0) for m in range(13)})
    assert omega_small[(3, 4)] == 27 and omega_small[(4, 4)] == 120 and omega_small[(4, 6)] == 3936
    log("Omega DP done; regressions 27, 120, 3936 ok")
    # supports: s_Omega(V,m) by inclusion-exclusion
    sO = {(V, m): sum((-1) ** (V - j) * comb(V, j) * omega_small[(j, m)] for j in range(V + 1))
          for V in range(13) for m in range(13)}
    # sanity: s_Omega(V,m) = 0 for V > m (support of an identity word has <= m points)
    for V in range(13):
        for m in range(13):
            if V > m:
                assert sO[(V, m)] == 0, (V, m, sO[(V, m)])

    # ---------------- T counts in W_v, v <= 6 (m <= 12), v = 7 only up to m = 10 is not needed
    Tsmall = {}
    level_sizes = {}
    for v in range(0, 7):
        if v < 2:
            for m in range(13):
                Tsmall[(v, m)] = 1 if m == 0 else 0
            continue
        W = RACG(v)
        Tc, sizes = W.closed_walk_counts(6)
        level_sizes[v] = sizes
        for m in range(13):
            Tsmall[(v, m)] = Tc.get(m, 0) if m % 2 == 0 else 0
        log("W_%d closed walks done, dict sizes per step %s" % (v, sizes))
    OUT["W_v_step_dict_sizes"] = level_sizes

    # literal BFS cross-check of T counts on all words, tiny cases
    lit = {}
    for (v, m) in [(3, 2), (3, 4), (3, 6), (4, 2), (4, 4), (4, 6), (5, 4)]:
        c = literal_T_members(v, m)
        lit["%d,%d" % (v, m)] = [c, Tsmall[(v, m)], c == Tsmall[(v, m)]]
        assert c == Tsmall[(v, m)], (v, m, c, Tsmall[(v, m)])
    OUT["literal_rewriting_vs_normal_form"] = lit
    log("literal rewriting cross-check ok", lit)

    tits = tits_check_W4(5)
    OUT["tits_representation_W4_len_le5"] = tits
    assert tits["inconsistent"] == 0 and tits["matrix_collisions"] == 0
    log("Tits representation check ok", tits)

    # ---------------- connected counts by log of the EGF
    def egf_from_counts(sfun, Vmax):
        S = ser_zero()
        for V in range(Vmax + 1):
            for k in range(KMAX + 1):
                S[V][k] = Fraction(sfun(V, k), factorial(V) * factorial(k))
        return S

    sT_small = {(V, m): sum((-1) ** (V - j) * comb(V, j) * Tsmall[(j, m)] for j in range(V + 1))
                for V in range(7) for m in range(13)}
    ST6 = egf_from_counts(lambda V, k: sT_small[(V, k)], 6)
    CT = ser_log(ST6)
    SO = egf_from_counts(lambda V, k: sO[(V, k)], 12)
    CO = ser_log(SO)

    def coef(Cs, v, k):
        return Cs[v][k] * factorial(v) * factorial(k)

    cO = {(v, k): coef(CO, v, k) for v in range(13) for k in range(13)}
    cT = {(v, k): coef(CT, v, k) for v in range(7) for k in range(13)}
    for key, val in list(cO.items()) + list(cT.items()):
        assert val.denominator == 1, (key, val)
    # vanishing: c(v,k) = 0 unless k even and k >= 2(v-1)
    for (v, k), val in cO.items():
        if v >= 2 and (k % 2 == 1 or k < 2 * (v - 1)):
            assert val == 0, ("cO", v, k, val)
    # Hurwitz regression for Omega side
    for v in range(2, 8):
        assert cO[(v, 2 * v - 2)] == factorial(2 * v - 2) * v ** (v - 3) if v >= 3 else True
    log("connected counts extracted; vanishing and Hurwitz regressions ok")

    # c_T(7,12) by the spanning-tree formula, validated on v = 3..6
    tree_vals = {}
    for v in range(3, 8):
        val, shapes = cT_minimal(v)
        tree_vals[v] = (val, shapes)
        if v <= 6:
            assert val == cT[(v, 2 * v - 2)], (v, val, cT[(v, 2 * v - 2)])
    log("tree formula c_T(v,2v-2):", {v: tv[0] for v, tv in tree_vals.items()})
    OUT["cT_minimal_by_tree_formula"] = {str(v): {"value": tv[0], "tree_shapes": tv[1]} for v, tv in tree_vals.items()}
    cT[(7, 12)] = Fraction(tree_vals[7][0])
    for k in range(13):
        if k != 12:
            cT[(7, k)] = Fraction(0)

    OUT["connected_counts"] = {
        "c": {"%d,%d" % (v, k): int(cO[(v, k)]) for v in range(2, 8) for k in range(2, 13, 2) if cO[(v, k)] != 0},
        "c_T": {"%d,%d" % (v, k): int(cT[(v, k)]) for v in range(2, 8) for k in range(2, 13, 2) if cT[(v, k)] != 0},
    }

    # exponentiate T connected counts to V <= 12
    CT12 = ser_zero()
    for v in range(2, 8):
        for k in range(13):
            CT12[v][k] = Fraction(cT[(v, k)], factorial(v) * factorial(k))
    ST12 = ser_exp(CT12)
    sT = {(V, k): ST12[V][k] * factorial(V) * factorial(k) for V in range(13) for k in range(13)}
    for key, val in sT.items():
        assert val.denominator == 1
    sT = {k: int(vv) for k, vv in sT.items()}
    # consistency with direct small counts
    for V in range(7):
        for m in range(13):
            assert sT[(V, m)] == sT_small[(V, m)], (V, m)
    # exponentiate Omega connected counts back and compare with direct supports
    CO12 = ser_zero()
    for v in range(2, 13):
        for k in range(13):
            CO12[v][k] = Fraction(cO[(v, k)], factorial(v) * factorial(k))
    SO12 = ser_exp(CO12)
    for V in range(13):
        for m in range(13):
            assert SO12[V][m] * factorial(V) * factorial(m) == sO[(V, m)], (V, m)
    log("EGF round trips ok")

    def Omega(N, m):
        return sum(comb(N, V) * sO[(V, m)] for V in range(m + 1))

    def Tcount(N, m):
        return sum(comb(N, V) * sT[(V, m)] for V in range(m + 1))

    def Acount(N, m):
        if N < m:
            return 0
        r = 1
        for i in range(m // 2):
            r *= (m - 1 - 2 * i)  # (m-1)!!
        return r * (factorial(N) // factorial(N - m)) // (2 ** (m // 2))

    OUT["binomial_basis"] = {
        str(m): {"Omega": [sO[(V, m)] for V in range(m + 1)], "T": [sT[(V, m)] for V in range(m + 1)]}
        for m in range(0, 13, 2)
    }

    # grid
    grid = {}
    for N in range(2, 13):
        for m in range(0, 13, 2):
            om, t = Omega(N, m), Tcount(N, m)
            assert om == omega_small[(N, m)]
            d = 1 - Fraction(t, om)
            grid["%d,%d" % (N, m)] = {"Omega": om, "T": t, "delta": str(d)}
    OUT["grid"] = grid
    log("grid done; delta(3,4)=%s delta(4,6)=%s delta(12,12)=%s" % (
        grid["3,4"]["delta"], grid["4,6"]["delta"], grid["12,12"]["delta"]))

    # ---------------- Theorem T10 tests
    def exp_lower(x, terms=30):
        s = Fraction(0)
        t = Fraction(1)
        for k in range(terms):
            s += t
            t = t * x / (k + 1)
        return s

    def dfact(n):
        r = 1
        while n > 1:
            r *= n
            n -= 2
        return r

    t10 = {}
    for m in range(4, 13, 2):
        Ns = list(range(16 * m * m, 16 * m * m + 3001)) + [2 ** e for e in range(10, 61)] + [10 ** e for e in range(4, 19)]
        Ns = sorted(set(n for n in Ns if n >= 16 * m * m))
        worst = {"lower_slack_min": None, "upper_slack_min": None, "a_ok": True, "c_ok": True}
        for N in Ns:
            om, t = Omega(N, m), Tcount(N, m)
            A = Acount(N, m)
            delta = 1 - Fraction(t, om)
            lead = Fraction(m * (m - 2), 3 * N)
            x = Fraction(m * m, N)
            lo = lead * (1 - 2 * x)
            hi = lead * (1 + 14 * x)
            assert lo <= delta <= hi, (m, N)
            # relative slacks
            ls = (delta - lo) / lead
            us = (hi - delta) / lead
            if worst["lower_slack_min"] is None or ls < worst["lower_slack_min"][0]:
                worst["lower_slack_min"] = (ls, N)
            if worst["upper_slack_min"] is None or us < worst["upper_slack_min"][0]:
                worst["upper_slack_min"] = (us, N)
            M = N * (N - 1) // 2
            # (a): |Omega| <= (m-1)!! M^(m/2) exp(m^2/N); use exp lower bound
            if not om <= dfact(m - 1) * M ** (m // 2) * exp_lower(x, 12):
                worst["a_ok"] = False
            # (c): delta <= TV(U,D) <= 3 m^2/(2N)
            tv = 1 - Fraction(A, om)
            if not (delta <= tv <= Fraction(3, 2) * x):
                worst["c_ok"] = False
            # also the (7/24),(5/8) corollary
            assert Fraction(7, 24) * m * (m - 2) / N <= delta <= Fraction(5, 8) * m * (m - 2) / N
        t10[str(m)] = {"N_tested": len(Ns), "N_min": Ns[0], "N_max": Ns[-1],
                       "min_relative_slack_lower": [float(worst["lower_slack_min"][0]), worst["lower_slack_min"][1]],
                       "min_relative_slack_upper": [float(worst["upper_slack_min"][0]), worst["upper_slack_min"][1]],
                       "a_ok": worst["a_ok"], "c_ok": worst["c_ok"]}
        assert worst["a_ok"] and worst["c_ok"]
        log("T10 m=%d: %d values of N in range, all bounds hold; %s" % (m, len(Ns), t10[str(m)]))
    OUT["T10_tests"] = t10

    # where does T10(b) start to fail below 16 m^2?  (informational)
    below = {}
    for m in range(4, 13, 2):
        fails_lo, fails_hi = [], []
        for N in range(m, 16 * m * m):
            om, t = Omega(N, m), Tcount(N, m)
            delta = 1 - Fraction(t, om)
            lead = Fraction(m * (m - 2), 3 * N)
            x = Fraction(m * m, N)
            if delta < lead * (1 - 2 * x):
                fails_lo.append(N)
            if delta > lead * (1 + 14 * x):
                fails_hi.append(N)
        below[str(m)] = {"largest_N_lower_fails": max(fails_lo) if fails_lo else None,
                         "largest_N_upper_fails": max(fails_hi) if fails_hi else None}
    OUT["T10_below_range"] = below
    log("below-range behaviour:", below)

    # limits N*delta -> m(m-2)/3, N*TV(U,D) -> 2m(m-2)/3 (leading coefficients of polynomials)
    lim = {}
    for m in range(4, 13, 2):
        # |Omega|, |T|, |A| are polynomials of degree m in N with leading coeff (m-1)!!/2^(m/2);
        # N*(|Omega|-|T|)/|Omega| -> [N^(m-1) coeff of Omega - T] / leading
        def poly_coeffs(s):
            # convert binomial basis to monomial basis
            co = [Fraction(0)] * (m + 1)
            for V in range(m + 1):
                # C(N,V) = N(N-1)...(N-V+1)/V!
                p = [Fraction(1)]
                for i in range(V):
                    q = [Fraction(0)] * (len(p) + 1)
                    for d, a in enumerate(p):
                        q[d + 1] += a
                        q[d] -= i * a
                    p = q
                for d, a in enumerate(p):
                    co[d] += a * s[V] / factorial(V)
            return co

        cOm = poly_coeffs([sO[(V, m)] for V in range(m + 1)])
        cTm = poly_coeffs([sT[(V, m)] for V in range(m + 1)])
        lead = cOm[m]
        assert lead == cTm[m]
        lim_delta = (cOm[m - 1] - cTm[m - 1]) / lead
        lim[str(m)] = str(lim_delta)
        assert lim_delta == Fraction(m * (m - 2), 3)
    OUT["limit_N_delta"] = lim
    log("limits N*delta = m(m-2)/3 confirmed for m=4..12:", lim)

    # ---------------- compare with author and exact reference
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    auth = json.load(open(os.path.join(here, "..", "u1-author-bc", "check_c_transp.json")))
    eref = json.load(open(os.path.join(here, "..", "u1-exact-reference", "e5_delta.json")))
    eref2 = json.load(open(os.path.join(here, "..", "u1-exact-reference", "e2_tv_ud.json")))
    cmp_auth = {"cells": 0, "mismatch": []}
    for key, val in auth["E_grid"].items():
        N, m = [int(x.split("=")[1]) for x in key.split(",")]
        if m % 2 or m > 12:
            continue
        mine = grid.get("%d,%d" % (N, m))
        if mine is None:
            continue
        cmp_auth["cells"] += 1
        if Fraction(val["delta"]) != Fraction(mine["delta"]) or val["omega"] != mine["Omega"] or val["T"] != mine["T"]:
            cmp_auth["mismatch"].append(key)
    cmp_ref = {"rows": 0, "mismatch": [], "binomial_T_match": {}, "binomial_Omega_match": {}}
    for ms, blob in eref["by_m"].items():
        m = int(ms)
        cmp_ref["binomial_T_match"][ms] = (blob["T_binomial_coeffs"] == [sT[(V, m)] for V in range(m + 1)])
        for r in blob["rows"]:
            N = r["N"]
            d = Fraction(int(r["delta"][0]), int(r["delta"][1])) if isinstance(r["delta"], list) else Fraction(int(r["delta"]))
            cmp_ref["rows"] += 1
            if d != 1 - Fraction(Tcount(N, m), Omega(N, m)):
                cmp_ref["mismatch"].append((m, N))
    for ms, blob in eref2["by_m"].items():
        m = int(ms)
        if m <= 12:
            cmp_ref["binomial_Omega_match"][ms] = (blob["omega_binomial_basis_coeffs"] == [sO[(V, m)] for V in range(m + 1)])
    OUT["compare_author_E_grid"] = cmp_auth
    OUT["compare_exact_reference"] = cmp_ref
    log("author grid comparison:", cmp_auth)
    log("exact-reference comparison:", {k: v for k, v in cmp_ref.items()})
    # connected-count table comparison with the author
    ac = auth["D_connected_counts"]
    mism = []
    for vk, val in ac["c"].items():
        v = int(vk.split("=")[1])
        for kk, cval in val.items():
            k = int(kk.split("=")[1])
            if cO.get((v, k), 0) != cval:
                mism.append(("c", v, k))
    for vk, val in ac.get("c_T", {}).items():
        v = int(vk.split("=")[1])
        for kk, cval in val.items():
            k = int(kk.split("=")[1])
            if cT.get((v, k), 0) != cval:
                mism.append(("c_T", v, k))
    OUT["compare_author_connected_counts"] = {"keys": list(ac.keys()), "mismatch": mism}
    log("author connected-count comparison: keys %s mismatches %s" % (list(ac.keys()), mism))

    OUT["seconds"] = round(time.time() - T0, 1)
    with open(os.path.join(here, "rev_c_transp.json"), "w") as f:
        json.dump(OUT, f, indent=1, default=str)
    log("written rev_c_transp.json")


if __name__ == "__main__":
    main()
