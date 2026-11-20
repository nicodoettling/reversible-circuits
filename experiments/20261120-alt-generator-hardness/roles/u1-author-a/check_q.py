#!/usr/bin/env python3
"""Exact checks for claim A3: the matching law Q(N,m) against U(N,m) and D(N,m).

Run:  python3 -B check_q.py            (writes out_q.json)

Q(N,m): uniform perfect matching mu of the positions {1..m}, an independent
uniform transposition tau(p) for every matched pair p, word w_i = tau(pair of i).
The sample space of Q is the set of all (mu, tau); it has (m-1)!! M^(m/2)
equally likely elements, M = C(N,2).

Two exact methods:

 L  (literal)  enumerate every (mu, tau) for small cells.
 P  (pattern)  classify (mu, tau) by the coincidence pattern of the 2n = m
               endpoints of the n transpositions.  A pattern is a set partition
               of the 2n endpoint slots in which the two slots of one
               transposition lie in different blocks; a pattern with b blocks
               is realised by (N)_b ordered point choices, and every tuple tau
               corresponds to exactly 2^n slot assignments.  All statistics used
               below are invariant under relabelling the points, so the number
               of (mu, tau) with a given statistic is
                    sum_patterns [statistic] (N)_b / 2^n,
               a polynomial in N.  This gives exact values for every N.
 L and P are compared on all literal cells.

Quantities (exact rationals): Q(Omega^c), Q(A), TV(Q,D), TV(U,Q).

Checks (the statements are proved in proof-a.md, Section 8):
  Q1  the number of (mu, tau) producing a given word w is prod_t (c_t(w)-1)!!
      (literal dictionary of words in the literal cells; divisibility of the
      profile counts everywhere)
  Q2  Q(A) = q_A = (N)_m / (N(N-1))^(m/2),  TV(Q,D) = 1 - q_A,
      1 - q_A <= m(m-2)(2N-1) / (4N(N-1))
  Q3  crossing lemma: if the letters of every two crossing matched pairs
      commute then the word is an identity word
  Q4  E1 (1 - m(m-2)(2N-3)/(4N(N-1))) <= Q(Omega^c) <= E1,
      E1 = m(m-2)(N-2) / (6N(N-1));  equality for m = 4
  Q5  Q(Omega^c) <= TV(U,Q) <= TV(U,D) + 1 - q_A                    (N >= m)
  Q6  TV(U,Q) <= Q(Omega^c) + max(TV(U,D) - (1-q_A), 0)/q_A
                 + m(m-2)/(4N(N-1))                                 (N >= m)
  Q7  TV(U,Q) >= (rho/2) (1 - TV(U,D)),  rho = 2m(m-2)/(3(N-m+1))   (N >= m)
  Q8  for N >= 4 m^2, m >= 4:
        (m(m-2)/(3N)) (1 - (3/4) m^2/N) <= TV(U,Q) <= (m(m-2)/(3N)) (1 + 6.8 m^2/N)
Statement labels: Q1 = Lemma 8.1, Q2 = Proposition 8.2, Q3 = Lemma 8.3,
Q4 = Proposition 8.4, Q5-Q8 = Theorem 8.6 (a)-(d).
"""
import json
import sys
import time
from fractions import Fraction
from itertools import product
from math import comb

import lib_exact as L

t0 = time.time()


def note(msg):
    print(f"[{time.time() - t0:7.1f}s] {msg}", flush=True)


def dfo(n):
    return L.double_factorial_odd(n)


def matchings(points):
    """All perfect matchings of the list ``points`` as tuples of pairs."""
    if not points:
        yield ()
        return
    a = points[0]
    for i in range(1, len(points)):
        b = points[i]
        rest = points[1:i] + points[i + 1:]
        for mt in matchings(rest):
            yield ((a, b),) + mt


def crossing(p, q):
    (a, b), (c, d) = p, q
    return (a < c < b < d) or (c < a < d < b)


def commute(s, t):
    return s == t or not (set(s) & set(t))


def statistic(mu, tau, npts):
    """(is identity, multiplicity profile, in A, crossing-lemma violated)."""
    n = len(mu)
    m = 2 * n
    w = [None] * m
    for idx, (a, b) in enumerate(mu):
        w[a] = tau[idx]
        w[b] = tau[idx]
    ident = L.is_identity_word(w, npts)
    cnt = {}
    for t in tau:
        cnt[t] = cnt.get(t, 0) + 2
    profile = tuple(sorted(cnt.values()))
    isA = False
    if len(cnt) == n:
        pts = [x for t in cnt for x in t]
        isA = len(pts) == len(set(pts))
    viol = False
    if not ident:
        viol = all(commute(tau[i], tau[j]) for i in range(n) for j in range(i + 1, n)
                   if crossing(mu[i], mu[j]))
    return ident, profile, isA, viol


# ------------------------------------------------------------ method L
def literal_counts(N, m):
    T = L.transpositions(N)
    n = m // 2
    counts = {}
    words = {}
    for mu in matchings(list(range(m))):
        for tau in product(T, repeat=n):
            key = statistic(mu, tau, N)
            counts[key] = counts.get(key, 0) + 1
            w = [None] * m
            for idx, (a, b) in enumerate(mu):
                w[a] = tau[idx]
                w[b] = tau[idx]
            w = tuple(w)
            words[w] = words.get(w, 0) + 1
    q1 = True
    for w, c in words.items():
        cnt = {}
        for t in w:
            cnt[t] = cnt.get(t, 0) + 1
        pred = 1
        for c2 in cnt.values():
            pred *= dfo(c2 - 1)
        if pred != c:
            q1 = False
    return counts, q1, len(words)


# ------------------------------------------------------------ method P
def slot_patterns(n):
    """Restricted growth strings on 2n slots (slot 2i, 2i+1 = endpoints of
    transposition i) with different labels on the two slots of a transposition."""
    def rec(prefix, mx):
        k = len(prefix)
        if k == 2 * n:
            yield tuple(prefix), mx + 1
            return
        for lab in range(mx + 2):
            if k % 2 == 1 and lab == prefix[-1]:
                continue
            prefix.append(lab)
            yield from rec(prefix, max(mx, lab))
            prefix.pop()
    yield from rec([], -1)


_pattern_tables = {}


def pattern_table(m):
    """{statistic: {b: number of (mu, pattern) with b blocks}}."""
    if m in _pattern_tables:
        return _pattern_tables[m]
    n = m // 2
    table = {}
    mus = list(matchings(list(range(m))))
    for labels, b in slot_patterns(n):
        tau = tuple((min(labels[2 * i], labels[2 * i + 1]), max(labels[2 * i], labels[2 * i + 1]))
                    for i in range(n))
        for mu in mus:
            key = statistic(mu, tau, b)
            d = table.setdefault(key, {})
            d[b] = d.get(b, 0) + 1
    _pattern_tables[m] = table
    return table


def pattern_counts(N, m):
    n = m // 2
    counts = {}
    for key, d in pattern_table(m).items():
        tot = sum(c * L.falling(N, b) for b, c in d.items())
        q, r = divmod(tot, 2 ** n)
        assert r == 0
        if q:
            counts[key] = q
    return counts


# ------------------------------------------------------------ evaluation
def evaluate(N, m, counts):
    n = m // 2
    M = comb(N, 2)
    total = dfo(m - 1) * M ** n
    assert sum(counts.values()) == total
    q0 = Fraction(1, total)
    n_nonid = sum(c for (ident, _, _, _), c in counts.items() if not ident)
    n_A = sum(c for (_, _, isA, _), c in counts.items() if isA)
    viol = sum(c for (_, _, _, v), c in counts.items() if v)
    prof = {}
    for (ident, profile, _, _), c in counts.items():
        prof[(ident, profile)] = prof.get((ident, profile), 0) + c
    checks = {}
    q1 = True
    distinct = {}
    for (ident, profile), c in prof.items():
        mult = 1
        for c2 in profile:
            mult *= dfo(c2 - 1)
        d, r = divmod(c, mult)
        if r:
            q1 = False
        distinct[(ident, profile)] = (d, mult)
    checks["Q1_divisibility"] = q1
    Q_nonid = Fraction(n_nonid, total)
    Q_A = Fraction(n_A, total)
    W = L.W_cycle_dp(N, m)
    U = Fraction(1, W)
    tv_UQ = Q_nonid
    for (ident, profile), (d, mult) in distinct.items():
        if ident and mult * q0 > U:
            tv_UQ += d * (mult * q0 - U)
    ident_in_supp = sum(d for (ident, _), (d, _) in distinct.items() if ident)
    tv_alt = Fraction(W - ident_in_supp, W)
    for (ident, profile), (d, mult) in distinct.items():
        if ident and U > mult * q0:
            tv_alt += d * (U - mult * q0)
    checks["TV_two_ways_agree"] = (tv_alt == tv_UQ)
    E1 = Fraction(m * (m - 2) * (N - 2), 6 * N * (N - 1))
    low4 = E1 * (1 - Fraction(m * (m - 2) * (2 * N - 3), 4 * N * (N - 1)))
    checks["Q3_crossing_lemma"] = (viol == 0)
    checks["Q4"] = (low4 <= Q_nonid <= E1) and (m != 4 or Q_nonid == E1)
    checks["Q5_lower"] = Q_nonid <= tv_UQ
    rec = {
        "N": N, "m": m,
        "Q_nonidentity": f"{Q_nonid.numerator}/{Q_nonid.denominator}" if N < 10 ** 6 else None,
        "Q_nonidentity_float": float(Q_nonid),
        "E1_float": float(E1),
        "N_Q_nonidentity": float(N * Q_nonid),
        "TV_U_Q": f"{tv_UQ.numerator}/{tv_UQ.denominator}" if N < 10 ** 4 else None,
        "TV_U_Q_float": float(tv_UQ),
        "N_TV_U_Q": float(N * tv_UQ),
        "limit_N_TV_U_Q_=_m(m-2)/3": m * (m - 2) / 3,
        "limit_N_Q_nonidentity_=_m(m-2)/6": m * (m - 2) / 6,
        "Q_A_float": float(Q_A),
    }
    if N >= m:
        A = L.size_A(N, m)
        qA = Fraction(L.falling(N, m), (N * (N - 1)) ** n)
        tv_UD = 1 - Fraction(A, W)
        rho = Fraction(2 * m * (m - 2), 3 * (N - m + 1))
        tv_QD = 1 - Q_A
        checks["Q2"] = (Q_A == qA) and (1 - qA <= Fraction(m * (m - 2) * (2 * N - 1), 4 * N * (N - 1)))
        checks["Q5_upper"] = tv_UQ <= tv_UD + 1 - qA
        checks["Q6"] = tv_UQ <= Q_nonid + max(tv_UD - (1 - qA), 0) / qA + Fraction(m * (m - 2), 4 * N * (N - 1))
        checks["Q7"] = tv_UQ >= rho / 2 * (1 - tv_UD)
        if N >= 4 * m * m and m >= 4:
            P3 = Fraction(m * (m - 2), 3 * N)
            s = Fraction(m * m, N)
            checks["Q8"] = (P3 * (1 - Fraction(3, 4) * s) <= tv_UQ <= P3 * (1 + Fraction(68, 10) * s))
        rec.update({"TV_U_D_float": float(tv_UD), "TV_Q_D_float": float(tv_QD),
                    "TV_UQ_over_TV_UD": float(tv_UQ / tv_UD) if tv_UD else None,
                    "sign_W_minus_(m-1)!!M^n": (W > total) - (W < total)})
    else:
        checks["Q2"] = (Q_A == 0)
    rec["checks"] = checks
    return rec, all(checks.values())


out = {"script": "check_q.py", "python": sys.version.split()[0], "literal_cells": [], "pattern_cells": []}
all_ok = True

# ---- literal cells, compared with the pattern method
literal = [(N, 2) for N in range(2, 9)] + [(N, 4) for N in range(2, 21)] + \
          [(N, 6) for N in range(2, 10)] + [(N, 8) for N in range(2, 6)]
for (N, m) in literal:
    cl, q1, nwords = literal_counts(N, m)
    cp = pattern_counts(N, m)
    same = (cl == cp)
    rec, ok = evaluate(N, m, cl)
    rec["method"] = "literal"
    rec["agrees_with_pattern_method"] = same
    rec["Q1_literal_dictionary"] = q1
    rec["distinct_words_in_support"] = nwords
    rec["counts"] = {f"{'id' if i else 'nonid'}:{list(p)}:{'A' if a else '-'}": c
                     for (i, p, a, v), c in sorted(cl.items())}
    ok = ok and same and q1
    out["literal_cells"].append(rec)
    all_ok &= ok
    note(f"L N={N} m={m} Q(nonid)={rec['Q_nonidentity_float']:.6f} TV(U,Q)={rec['TV_U_Q_float']:.6f} ok={ok} "
         f"{[k for k, v in rec['checks'].items() if not v]}")

# ---- pattern cells (any N)
big = [100, 128, 256, 1000, 10 ** 4, 10 ** 6, 2 ** 32, 2 ** 64]
pattern = [(N, 2) for N in (2, 3, 10, 100)] + \
          [(N, 4) for N in list(range(2, 101)) + big] + \
          [(N, 6) for N in list(range(2, 41)) + [143, 144, 145, 200, 500] + big] + \
          [(N, 8) for N in list(range(2, 31)) + [64, 255, 257, 500] + big]
for (N, m) in sorted(set(pattern), key=lambda x: (x[1], x[0])):
    rec, ok = evaluate(N, m, pattern_counts(N, m))
    rec["method"] = "pattern"
    out["pattern_cells"].append(rec)
    all_ok &= ok
    if not ok or N in (4 * m * m, 2 ** 32):
        note(f"P N={N} m={m} N*Q(nonid)={rec['N_Q_nonidentity']:.6f} N*TV(U,Q)={rec['N_TV_U_Q']:.6f} ok={ok} "
             f"{[k for k, v in rec['checks'].items() if not v]}")

# ---- the 24 connected identity words of length 4 on 3 points
pat = {}
for w in L.identity_words_brute(3, 4):
    types, _, _ = L.component_types(w, 3)
    if types == ((3, 4),):
        cnt = {}
        for t in w:
            cnt[t] = cnt.get(t, 0) + 1
        key = str(sorted(cnt.values()))
        pat[key] = pat.get(key, 0) + 1
out["triangle_words_by_multiplicity"] = pat
all_ok &= (pat == {"[2, 2]": 12, "[1, 1, 2]": 12})

out["all_ok"] = bool(all_ok)
out["seconds"] = round(time.time() - t0, 1)
with open("out_q.json", "w") as fh:
    json.dump(out, fh, indent=1, sort_keys=True)
note(f"ALL OK = {all_ok}")
sys.exit(0 if all_ok else 1)
