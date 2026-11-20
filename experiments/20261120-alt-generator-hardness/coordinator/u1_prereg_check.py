"""Coordinator-side exact check of the sealed U1 predictions (third, independent implementation).

|Omega(N,m)| = (1/N!) sum_{lambda |- N} (f^lambda)^2 c(lambda)^m, c = content sum.
For fixed m, |Omega(N,m)| = sum_{v<=m} C(N,v) g(v,m), g by binomial inversion (identity words touch <= m points).
"""
from fractions import Fraction
from math import factorial, comb
import json, sys, time

def partitions(n, maxpart=None):
    if maxpart is None: maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest

def f_and_content(lam):
    n = sum(lam)
    conj = [sum(1 for x in lam if x > j) for j in range(lam[0])] if lam else []
    hook = 1
    content = 0
    for i, row in enumerate(lam):
        for j in range(row):
            hook *= (row - j - 1) + (conj[j] - i - 1) + 1
            content += j - i
    return factorial(n) // hook, content

def omega_char(N, m):
    tot = 0
    for lam in partitions(N):
        f, c = f_and_content(lam)
        tot += f * f * c ** m
    q, r = divmod(tot, factorial(N))
    assert r == 0
    return q

def dfact(n):  # (n)!! for odd n, with (-1)!! = 1
    r = 1
    while n > 1:
        r *= n; n -= 2
    return r

def A_count(N, m):
    if m > N: return 0
    ff = 1
    for i in range(m):
        ff *= (N - i)
    q, r = divmod(dfact(m - 1) * ff, 2 ** (m // 2))
    assert r == 0
    return q

t0 = time.time()
MMAX = 14
base = {(j, m): omega_char(j, m) for m in range(2, MMAX + 1, 2) for j in range(1, MMAX + 1)}
# regressions
assert base[(3, 4)] == 27 and base[(4, 4)] == 120 and base[(4, 6)] == 3936, "regression failed"
# g(v,m): identity words on [v] touching all v points
g = {}
for m in range(2, MMAX + 1, 2):
    for v in range(0, m + 1):
        g[(v, m)] = sum((-1) ** (v - j) * comb(v, j) * (base[(j, m)] if j >= 1 else 0) for j in range(0, v + 1))
def omega_poly(N, m):
    return sum(comb(N, v) * g[(v, m)] for v in range(0, m + 1))
# cross-check polynomial extension against direct character sums beyond the base range
for (N, m) in [(16, 4), (18, 6), (20, 8), (22, 10), (24, 12), (26, 14), (30, 6), (36, 4)]:
    assert omega_poly(N, m) == omega_char(N, m), (N, m)
# support bound: g(v,m)=0 would be needed for v>m; check top coefficient equals |A| structure: g(m,m) = (m-1)!! m!/2^(m/2)
for m in range(2, MMAX + 1, 2):
    assert g[(m, m)] == dfact(m - 1) * factorial(m) // 2 ** (m // 2), m
out = {"regressions": {"3,4": base[(3, 4)], "4,4": base[(4, 4)], "4,6": base[(4, 6)]}, "rows": []}
# P-A2-exact for m=4
for N in list(range(4, 60)) + [2 ** 10, 2 ** 20, 2 ** 64]:
    M = N * (N - 1) // 2
    pred = M * M + 3 * N * (N - 1) * (N - 2) + N * (N - 1) * (N - 2) * (N - 3) // 2
    assert omega_poly(N, 4) == pred, N
    tv = 1 - Fraction(A_count(N, 4), omega_poly(N, 4))
    assert tv == Fraction(N * (N - 1) * (8 * N - 15), 2 * pred), N
print("m=4 closed form verified; TV(4,4) =", 1 - Fraction(A_count(4, 4), omega_poly(4, 4)))
print("%4s %10s %14s %14s %14s" % ("m", "N", "N*TV", "2m(m-2)/3", "TV*N/m^2"))
worst = {}
for m in range(2, MMAX + 1, 2):
    for N in [m, 2 * m, m * m, 4 * m * m, 16 * m * m, 2 ** 10, 2 ** 20, 2 ** 40, 2 ** 64, 2 ** 128]:
        if N < m: continue
        tv = 1 - Fraction(A_count(N, m), omega_poly(N, m))
        out["rows"].append({"m": m, "N": N, "TV_num": tv.numerator, "TV_den": tv.denominator})
        if N >= m * m:
            worst[m] = max(worst.get(m, 0), float(tv * N / (m * m))) if m > 2 else 0.0
        if N in (m * m, 16 * m * m, 2 ** 20, 2 ** 64):
            print("%4d %10.3g %14.6f %14.6f %14.6f" % (m, N, float(tv * N), 2 * m * (m - 2) / 3, float(tv * N / (m * m))))
print("sup over tabulated N>=m^2 of TV*N/m^2, per m:", {m: round(w, 4) for m, w in worst.items()})
# limit check: N*TV at N=2^128 vs 2m(m-2)/3
for m in range(2, MMAX + 1, 2):
    N = 2 ** 128
    tv = 1 - Fraction(A_count(N, m), omega_poly(N, m))
    assert abs(float(tv * N) - 2 * m * (m - 2) / 3) < 1e-9 * max(1, m * m), m
print("limit N*TV -> 2m(m-2)/3 confirmed to 1e-9 relative at N=2^128 for m<=%d" % MMAX)
out["runtime_s"] = time.time() - t0
out["python"] = sys.version
json.dump(out, open(sys.argv[1], "w"))
print("runtime %.1fs" % (time.time() - t0))
