#!/usr/bin/env python3
"""Exact total-variation data and step-by-step checks of the proofs of A2/A4.

Run:  python3 -B check_tv_bounds.py [MMAX]      (default MMAX = 60, about 2 minutes;
                                                 MMAX = 40 takes 5 seconds)
Writes out_tv.json.

Notation as in proof-a.md:
  W = |Omega(N,m)|,  |A| = (m-1)!! (N)_m / 2^(m/2),  theta = W/|A|,
  TV = TV(U(N,m), D(N,m)) = 1 - |A|/W                  (exact rational),
  n = m/2,  Np = N - m + 1,  rho = 2 m (m-2) / (3 Np),
  h(v,k) = number of connected identity words of length k on v points,
  rising(Np, j) = Np (Np+1) ... (Np+j-1).

MAIN PROOF (first-moment bound, Sections 4-7 of proof-a.md); for every grid
cell with N >= m, in exact rational arithmetic:
  F0  theta >= 1 + rho, i.e. TV >= rho/(1+rho)              (Proposition 4.1)
  F1  TV <= M1 := sum_{q=2..n} sum_{v=2..q+1}
                  C(N,v) h(v,2q) 4^q (n)_q / ((2q)! rising(Np,2q)) (Theorem 5.3)
  F2  incidence inequality (Lemma 5.2) for all 0 <= v <= q+1, 1 <= q <= n:
        W(N-v, m-2q) C(m,2q) (2q-1)!! rising(Np,2q) / 2^q <= C(n,q) W(N,m)
  F3  M1 <= M1bar := (q=2 terms, exact) + crude tail, where the crude tail
        uses h(v,2q) <= C(v,2)^(2q-1) for q >= 3                  (Lemma 3.5)
  F4  q=2 terms <= rho (N/(N-m+2))^3                              (Lemma 6.1)
  F5  [m >= 6, rbar < 1] crude tail <= tail2 :=
        3.6 m(m-2)(m-4) (N/Np)^4 / (Np^2 (1-eta) (1-rbar)),
        eta = (m/2+1)/N, rbar = (54.6/64) (m N/Np^2) (m+1)^2/m    (Lemma 6.3)
      hence TV <= P2 := rho (N/(N-m+2))^3 + tail2
  F6  [N >= 4m^2] tail2 <= 6.3 m(m-2)(m-4)/Np^2,
        TV <= P := rho (N/(N-m+2))^3 + 6.3 m(m-2)(m-4)/Np^2,
        P <= rho (1 + 14 m/N),  P <= (3/4) m^2/N                (Theorem 6.4)
  F8  [N >= 2m^2] P2 <= m^2/N                                   (Theorem 6.5)
  F7  [N >= m >= 4] TV >= m^2/(3N + m^2); [N >= 4m^2] TV >= (4/13) m^2/N
                                                                (Theorem 7.1)

SECOND PROOF (exponential formula, Appendix A of proof-a.md):
  a(v,k) = h(v,k)/(v! k!),
  R(x) = sum_{k=4..m even} x^k sum_{v=2..k/2+1} a(v,k) Np^v,
  r_j = [x^j] exp(R(x)),  x0^2 = 2m/Np^2.
  K2  theta <= S1 := sum_j r_j (2/Np)^j (n)_(j/2)
  K3  S1 - 1 <= ((m-2)/m) (S2 - 1),  S2 := sum_{j<=m} r_j x0^j
  K4  S2 <= sum_{i<=m/4} R(x0)^i / i!     (a lower bound of exp(R(x0)))
  K5  R(x0) <= Rbar := 2m^2/(3Np) + m^2/(12Np^2) + crude tail
  K6  [N >= 4m^2, m >= 6] crude tail <= 5.5 m^3/Np^2             (Lemma A.4)
  K7  [N >= 4m^2] ((m-2)/m) Rbar2/(1 - Rbar2/2) <= (4/5) m^2/N and
        <= rho (1 + 2.2 m^2/N), Rbar2 = 2m^2/(3Np) + m^2/(12Np^2) + 5.5 m^3/Np^2

SHARP BOUND (Theorem A.8: TV <= rho for N >= 4m^2), with
  p1 = 1-2/m, p2 = p1 (1-4/m), p3 = p2 (1-6/m),
  A4 = f_4 x0^4, A6 = f_6 x0^6, T8 = sum_{k>=8} f_k x0^k:
  H1  S1 <= 1 + p1 A4 + p2 A6 + p3 sum_{8<=j<=m} r_j x0^j
  H2  A4 = (2m^2/(3Np)) (1 + 1/(8Np)),
      A6 = (4m^3/(3Np^2)) (1 + 1/(3Np) + 1/(240Np^2))     (h(4,6), h(3,6), h(2,6))
  H3  [N >= 4m^2, m >= 8] T8 <= crude T8 <= 74 m^4/Np^3              (Lemma A.7)
  H4  [N >= 4m^2] p1 A4 + p2 A6 + p3 (T8bar + (Rb^2/2)/(1-Rb/3)) <= rho + rho^2,
      T8bar = 74 m^4/Np^3, Rb = A4 + A6 + T8bar   (closed forms, also m <= 3000)
  H5  [N >= 4m^2] TV <= rho   (exact TV)

ARITHMETIC OF THE COROLLARIES for large m (no exact TV needed): F6, F8 with
the closed forms, and K7, for even m up to 3000 at N = 2m^2, 2m^2+1, 3m^2,
4m^2, 4m^2+1, 5m^2, 10m^2, 1000m^2; the table of P2(2m^2, m) for m <= 18 used
in the proof of Theorem 6.5; monotonicity of N*P2(N,m) in N.

LEMMA 6.2 and SERIES LEMMA (Lemma A.3): b_6 = 18/5, the ratio formula (6.1),
b_{k+2}/b_k < 54.6 (k+1)/16, lambda_k = b_k (4k-2)^(3-k/2), ratio bounds.

A7 (conditional comparison, Section 11): the Dubrovin-Yang-Zagier majorant
h(v,2v-2+2g) <= (2v-2+2g)! v^(v-3) b_v^g / g!, b_v = (v^3-v)/36, imported by
S-SPARSE-OLD, is checked against the exact h table (empirical), and the bound
it yields for TV(U,D) is tabulated.

Floating-point columns in the output are for reading only.
"""
import json
import sys
import time
from fractions import Fraction
from math import comb, expm1, factorial

import lib_exact as L

MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 60
t0 = time.time()


def note(msg):
    print(f"[{time.time() - t0:7.1f}s] {msg}", flush=True)


cc = L.ConnectedCounts(L.W_char)
_fact = [factorial(i) for i in range(0, 4 * MMAX + 10)]


def rising(x, j):
    r = 1
    for i in range(j):
        r *= (x + i)
    return r


def a_exact(v, k):
    return Fraction(cc.h(v, k), _fact[v] * _fact[k])


support_cache = {}


def W_exact(N, m):
    """|Omega(N,m)| for any N >= 0 (support polynomial; conventions for N <= 1)."""
    if m == 0:
        return 1
    if N <= 1 or m % 2:
        return 0
    if m not in support_cache:
        support_cache[m] = L.exact_support_counts(m, L.W_char)
    return L.W_from_support(N, support_cache[m])


# ------------------------------------------------------------------ main proof
def first_moment(N, m):
    n = m // 2
    Np = N - m + 1
    M1 = Fraction(0)
    M1_q2 = Fraction(0)
    tail_crude = Fraction(0)
    for q in range(2, n + 1):
        pref = Fraction(4 ** q * L.falling(n, q), _fact[2 * q] * rising(Np, 2 * q))
        ex = sum(comb(N, v) * cc.h(v, 2 * q) for v in range(2, q + 2))
        M1 += pref * ex
        if q == 2:
            M1_q2 = pref * ex
        else:
            tail_crude += pref * sum(comb(N, v) * comb(v, 2) ** (2 * q - 1) for v in range(2, q + 2))
    return M1, M1_q2, tail_crude


def closed_P2(N, m):
    """(lead, tail2, rbar) of the closed form of Theorem 6.5 / Lemma 6.3;
    tail2 is None when m >= 6 and rbar >= 1 (bound not available)."""
    Np = N - m + 1
    rho = Fraction(2 * m * (m - 2), 3 * Np)
    lead = rho * Fraction(N, N - m + 2) ** 3
    if m < 6:
        return lead, Fraction(0), None
    z = Fraction(m * N, Np * Np)
    eta = Fraction(m // 2 + 1, N)
    rbar = Fraction(546, 640) * z * Fraction((m + 1) ** 2, m)
    if rbar >= 1:
        return lead, None, rbar
    tail2 = Fraction(36, 10) * m * (m - 2) * (m - 4) * Fraction(N, Np) ** 4 / (Np * Np * (1 - eta) * (1 - rbar))
    return lead, tail2, rbar


def incidence_ok(N, m):
    n = m // 2
    Np = N - m + 1
    Wm = W_exact(N, m)
    for q in range(1, n + 1):
        lhs_common = comb(m, 2 * q) * L.double_factorial_odd(2 * q - 1) * rising(Np, 2 * q)
        for v in range(0, q + 2):
            if v > N:
                continue
            if W_exact(N - v, m - 2 * q) * lhs_common > comb(n, q) * Wm * 2 ** q:
                return False
    return True


# ------------------------------------------------------------------ second proof
def R_coeffs(m, Np):
    co = {}
    for k in range(4, m + 1, 2):
        co[k] = sum(a_exact(v, k) * Np ** v for v in range(2, k // 2 + 2))
    return co


def exp_coeffs(co, m):
    r = [Fraction(0)] * (m + 1)
    r[0] = Fraction(1)
    for j in range(2, m + 1, 2):
        s = Fraction(0)
        for i in range(4, j + 1, 2):
            if i in co:
                s += i * co[i] * r[j - i]
        r[j] = s / j
    return r


def cell(N, m):
    n = m // 2
    Np = N - m + 1
    W = W_exact(N, m)
    A = L.size_A(N, m)
    theta = Fraction(W, A)
    TV = 1 - Fraction(A, W)
    rho = Fraction(2 * m * (m - 2), 3 * Np)
    in_range = N >= 4 * m * m
    chk = {}
    # ---- main proof
    M1, M1_q2, tail1 = first_moment(N, m)
    M1bar = M1_q2 + tail1
    chk["F0"] = theta >= 1 + rho
    chk["F1"] = TV <= M1
    chk["F2"] = incidence_ok(N, m)
    chk["F3"] = M1 <= M1bar
    lead_closed, tail2, rbar = closed_P2(N, m)
    tail_closed = Fraction(63 * m * (m - 2) * max(m - 4, 0), 10 * Np * Np)
    P = lead_closed + tail_closed
    P2 = None if tail2 is None else lead_closed + tail2
    if m >= 4:
        chk["F4"] = M1_q2 <= lead_closed
    if P2 is not None:
        chk["F5"] = (tail1 <= tail2) and (TV <= P2)
    if N >= 2 * m * m:
        chk["F8"] = (P2 is not None) and (P2 <= Fraction(m * m, N))
    if in_range:
        chk["F6"] = (tail2 <= tail_closed) and (TV <= P) and (P <= rho * (1 + Fraction(14 * m, N))) \
            and (P <= Fraction(3 * m * m, 4 * N))
        if m >= 4:
            chk["F7b"] = TV >= Fraction(4 * m * m, 13 * N)
    if m >= 4:
        chk["F7a"] = TV >= Fraction(m * m, 3 * N + m * m)
    # ---- second proof
    co = R_coeffs(m, Np)
    r = exp_coeffs(co, m)
    S1 = sum(r[j] * Fraction(2, Np) ** j * L.falling(n, j // 2) for j in range(0, m + 1, 2))
    x0sq = Fraction(2 * m, Np * Np)
    S2 = sum(r[j] * x0sq ** (j // 2) for j in range(0, m + 1, 2))
    Rx0 = sum(c * x0sq ** (k // 2) for k, c in co.items())
    expR_lower = sum(Rx0 ** i / _fact[i] for i in range(0, m // 4 + 1))
    tail2 = Fraction(0)
    for k in range(6, m + 1, 2):
        tail2 += sum(Fraction(comb(v, 2) ** (k - 1) * (2 * m) ** (k // 2), _fact[v] * _fact[k] * Np ** (k - v))
                     for v in range(2, k // 2 + 2))
    Rbar = Fraction(2 * m * m, 3 * Np) + Fraction(m * m, 12 * Np * Np) + tail2
    chk["K2"] = theta <= S1
    chk["K3"] = S1 - 1 <= Fraction(m - 2, m) * (S2 - 1)
    chk["K4"] = S2 <= expR_lower
    chk["K5"] = Rx0 <= Rbar
    if in_range and m >= 6:
        chk["K6"] = tail2 <= Fraction(55 * m ** 3, 10 * Np * Np)
    # ---- sharp bound (Theorem A.8)
    p1 = Fraction(m - 2, m)
    p2 = p1 * Fraction(max(m - 4, 0), m)
    p3 = p2 * Fraction(max(m - 6, 0), m)
    A4 = co[4] * x0sq ** 2 if 4 in co else Fraction(0)
    A6 = co[6] * x0sq ** 3 if 6 in co else Fraction(0)
    T8 = sum(c * x0sq ** (k // 2) for k, c in co.items() if k >= 8)
    S3 = 1 + p1 * A4 + p2 * A6 + p3 * sum(r[j] * x0sq ** (j // 2) for j in range(8, m + 1, 2))
    chk["H1"] = S1 <= S3
    if m >= 4:
        h2 = (A4 == Fraction(2 * m * m, 3 * Np) * (1 + Fraction(1, 8 * Np)))
        if m >= 6:
            h2 = h2 and (A6 == Fraction(4 * m ** 3, 3 * Np * Np) * (1 + Fraction(1, 3 * Np) + Fraction(1, 240 * Np * Np)))
        chk["H2"] = h2
    T8_crude = Fraction(0)
    for k in range(8, m + 1, 2):
        T8_crude += sum(Fraction(comb(v, 2) ** (k - 1) * (2 * m) ** (k // 2), _fact[v] * _fact[k] * Np ** (k - v))
                        for v in range(2, k // 2 + 2))
    if in_range:
        T8bar = Fraction(74 * m ** 4, Np ** 3) if m >= 8 else Fraction(0)
        if m >= 8:
            chk["H3"] = (T8 <= T8_crude) and (T8_crude <= T8bar)
        Rb3 = A4 + A6 + T8bar
        chk["H4"] = p1 * A4 + p2 * A6 + p3 * (T8bar + (Rb3 * Rb3 / 2) / (1 - Rb3 / 3)) <= rho + rho * rho
        chk["H5"] = TV <= rho
    fR, fRbar = float(Rx0), float(Rbar)
    rec = {
        "N": N, "m": m,
        "TV_exact": f"{TV.numerator}/{TV.denominator}" if TV.denominator < 10 ** 40 else None,
        "TV": float(TV),
        "N_TV": float(N * TV),
        "N_TV_over_m2": float(N * TV / (m * m)),
        "rho": float(rho),
        "TV_over_rho": float(TV / rho) if rho else None,
        "lower_rho_over_1p_rho": float(rho / (1 + rho)),
        "M1_exact_h": float(M1),
        "M1_crude_tail": float(M1bar),
        "M1_over_rho": float(M1 / rho) if rho else None,
        "P_closed_form": float(P) if in_range else None,
        "P2_closed_form": float(P2) if P2 is not None else None,
        "second_proof_bound_exact_h": (m - 2) / m * expm1(fR) if fR < 700 else None,
        "second_proof_bound_crude": (m - 2) / m * expm1(fRbar) if fRbar < 700 else None,
        "in_range_N_ge_4m2": in_range,
        "checks": chk,
        # empirical explorations (not theorems)
        "emp_TV_le_rho": bool(TV <= rho),
        "emp_TV_le_2m2_over_3N": bool(TV <= Fraction(2 * m * m, 3 * N)),
    }
    return rec, chk


def N_list(m):
    base = {m, m + 1, m + 2, 2 * m, max(m, m * m // 2), m * m, 2 * m * m - 1, 2 * m * m, 2 * m * m + 1,
            3 * m * m, 4 * m * m - 1,
            4 * m * m, 4 * m * m + 1, 5 * m * m, 8 * m * m, 16 * m * m, 64 * m * m, 1000 * m * m,
            10 ** 6 * m * m, 2 ** 32, 2 ** 64, 2 ** 128}
    return sorted(x for x in base if x >= m)


out = {"script": "check_tv_bounds.py", "python": sys.version.split()[0], "MMAX": MMAX}
all_ok = True
fails = []

# ---- E2-style small grid: exact TV for 2 <= N <= 12, even m <= 12, N >= m
small = {}
for m in range(2, 13, 2):
    for N in range(m, 13):
        W = L.W_char(N, m)
        assert W == L.W_cycle_dp(N, m) == W_exact(N, m)
        TV = 1 - Fraction(L.size_A(N, m), W)
        small[f"{N},{m}"] = {"TV": f"{TV.numerator}/{TV.denominator}", "TV_float": float(TV),
                             "N_TV": float(N * TV)}
out["small_grid_exact_TV"] = small
note("small grid done")

# ---- main grid with all checks
cells = []
for m in range(2, MMAX + 1, 2):
    for N in N_list(m):
        rec, chk = cell(N, m)
        cells.append(rec)
        for k, v in chk.items():
            if not v:
                all_ok = False
                fails.append((N, m, k))
    for N in (m, 4 * m * m, 2 ** 64):
        if m <= 24 or N == 4 * m * m:
            if W_exact(N, m) != L.W_cycle_dp(N, m):
                all_ok = False
                fails.append((N, m, "W cross-check"))
    note(f"m={m} done; fails so far={len(fails)}")
out["grid"] = cells
out["fails"] = fails

# ---- dense scan for small m: every N from m to 6 m^2
dense_fail = []
dense_stats = {}
for m in range(2, min(MMAX, 16) + 1, 2):
    worst_ratio, worst_at, worst_tvrho, worst_m1 = 0.0, None, 0.0, 0.0
    prev_NP2 = None
    for N in range(m, 6 * m * m + 1):
        W = W_exact(N, m)
        TV = 1 - Fraction(L.size_A(N, m), W)
        Np = N - m + 1
        rho = Fraction(2 * m * (m - 2), 3 * Np)
        M1, M1_q2, tail1 = first_moment(N, m)
        if not (TV >= rho / (1 + rho)):
            dense_fail.append((N, m, "lower"))
        if not (TV <= M1):
            dense_fail.append((N, m, "first moment"))
        lead_c, tail2, rbar = closed_P2(N, m)
        if tail2 is not None:
            P2 = lead_c + tail2
            if not (M1 <= P2):
                dense_fail.append((N, m, "P2"))
            if N >= 2 * m * m and not (P2 <= Fraction(m * m, N)):
                dense_fail.append((N, m, "Theorem 6.5"))
            if prev_NP2 is not None and N * P2 > prev_NP2:
                dense_fail.append((N, m, "monotonicity of N*P2"))
            prev_NP2 = N * P2
        elif N >= 2 * m * m:
            dense_fail.append((N, m, "P2 undefined in range"))
        if N >= 4 * m * m:
            P = rho * Fraction(N, N - m + 2) ** 3 + Fraction(63 * m * (m - 2) * max(m - 4, 0), 10 * Np * Np)
            if not (M1 <= P and TV <= Fraction(3 * m * m, 4 * N) and TV <= rho * (1 + Fraction(14 * m, N))):
                dense_fail.append((N, m, "range bounds"))
            if not (TV <= rho):
                dense_fail.append((N, m, "sharp bound"))
        ratio = float(N * TV / (m * m))
        if ratio > worst_ratio:
            worst_ratio, worst_at = ratio, N
        if m >= 4:
            worst_tvrho = max(worst_tvrho, float(TV / rho))
    dense_stats[str(m)] = {"max_N_TV_over_m2": worst_ratio, "argmax_N": worst_at,
                           "max_TV_over_rho": worst_tvrho, "N_range": [m, 6 * m * m]}
out["dense_scan"] = {"stats": dense_stats, "fails": dense_fail}
all_ok &= not dense_fail
note(f"dense scan done, fails={dense_fail}")

# ---- A4 table: N * TV against N for fixed m, with the limit (2/3) m (m-2)
a4 = {}
for m in range(2, min(MMAX, 20) + 1, 2):
    row = []
    for e in range(1, 13):
        N = max(m, 10 ** e)
        TV = 1 - Fraction(L.size_A(N, m), W_exact(N, m))
        row.append({"N": N, "N_TV": float(N * TV)})
    a4[str(m)] = {"limit_2m(m-2)/3": 2 * m * (m - 2) / 3, "rows": row}
out["A4_N_times_TV"] = a4

# ---- arithmetic of the corollaries for large m (closed forms only)
cor_fail = []
worst_P_over_m2N = Fraction(0)
worst_P_rel = Fraction(0)
worst_K7 = Fraction(0)
worst_P2_2m2 = Fraction(0)
worst_tail_const = Fraction(0)
worst_sharp = Fraction(0)
table_P2 = {}
for m in list(range(4, 400, 2)) + list(range(400, 3001, 50)):
    for N in (2 * m * m, 2 * m * m + 1, 3 * m * m):
        lead_c, tail2, rbar = closed_P2(N, m)
        if tail2 is None or lead_c + tail2 > Fraction(m * m, N):
            cor_fail.append((N, m, "F8"))
        else:
            worst_P2_2m2 = max(worst_P2_2m2, (lead_c + tail2) * N / (m * m))
        if N == 2 * m * m and m <= 20:
            table_P2[str(m)] = {"N": N, "P2": float(lead_c + tail2), "lead": float(lead_c), "tail2": float(tail2),
                                "rbar": float(rbar) if rbar is not None else None,
                                "P2_le_1/2": bool(lead_c + tail2 <= Fraction(1, 2))}
        if m >= 20:
            # the analytic estimates in the proof of Theorem 6.5 for m >= 20
            Np = N - m + 1
            ok = (Fraction(N, Np) <= Fraction(800, 781)) and (Fraction(m // 2 + 1, N) <= Fraction(11, 800)) \
                and (rbar <= Fraction(49505, 100000)) and (lead_c <= Fraction(73397, 100000) * Fraction(m * m, N)) \
                and (tail2 <= Fraction(2088, 10000) * Fraction(m * m, N))
            if not ok:
                cor_fail.append((N, m, "Theorem 6.5 analytic part"))
    for N in (4 * m * m, 4 * m * m + 1, 5 * m * m, 10 * m * m, 1000 * m * m):
        Np = N - m + 1
        # sharp bound, closed forms (Theorem A.8)
        t_ = Fraction(m * m, Np)
        R1_ = 2 * t_ / 3
        rho_ = Fraction(m - 2, m) * R1_
        A4_ = R1_ * (1 + Fraction(1, 8 * Np))
        A6_ = Fraction(4 * m ** 3, 3 * Np * Np) * (1 + Fraction(1, 3 * Np) + Fraction(1, 240 * Np * Np)) if m >= 6 else Fraction(0)
        T8_ = Fraction(74 * m ** 4, Np ** 3) if m >= 8 else Fraction(0)
        Rb_ = A4_ + A6_ + T8_
        q1 = Fraction(m - 2, m)
        q2 = q1 * Fraction(max(m - 4, 0), m)
        q3 = q2 * Fraction(max(m - 6, 0), m)
        lhs_ = q1 * A4_ + q2 * A6_ + q3 * (T8_ + (Rb_ * Rb_ / 2) / (1 - Rb_ / 3))
        Y_ = (lhs_ - rho_) / (q1 * t_ * t_)
        if not (lhs_ <= rho_ + rho_ * rho_ and Y_ <= Fraction(4, 9) * q1):
            cor_fail.append((N, m, "H4"))
        worst_sharp = max(worst_sharp, Y_ / (Fraction(4, 9) * q1))
        lead_c, tail2, rbar = closed_P2(N, m)
        if tail2 is None or tail2 > Fraction(63 * m * (m - 2) * max(m - 4, 0), 10 * Np * Np):
            cor_fail.append((N, m, "F6 tail"))
        if m >= 6:
            worst_tail_const = max(worst_tail_const, tail2 * Np * Np / (m * (m - 2) * (m - 4)))
            if not (rbar <= Fraction(3167, 10000)):
                cor_fail.append((N, m, "rbar"))
        rho = Fraction(2 * m * (m - 2), 3 * Np)
        P = rho * Fraction(N, N - m + 2) ** 3 + Fraction(63 * m * (m - 2) * max(m - 4, 0), 10 * Np * Np)
        s = Fraction(m * m, N)
        if not (P <= rho * (1 + Fraction(14 * m, N)) and P <= Fraction(3, 4) * s
                and P <= rho * (1 + Fraction(22, 10) * s)):
            cor_fail.append((N, m, "F6"))
        worst_P_over_m2N = max(worst_P_over_m2N, P / s)
        worst_P_rel = max(worst_P_rel, (P / rho - 1) / Fraction(m, N))
        Rb = Fraction(2 * m * m, 3 * Np) + Fraction(m * m, 12 * Np * Np) + \
            (Fraction(55 * m ** 3, 10 * Np * Np) if m >= 6 else 0)
        B2 = Fraction(m - 2, m) * Rb / (1 - Rb / 2)
        if not (B2 <= Fraction(4, 5) * s and B2 <= rho * (1 + Fraction(22, 10) * s)):
            cor_fail.append((N, m, "K7"))
        worst_K7 = max(worst_K7, B2 / s)
out["corollary_arithmetic"] = {
    "m_values": "even 4..398, then 400..3000 step 50", "N_values": "4m^2, 4m^2+1, 5m^2, 10m^2, 1000m^2",
    "fails": cor_fail,
    "max_P_over_(m^2/N)": float(worst_P_over_m2N),
    "max_(P/rho-1)/(m/N)": float(worst_P_rel),
    "max_second_proof_bound_over_(m^2/N)": float(worst_K7),
    "max_P2_over_(m^2/N)_on_N_in_{2m^2,2m^2+1,3m^2}": float(worst_P2_2m2),
    "max_tail2_Np^2/(m(m-2)(m-4))_on_N>=4m^2": float(worst_tail_const),
    "sharp_bound_max_Y_over_(4/9)(1-2/m)": float(worst_sharp),
    "table_P2_at_N=2m^2": table_P2,
}
all_ok &= not cor_fail
note(f"corollary arithmetic done, fails={cor_fail}")

# ---- crude first-moment bound M1bar on a wider range (computer-assisted, finite set of m)
def M1bar_only(N, m):
    n = m // 2
    Np = N - m + 1
    tot = Fraction(0)
    for q in range(2, n + 1):
        pref = Fraction(4 ** q * L.falling(n, q), factorial(2 * q) * rising(Np, 2 * q))
        if q == 2:
            ex = 24 * comb(N, 3) + comb(N, 2)
        else:
            ex = sum(comb(N, v) * comb(v, 2) ** (2 * q - 1) for v in range(2, q + 2))
        tot += pref * ex
    return tot


mono_ok = True
for m in range(4, min(MMAX, 14) + 1, 2):
    prev_val = None
    for N in range(m, 6 * m * m + 1):
        val = N * M1bar_only(N, m)
        if prev_val is not None and val > prev_val:
            mono_ok = False
        prev_val = val
wide = {}
wide_ok = True
for label, num, den in (("5/4", 5, 4), ("2", 2, 1)):
    worst, worst_m = Fraction(0), None
    for m in range(4, 201, 2):
        N = -(-num * m * m // den)          # ceil(num m^2 / den)
        ratio = M1bar_only(N, m) * N / (m * m)
        if ratio > worst:
            worst, worst_m = ratio, m
        if ratio > 1:
            wide_ok = False
    wide[label] = {"N": f"ceil({label} m^2)", "m_range": "even 4..200",
                   "max_M1bar_over_(m^2/N)": float(worst), "argmax_m": worst_m}
out["wider_range_computer_assisted"] = {
    "N_times_M1bar_nonincreasing_in_N_(m<=14,N<=6m^2)": mono_ok,
    "M1bar_le_m2_over_N": wide_ok, "tables": wide,
    "note": "M1bar(N,m) >= TV is proved for every (N,m); N*M1bar is non-increasing in N (proved); "
            "so TV <= m^2/N for all N >= ceil(5m^2/4) for each even m in 4..200 (finite, computer-assisted)",
}
all_ok &= mono_ok and wide_ok
note(f"wider range done: {wide}")

# ---- series lemma constants: b_k, lambda_k = b_k (4k-2)^(3-k/2)
bk = {}
lam = {}
lam_sum = Fraction(0)
ratio_ok = True
E4 = Fraction(5459815004, 10 ** 8)        # e^4 = 54.598150033... < 54.59815004
prev = None
for k in range(6, 402, 2):
    u = k // 2 + 1
    b = Fraction(2 ** (k // 2) * comb(u, 2) ** (k - 1), factorial(u) * factorial(k))
    l = b / Fraction(4 * k - 2) ** (k // 2 - 3)
    if k <= 20:
        bk[str(k)] = float(b)
        lam[str(k)] = float(l)
    lam_sum += l
    if prev is not None:
        kp, bp, lp = prev
        exact_ratio = Fraction(kp + 4, kp) ** (kp - 1) * (kp + 2) * (kp + 4) / (16 * (kp + 1))
        if b / bp != exact_ratio or not exact_ratio < E4 * kp * (kp + 2) / (16 * (kp + 1)) \
                or not exact_ratio < Fraction(546, 160) * (kp + 1):
            ratio_ok = False
        if kp >= 12 and not (l / lp <= Fraction(548, 1000)):
            ratio_ok = False
    prev = (k, b, l)
out["series_lemma"] = {
    "b_k": bk, "lambda_k": lam,
    "b_6_is_18/5": Fraction(2 ** 3 * comb(4, 2) ** 5, factorial(4) * factorial(6)) == Fraction(18, 5),
    "partial_sum_lambda_6..400": float(lam_sum),
    "partial_sum_below_5.3": bool(lam_sum < Fraction(53, 10)),
    "ratio_identity_and_bounds_ok_6..400": ratio_ok,
}
all_ok &= ratio_ok and (lam_sum < Fraction(53, 10))

# ---- A7: DYZ majorant imported by S-SPARSE-OLD, checked on the exact table (empirical)
dyz_ok = True
dyz_cells = 0
dyz_worst = Fraction(0)
for v in range(2, MMAX // 2 + 2):
    for k in range(2 * v - 2, MMAX + 1, 2):
        g = (k - 2 * v + 2) // 2
        bv = Fraction(v ** 3 - v, 36)
        maj = Fraction(_fact[k] * v ** v, v ** 3) * bv ** g / _fact[g]
        hv = cc.h(v, k)
        dyz_cells += 1
        if hv > maj:
            dyz_ok = False
        dyz_worst = max(dyz_worst, Fraction(hv) / maj)


def dyz_bound(N, m):
    """sum over (v,g) != (2,0) of C(N,v) v^(v-3) b_v^g/g! 4^q (n)_q / D^(2q), q = v-1+g
    (S-SPARSE-OLD eqs (1),(3),(4) with the sharper first form of (4))."""
    n = m // 2
    D = N - m + 1
    tot = Fraction(0)
    for v in range(2, n + 2):
        bv = Fraction(v ** 3 - v, 36)
        for g in range(0, n - v + 2):
            if (v, g) == (2, 0):
                continue
            q = v - 1 + g
            tot += comb(N, v) * Fraction(v ** v, v ** 3) * bv ** g / _fact[g] * 4 ** q * L.falling(n, q) / Fraction(D) ** (2 * q)
    return tot


a7_rows = []
a7_ok = True
for m in range(4, min(MMAX, 40) + 1, 2):
    for mult_num, mult_den in ((1, 2), (1, 1), (2, 1), (4, 1), (16, 1), (1000, 1)):
        N = m * m * mult_num // mult_den
        if N < m:
            continue
        TV = 1 - Fraction(L.size_A(N, m), W_exact(N, m))
        S = dyz_bound(N, m)
        if TV > S:
            a7_ok = False
        a7_rows.append({"N": N, "m": m, "N_over_m2": mult_num / mult_den, "TV": float(TV),
                        "dyz_union_bound": float(S), "dyz_bound_over_(m^2/N)": float(S * N / (m * m))})
out["A7_conditional_comparison"] = {
    "dyz_majorant_holds_on_table": dyz_ok, "cells": dyz_cells, "max_h_over_majorant": float(dyz_worst),
    "TV_below_dyz_union_bound_on_rows": a7_ok, "rows": a7_rows,
    "note": "empirical check of an imported inequality; the conditional bound is not used by any proved claim",
}
all_ok &= dyz_ok and a7_ok

out["all_ok"] = bool(all_ok)
out["seconds"] = round(time.time() - t0, 1)
with open("out_tv.json", "w") as fh:
    json.dump(out, fh, indent=1, sort_keys=True)
note(f"ALL OK = {all_ok}; fails={fails}")
sys.exit(0 if all_ok else 1)
