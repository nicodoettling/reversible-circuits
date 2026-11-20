"""Coordinator audit of U1-A (third implementation, independent of all worker code).

Tests, in exact rational arithmetic, the inequalities claimed in
roles/u1-author-a/proof-a.md section 0 (SHA-256 742bf08e...) on a grid.
|Omega(N,m)| = (1/N!) sum_{lambda |- N} f_lambda^2 c(lambda)^m (c = content sum) for N <= MMAX,
extended to all N by |Omega(N,m)| = sum_{v<=m} C(N,v) g(v,m) (binomial inversion; identity words touch <= m points).
Usage: python3 -B u1a_audit.py OUT.json
"""
from fractions import Fraction as F
from math import factorial, comb
import json, sys, time

MMAX = 30

def partitions(n, maxpart=None):
    if maxpart is None: maxpart = n
    if n == 0:
        yield (); return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest

def f_and_content(lam):
    n = sum(lam)
    conj = [sum(1 for x in lam if x > j) for j in range(lam[0])] if lam else []
    hook = 1; content = 0
    for i, row in enumerate(lam):
        for j in range(row):
            hook *= (row - j - 1) + (conj[j] - i - 1) + 1
            content += j - i
    return factorial(n) // hook, content

def dfact(n):
    r = 1
    while n > 1:
        r *= n; n -= 2
    return r

def A_count(N, m):
    if m > N: return 0
    ff = 1
    for i in range(m): ff *= (N - i)
    q, r = divmod(dfact(m - 1) * ff, 2 ** (m // 2)); assert r == 0
    return q

t0 = time.time()
ms = list(range(2, MMAX + 1, 2))
base = {}
for j in range(1, MMAX + 1):
    fc = [f_and_content(lam) for lam in partitions(j)]
    for m in ms:
        tot = sum(f * f * c ** m for f, c in fc)
        q, r = divmod(tot, factorial(j)); assert r == 0
        base[(j, m)] = q
assert base[(3, 4)] == 27 and base[(4, 4)] == 120 and base[(4, 6)] == 3936
g = {(v, m): sum((-1) ** (v - j) * comb(v, j) * base[(j, m)] for j in range(1, v + 1)) for m in ms for v in range(0, m + 1)}
def omega(N, m): return sum(comb(N, v) * g[(v, m)] for v in range(0, m + 1))
# sanity: polynomial extension reproduces the direct values on the whole base range, including N < m
for m in ms:
    for j in range(1, MMAX + 1):
        assert omega(j, m) == base[(j, m)], (j, m)

checks = {k: {"tested": 0, "failed": 0, "first_fail": None, "min_slack": None} for k in
          ["lower_rho", "upper_rho_4m2", "rho_lt_2/3", "firstmoment_chain_4m2", "upper_m2_2m2", "upper_2m2_all",
           "lower_m2_over_3N", "conj_upper_rho_all", "ca_upper_m2_5/4"]}
def test(name, ok, slack, where):
    c = checks[name]; c["tested"] += 1
    if not ok:
        c["failed"] += 1
        if c["first_fail"] is None: c["first_fail"] = where
    if c["min_slack"] is None or slack < c["min_slack"][0]:
        c["min_slack"] = (slack, where)

for m in ms:
    Ns = set(range(m, 4 * m * m + 60)) | {5 * m * m, 8 * m * m, 16 * m * m, 100 * m * m} | {2 ** e for e in (12, 16, 20, 32, 64, 128)}
    for N in sorted(n for n in Ns if n >= m):
        W = omega(N, m); A = A_count(N, m)
        tv = 1 - F(A, W)
        Np = N - m + 1
        rho = F(2 * m * (m - 2), 3 * Np)
        w = (m, N)
        test("lower_rho", tv >= rho / (1 + rho), tv - rho / (1 + rho), w)
        test("upper_2m2_all", tv <= F(2 * m * m, N), F(2 * m * m, N) - tv, w)
        test("conj_upper_rho_all", tv <= rho, rho - tv, w)
        if m >= 4:
            test("lower_m2_over_3N", tv >= F(m * m, 3 * N + m * m), tv - F(m * m, 3 * N + m * m), w)
        if N >= 2 * m * m:
            test("upper_m2_2m2", tv <= F(m * m, N), F(m * m, N) - tv, w)
        if 4 * N >= 5 * m * m and m >= 4:
            test("ca_upper_m2_5/4", tv <= F(m * m, N), F(m * m, N) - tv, w)
        if N >= 4 * m * m:
            test("upper_rho_4m2", tv <= rho, rho - tv, w)
            test("rho_lt_2/3", rho < F(2 * m * m, 3 * N), F(2 * m * m, 3 * N) - rho, w)
            fm = rho * F(N, N - m + 2) ** 3 + F(63, 10) * F(m * (m - 2) * (m - 4), Np * Np)
            ok = tv <= fm and fm <= min(rho * (1 + F(14 * m, N)), F(3 * m * m, 4 * N))
            test("firstmoment_chain_4m2", ok, fm - tv, w)
out = {"python": sys.version, "MMAX": MMAX, "proof_sha256": "742bf08ef819d4db852791c781b79838aecd0f388ffa206518eaf725df0a4340", "checks": {}}
for k, c in checks.items():
    out["checks"][k] = {"tested": c["tested"], "failed": c["failed"], "first_fail": c["first_fail"],
                        "min_slack": float(c["min_slack"][0]) if c["min_slack"] else None, "min_slack_at": c["min_slack"][1] if c["min_slack"] else None}
    print("%-24s tested=%6d failed=%4d first_fail=%s min_slack=%.3e at %s" % (k, c["tested"], c["failed"], c["first_fail"], out["checks"][k]["min_slack"] or 0, out["checks"][k]["min_slack_at"]))
out["runtime_s"] = round(time.time() - t0, 1)
json.dump(out, open(sys.argv[1], "w"), indent=1)
print("runtime %.1fs" % (time.time() - t0))
