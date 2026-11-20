"""Quick reviewer checks (u1-reviewer-bc), each well under a minute.
Run: python3 -B rev_quick.py  (from this directory; writes rev_quick.json)."""
import itertools, json, math, os, sys
from fractions import Fraction
from math import comb, factorial

H = os.path.dirname(os.path.abspath(__file__))
OUT = {"python": sys.version.split()[0]}

# 1. ingredient constants of Lemma T9 / Theorem T10
a = lambda j: Fraction((j * (j + 1) // 2) ** (2 * j - 1), factorial(2 * j) * factorial(j + 1))
OUT["alpha_3"] = str(a(3)); assert a(3) == Fraction(9, 20)
ratios_ok = all(float(a(j + 1) / a(j)) <= 3.9 * (j + 2) for j in range(3, 200))
OUT["alpha_ratio_le_3.9(j+2)_j3..199"] = ratios_ok; assert ratios_ok
assert math.exp(4) < 54.6 and 54.6 / 14 <= 3.9
h = lambda x: math.exp(x) * (1 + 10.93 * x) / (1 - x / 2)
OUT["h(1/16)"] = h(1 / 16); assert h(1 / 16) < 1.85 and 16 * (h(1 / 16) - 1) <= 13.6
assert 43.2 * (256 / 255) ** 3 / 4 <= 10.93
assert (5 / 58) / 255 <= 0.001 and 14.4 / 96 * 1.012 <= 0.152 and (256 / 255) ** 3 < 1.012

# 2. c(3,4)=24, c_T(3,4)=12 by brute force with literal (C),(D) rewriting
g = [(0, 1), (0, 2), (1, 2)]
def ev(w):
    p = list(range(3))
    for (i, j) in w:
        p[i], p[j] = p[j], p[i]
    return p
def red(w, memo={}):
    if not w: return True
    if w in memo: return memo[w]
    memo[w] = any(w[k] == w[k + 1] and red(w[:k] + w[k + 2:]) for k in range(len(w) - 1))
    return memo[w]  # N=3: no two distinct letters commute, so only (D) moves exist
c = cT = 0
for w in itertools.product(range(3), repeat=4):
    W = tuple(g[x] for x in w)
    if ev(W) == [0, 1, 2] and len(set(w)) >= 2:  # support = all 3 points iff >= 2 letters
        c += 1; cT += red(w)
OUT["c(3,4)"], OUT["c_T(3,4)"] = c, cT; assert (c, cT) == (24, 12)

# 3. Proposition H3 over Z
def mm(X, Y): return [[sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
A_, B_, Bi = [[1, 1], [0, 1]], [[1, 0], [1, 1]], [[1, 0], [-1, 1]]
assert mm(mm(A_, Bi), A_) == mm(mm(Bi, A_), Bi) == [[0, 1], [-1, 0]]
OUT["H3_over_Z"] = True

# 4. exact test of Theorem T10 (a),(b),(c) on exact-reference polynomials
e5 = json.load(open(os.path.join(H, "..", "u1-exact-reference", "e5_delta.json")))
e2 = json.load(open(os.path.join(H, "..", "u1-exact-reference", "e2_tv_ud.json")))
def dfact(n):
    r = 1
    while n > 1: r *= n; n -= 2
    return r
def explow(x):
    s, t = Fraction(0), Fraction(1)
    for k in range(14): s += t; t = t * x / (k + 1)
    return s
res = {}
for m in (4, 6, 8, 10, 12):
    sT = e5["by_m"][str(m)]["T_binomial_coeffs"]; sO = e2["by_m"][str(m)]["omega_binomial_basis_coeffs"]
    Ns = sorted(set(list(range(16 * m * m, 16 * m * m + 400)) + [2 ** e for e in range(9, 64)] + [10 ** e for e in range(4, 19)]))
    Ns = [N for N in Ns if N >= 16 * m * m]
    minlo = minhi = None
    for N in Ns:
        Om = sum(comb(N, V) * sO[V] for V in range(m + 1)); T = sum(comb(N, V) * sT[V] for V in range(m + 1))
        A = dfact(m - 1) * (factorial(N) // factorial(N - m) if N < 10 ** 6 else math.prod(range(N - m + 1, N + 1))) // 2 ** (m // 2)
        d = 1 - Fraction(T, Om); lead = Fraction(m * (m - 2), 3 * N); x = Fraction(m * m, N); M = N * (N - 1) // 2
        lo, hi = lead * (1 - 2 * x), lead * (1 + 14 * x)
        assert lo <= d <= hi, (m, N)
        assert Om <= dfact(m - 1) * M ** (m // 2) * explow(x)           # (a)
        assert d <= 1 - Fraction(A, Om) <= Fraction(3, 2) * x          # (c)
        sl, sh = float((d - lo) / lead), float((hi - d) / lead)
        minlo = min(minlo or (9, 0), (sl, N)); minhi = min(minhi or (9, 0), (sh, N))
    res[str(m)] = {"N_count": len(Ns), "N_min": Ns[0], "min_rel_slack_lower": minlo, "min_rel_slack_upper": minhi}
OUT["T10_exact_tests"] = res

# 5. author's E5 grid against exact reference, exact fractions
au = json.load(open(os.path.join(H, "..", "u1-author-bc", "check_c_transp.json")))["E_grid"]
mism, n = [], 0
for m in (2, 4, 6, 8, 10, 12):
    rows = {r["N"]: r for r in e5["by_m"][str(m)]["rows"]}
    for N in range(2, 13):
        r = rows[N]["delta"]; dr = Fraction(int(r[0]), int(r[1])) if isinstance(r, list) else Fraction(int(r))
        n += 1
        if Fraction(au["N=%d,m=%d" % (N, m)]["delta"]) != dr: mism.append((N, m))
OUT["author_vs_reference_grid"] = {"cells": n, "mismatches": mism}

# 6. abelian example n=3, M=6 (Fourier formula A3 vs enumeration of parity vectors)
cols = [1, 2, 4, 3, 5, 7]; Mm = 6
def Wm(m, d):  # words of length m over Mm letters with parity vector of weight d
    return sum((-1) ** s * comb(d, s) * comb(Mm - d, i - s) * (Mm - 2 * i) ** m for i in range(Mm + 1) for s in range(i + 1)) // 2 ** Mm
tab = {}
for m in (2, 4, 6, 8):
    om = sum(Wm(m, bin(cv).count("1")) for cv in range(64) if (lambda cv: (lambda acc: acc)(eval("0" + "".join("^%d" % cols[j] for j in range(6) if cv >> j & 1))))(cv) == 0)
    Tev = Wm(m, 0); tau = Fraction(Tev, Mm ** m)
    tab[m] = [om, Tev, str(1 - Fraction(Tev, om)), str(1 - 8 * tau)]
OUT["abelian_n3_M6"] = tab
assert tab[4][:2] == [168, 96] and tab[6][:2] == [5856, 2256] and tab[8][:2] == [210048, 64896]

json.dump(OUT, open(os.path.join(H, "rev_quick.json"), "w"), indent=1, default=str)
print(json.dumps(OUT, indent=1, default=str))
