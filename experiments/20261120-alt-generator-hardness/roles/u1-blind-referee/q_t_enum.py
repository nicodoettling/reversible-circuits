#!/usr/bin/env python3
"""E3 (Q law) and E5 (declared-trivial set T for transpositions), exact.

Q(N,m): uniform perfect matching mu of positions, i.i.d. uniform transposition
per pair, written at both positions.  T: words reducible to the empty word by
deleting adjacent equal letters and swapping adjacent disjoint letters.

Enumeration: pairs (mu, L) with L a canonical label sequence (points numbered
by first appearance; a label introducing two new points is {v,v+1}).  The
labeled objects spanning a fixed V-set number V!/2^d per canonical object,
d = number of labels introducing two new points.  An even-profile word w is
produced once per compatible matching, i.e. prod (mult-1)!! times.

T-membership criterion used here (proved in the report): w in T iff some
compatible matching is *strictly valid*: any two crossing pairs carry
disjoint transpositions.  Cross-checked against exhaustive rewriting (BFS)
on small (N,m).

Outputs, per even m <= MMAX, V-coefficients so that for every N
   X(N,m) = sum_V C(N,V) x(m,V).
Run: python3 -B q_t_enum.py -> q_t_enum.json
"""
import itertools
import json
import sys
import time
from fractions import Fraction
from math import comb, factorial

from common import omega_char, dfact, transpositions, is_identity_word, A_count

MMAX = 10


def matchings(m):
    def rec(rest):
        if not rest:
            yield []
            return
        a = rest[0]
        for i in range(1, len(rest)):
            b = rest[i]
            for mm in rec(rest[1:i] + rest[i + 1:]):
                yield [(a, b)] + mm
    return [sorted(mm) for mm in rec(list(range(m)))]


def label_sequences(npairs):
    """canonical label sequences: list of (labels tuple, v, d)."""
    res = []

    def rec(seq, v, d):
        if len(seq) == npairs:
            res.append((tuple(seq), v, d))
            return
        for a in range(v):
            for b in range(a + 1, v):
                rec(seq + [(a, b)], v, d)
        for a in range(v):
            rec(seq + [(a, v)], v + 1, d)
        rec(seq + [(v, v + 1)], v + 2, d + 1)
    rec([], 0, 0)
    return res


def crossing(p, q):
    (a, b), (c, d) = p, q
    return (a < c < b < d) or (c < a < d < b)


def compatible_matchings(word):
    """all perfect matchings of positions pairing equal letters."""
    pos = {}
    for i, t in enumerate(word):
        pos.setdefault(t, []).append(i)
    per_letter = []
    for t, ps in pos.items():
        if len(ps) % 2:
            return []
        per_letter.append(matchings_of(ps))
    out = []
    for combo in itertools.product(*per_letter):
        mm = sorted(p for part in combo for p in part)
        out.append(mm)
    return out


def matchings_of(ps):
    if not ps:
        return [[]]
    a = ps[0]
    res = []
    for i in range(1, len(ps)):
        for mm in matchings_of(ps[1:i] + ps[i + 1:]):
            res.append([(a, ps[i])] + mm)
    return res


def strictly_valid(word, mm):
    for i in range(len(mm)):
        for j in range(i + 1, len(mm)):
            if crossing(mm[i], mm[j]):
                s, t = word[mm[i][0]], word[mm[j][0]]
                if set(s) & set(t):
                    return False
    return True


def enumerate_m(m):
    npairs = m // 2
    mus = matchings(m)
    crosses = []
    for mu in mus:
        cr = [(i, j) for i in range(npairs) for j in range(i + 1, npairs) if crossing(mu[i], mu[j])]
        crosses.append(cr)
    labs = label_sequences(npairs)
    q = {}       # V -> # (mu, labeled seq) spanning V with identity word
    e = {}       # (V, profile) -> # labeled identity words with even profile
    tau = {}     # V -> # labeled T-words spanning V
    for L, v, d in labs:
        w8 = Fraction(factorial(v), 2 ** d)
        distinct = len(set(L)) == npairs
        mult = {}
        for t in L:
            mult[t] = mult.get(t, 0) + 2
        profile = tuple(sorted(mult.values(), reverse=True))
        ncompat = 1
        for x in mult.values():
            ncompat *= dfact(x - 1)
        disj = [[not (set(L[i]) & set(L[j])) for j in range(npairs)] for i in range(npairs)]
        for mu, cr in zip(mus, crosses):
            word = [None] * m
            for idx, (x, y) in enumerate(mu):
                word[x] = L[idx]
                word[y] = L[idx]
            p = list(range(v))
            for (a, b) in word:
                p[a], p[b] = p[b], p[a]
            if p != list(range(v)):
                # not an identity word; can it be valid? valid => identity, so no
                continue
            q[v] = q.get(v, 0) + w8
            e[(v, profile)] = e.get((v, profile), 0) + w8 / ncompat
            ok = all(disj[i][j] for (i, j) in cr)
            if ok:
                if distinct:
                    kval = 1
                else:
                    wt = tuple(word)
                    kval = sum(1 for mm in compatible_matchings(wt) if strictly_valid(wt, mm))
                tau[v] = tau.get(v, 0) + w8 / kval
    for dct in (q, e, tau):
        for key in dct:
            assert dct[key].denominator == 1, (m, key, dct[key])
            dct[key] = int(dct[key])
    return q, e, tau


# ------------------------------------------------------------ brute force
def rewriting_trivial(word):
    """exhaustive search over the rewriting system (definition of T)."""
    start = tuple(word)
    seen = {start}
    stack = [start]
    while stack:
        w = stack.pop()
        if not w:
            return True
        for i in range(len(w) - 1):
            s, t = w[i], w[i + 1]
            if s == t:
                nw = w[:i] + w[i + 2:]
            elif not (set(s) & set(t)):
                nw = w[:i] + (t, s) + w[i + 2:]
            else:
                continue
            if nw not in seen:
                seen.add(nw)
                stack.append(nw)
    return False


def identity_words(N, m):
    """DFS over words with prefix-distance pruning."""
    ts = transpositions(N)
    out = []

    def ncycles(p):
        seen = [False] * N
        c = 0
        for i in range(N):
            if not seen[i]:
                c += 1
                j = i
                while not seen[j]:
                    seen[j] = True
                    j = p[j]
        return c

    def rec(prefix, p):
        rem = m - len(prefix)
        dist = N - ncycles(p)
        if dist > rem or (rem - dist) % 2:
            return
        if rem == 0:
            out.append(tuple(prefix))
            return
        for (a, b) in ts:
            p2 = list(p)
            p2[a], p2[b] = p2[b], p2[a]
            prefix.append((a, b))
            rec(prefix, p2)
            prefix.pop()
    rec([], list(range(N)))
    return out


def brute_stats(N, m):
    M = N * (N - 1) // 2
    words = identity_words(N, m)
    assert len(words) == omega_char(N, m)
    Qmass = Fraction(0)
    nT = 0
    prof = {}
    for w in words:
        mult = {}
        for t in w:
            mult[t] = mult.get(t, 0) + 1
        if all(x % 2 == 0 for x in mult.values()):
            k = 1
            for x in mult.values():
                k *= dfact(x - 1)
            Qmass += Fraction(k, dfact(m - 1) * M ** (m // 2))
            pr = tuple(sorted(mult.values(), reverse=True))
            prof[pr] = prof.get(pr, 0) + 1
        if rewriting_trivial(w):
            nT += 1
    return {"Omega": len(words), "Q(Omega)": Qmass, "T": nT, "profiles": prof}


# ------------------------------------------------------------ assemble
_AMV = {}


def omega_poly(N, m):
    """|Omega(N,m)| = sum_V C(N,V) a(m,V), a(m,V) by inclusion-exclusion from
    the character formula on V <= m points (valid for every N)."""
    if m not in _AMV:
        _AMV[m] = [sum((-1) ** (V - u) * comb(V, u) * omega_char(u, m) for u in range(V + 1))
                   for V in range(m + 1)]
    return sum(comb(N, V) * x for V, x in enumerate(_AMV[m]))


def stats_for(N, m, tables):
    q, e, tau = tables[m]
    M = N * (N - 1) // 2
    Om = omega_poly(N, m)
    if N <= 14:
        assert Om == omega_char(N, m)
    Qom = Fraction(sum(comb(N, V) * x for V, x in q.items()), dfact(m - 1) * M ** (m // 2))
    T = sum(comb(N, V) * x for V, x in tau.items())
    prof = {}
    for (V, pr), x in e.items():
        prof[pr] = prof.get(pr, 0) + comb(N, V) * x
    prof = {k: v for k, v in prof.items() if v}
    n_even = sum(prof.values())
    n_odd = Om - n_even
    tv = Fraction(n_odd)
    for pr, cnt in prof.items():
        k = 1
        for x in pr:
            k *= dfact(x - 1)
        qpi = Fraction(k, dfact(m - 1) * M ** (m // 2))
        tv += cnt * max(Fraction(0), 1 - Om * qpi)
    tv /= Om
    delta = 1 - Fraction(T, Om)
    res = {"Omega": Om, "Q(Omega)": Qom, "Q(Omega^c)": 1 - Qom, "TV(U,Q)": tv,
           "T": T, "delta": delta, "profiles": {str(k): v for k, v in prof.items()},
           "n_odd": n_odd}
    if N >= m:
        A = A_count(N, m)
        res["TV(U,D)"] = Fraction(Om - A, Om)
        res["1-Q(A)"] = 1 - Fraction(A, dfact(m - 1) * M ** (m // 2))
    return res


def main():
    t0 = time.time()
    tables = {}
    timing = {}
    for m in range(2, MMAX + 1, 2):
        t1 = time.time()
        tables[m] = enumerate_m(m)
        timing[m] = time.time() - t1
        print("m", m, "enumerated in", round(timing[m], 1), "s", flush=True)
    out = {"python": sys.version, "MMAX": MMAX, "timing": timing, "checks": []}
    # sanity: V=m coefficients equal a(m,m)
    for m in range(2, MMAX + 1, 2):
        q, e, tau = tables[m]
        amm = factorial(m) * dfact(m - 1) // 2 ** (m // 2)
        assert tau.get(m, 0) == amm and e.get((m, (2,) * (m // 2)), 0) == amm
        assert q.get(m, 0) == amm  # each A-word has exactly one compatible matching
    out["checks"].append("V=m coefficients equal a(m,m) for q, e, tau")
    # brute-force cross checks (independent T test by exhaustive rewriting)
    bf_cases = [(2, 4), (3, 2), (3, 4), (3, 6), (4, 4), (4, 6), (5, 4), (5, 6), (6, 6), (3, 8), (4, 8)]
    for (N, m) in bf_cases:
        b = brute_stats(N, m)
        s = stats_for(N, m, tables)
        assert b["Omega"] == s["Omega"]
        assert b["Q(Omega)"] == s["Q(Omega)"], (N, m, b["Q(Omega)"], s["Q(Omega)"])
        assert b["T"] == s["T"], (N, m, b["T"], s["T"])
        assert {str(k): v for k, v in b["profiles"].items()} == s["profiles"], (N, m)
        print("brute ok", N, m, flush=True)
    out["checks"].append("brute-force (DFS enumeration of Omega, exhaustive rewriting for T) agrees on " + str(bf_cases))
    # Q(Omega) also by direct enumeration of (mu, labels) on tiny N (independent of canonical weights)
    for (N, m) in [(3, 4), (4, 4), (4, 6), (5, 6)]:
        M = N * (N - 1) // 2
        ts = transpositions(N)
        cnt = 0
        for mu in matchings(m):
            for labs in itertools.product(ts, repeat=m // 2):
                w = [None] * m
                for idx, (x, y) in enumerate(mu):
                    w[x] = labs[idx]
                    w[y] = labs[idx]
                if is_identity_word(N, w):
                    cnt += 1
        assert Fraction(cnt, dfact(m - 1) * M ** (m // 2)) == stats_for(N, m, tables)["Q(Omega)"]
    out["checks"].append("Q(Omega) by direct (mu,labels) enumeration agrees for (3,4),(4,4),(4,6),(5,6)")
    # tables
    grid = {}
    for m in range(2, MMAX + 1, 2):
        for N in range(2, 13):
            s = stats_for(N, m, tables)
            rec = {k: (str(v) if isinstance(v, Fraction) else v) for k, v in s.items()}
            rec.update({k + "_float": float(v) for k, v in s.items() if isinstance(v, Fraction)})
            grid[f"{N},{m}"] = rec
    out["grid"] = grid
    # large-N behaviour and asymptotic constants
    asym = {}
    for m in range(4, MMAX + 1, 2):
        row = {}
        for N in [16, 64, 256, 1024, 4096, 2 ** 16, 2 ** 20, 10 ** 9]:
            s = stats_for(N, m, tables)
            row[str(N)] = {"N*TV(U,Q)": float(N * s["TV(U,Q)"]), "N*Q(Omega^c)": float(N * s["Q(Omega^c)"]),
                           "N*delta": float(N * s["delta"]), "N*TV(U,D)": float(N * s["TV(U,D)"]),
                           "delta/TV(U,D)": float(s["delta"] / s["TV(U,D)"]) if s["TV(U,D)"] else None}
        asym[str(m)] = {"rows": row, "pred_N*TV(U,Q)": m * (m - 2) / 3, "pred_N*Q(Omega^c)": m * (m - 2) / 6,
                        "pred_N*delta": m * (m - 2) / 3, "pred_N*TV(U,D)": 2 * m * (m - 2) / 3}
    out["asymptotics"] = asym
    # coefficient tables
    out["coeffs"] = {str(m): {"q": {str(k): v for k, v in tables[m][0].items()},
                              "e": {f"{k[0]}|{k[1]}": v for k, v in tables[m][1].items()},
                              "tau": {str(k): v for k, v in tables[m][2].items()}} for m in tables}
    # check A3 bounds on all computed points with N>=4m^2 (and Q(Omega^c) two-sided bounds for all N>=4)
    viol = []
    for m in range(4, MMAX + 1, 2):
        for N in list(range(4, 200)) + [4 * m * m, 10 ** 4, 10 ** 6]:
            s = stats_for(N, m, tables)
            x = Fraction(m * (m - 2))
            up = x * (4 * N - 6) / (24 * N * (N - 1)) + x * x / (8 * N * N)
            lo = x * (N - 2) / (6 * N * (N - 1)) - x * x / (4 * N * N)
            if not (lo <= s["Q(Omega^c)"] <= up):
                viol.append((m, N, "Qc", float(s["Q(Omega^c)"]), float(lo), float(up)))
            if N >= m:
                oneminusQA = 1 - Fraction(A_count(N, m), dfact(m - 1) * (N * (N - 1) // 2) ** (m // 2))
                if not (s["TV(U,Q)"] <= s["TV(U,D)"] + oneminusQA):
                    viol.append((m, N, "triangle"))
                if not (oneminusQA <= x * (4 * N - 6) / (8 * N * (N - 1))):
                    viol.append((m, N, "1-Q(A)"))
                if not (s["delta"] <= s["TV(U,D)"]):
                    viol.append((m, N, "delta<=TV"))
    out["A3_bound_violations"] = viol
    out["seconds"] = time.time() - t0
    with open("q_t_enum.json", "w") as f:
        json.dump(out, f, indent=1)
    print("violations:", viol)
    for m in range(4, MMAX + 1, 2):
        print("m", m, {k: round(v["N*TV(U,Q)"], 4) for k, v in asym[str(m)]["rows"].items() if k in ("4096", "1000000000")},
              "pred", m * (m - 2) / 3,
              "| N*Qc", round(asym[str(m)]["rows"]["1000000000"]["N*Q(Omega^c)"], 4), "pred", m * (m - 2) / 6,
              "| N*delta", round(asym[str(m)]["rows"]["1000000000"]["N*delta"], 4), "pred", m * (m - 2) / 3)
    print("seconds", round(out["seconds"], 1))


if __name__ == "__main__":
    main()
