#!/usr/bin/env python3
"""E3/E5 for m = 12: same enumeration as q_t_enum.py (imported), parallelised
over canonical label sequences with multiprocessing (stdlib).  ~1.0e9 (mu,L)
pairs.  Output: q_t_enum12.json with the V-coefficient tables and the
(N, 12) rows for N = 2..12 plus large-N asymptotics.
Run: python3 -B q_t_enum12.py [workers]
"""
import json
import sys
import time
from fractions import Fraction
from math import factorial
from multiprocessing import Pool

import q_t_enum as Q
from common import dfact

M_ = 12
NP = M_ // 2
_MUS = None
_CR = None


def init():
    global _MUS, _CR
    _MUS = Q.matchings(M_)
    _CR = [[(i, j) for i in range(NP) for j in range(i + 1, NP) if Q.crossing(mu[i], mu[j])] for mu in _MUS]


def work(chunk):
    q, e, tau = {}, {}, {}
    for L, v, d in chunk:
        w8 = Fraction(factorial(v), 2 ** d)
        distinct = len(set(L)) == NP
        mult = {}
        for t in L:
            mult[t] = mult.get(t, 0) + 2
        profile = tuple(sorted(mult.values(), reverse=True))
        ncompat = 1
        for x in mult.values():
            ncompat *= dfact(x - 1)
        disj = [[not (set(L[i]) & set(L[j])) for j in range(NP)] for i in range(NP)]
        ident = list(range(v))
        for mu, cr in zip(_MUS, _CR):
            word = [None] * M_
            for idx, (x, y) in enumerate(mu):
                word[x] = L[idx]
                word[y] = L[idx]
            p = list(ident)
            for (a, b) in word:
                p[a], p[b] = p[b], p[a]
            if p != ident:
                continue
            q[v] = q.get(v, 0) + w8
            e[(v, profile)] = e.get((v, profile), 0) + w8 / ncompat
            if all(disj[i][j] for (i, j) in cr):
                if distinct:
                    kval = 1
                else:
                    wt = tuple(word)
                    kval = sum(1 for mm in Q.compatible_matchings(wt) if Q.strictly_valid(wt, mm))
                tau[v] = tau.get(v, 0) + w8 / kval
    return q, e, tau


def main():
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    t0 = time.time()
    labs = Q.label_sequences(NP)
    nchunks = workers * 8
    chunks = [labs[i::nchunks] for i in range(nchunks)]
    q, e, tau = {}, {}, {}
    with Pool(workers, initializer=init) as pool:
        for qq, ee, tt in pool.imap_unordered(work, chunks):
            for src, dst in ((qq, q), (ee, e), (tt, tau)):
                for k, x in src.items():
                    dst[k] = dst.get(k, 0) + x
    for dct in (q, e, tau):
        for k in dct:
            assert dct[k].denominator == 1
            dct[k] = int(dct[k])
    amm = factorial(M_) * dfact(M_ - 1) // 2 ** NP
    assert tau[M_] == amm and q[M_] == amm and e[(M_, (2,) * NP)] == amm
    tables = {M_: (q, e, tau)}
    out = {"m": M_, "workers": workers, "seconds_enum": time.time() - t0, "checks": [
        "V=m coefficients equal a(m,m) for q, e, tau"]}
    # brute-force cross-check on the smallest cases (N=3,4; |Omega(4,12)| = 181401600 too big -> N=3 only)
    b = Q.brute_stats(3, 12)
    s = Q.stats_for(3, 12, tables)
    assert b["Omega"] == s["Omega"] and b["Q(Omega)"] == s["Q(Omega)"] and b["T"] == s["T"]
    out["checks"].append("brute force (N=3, m=12): Omega, Q(Omega), |T| agree")
    grid = {}
    for N in range(2, 13):
        s = Q.stats_for(N, M_, tables)
        rec = {k: (str(v) if isinstance(v, Fraction) else v) for k, v in s.items()}
        rec.update({k + "_float": float(v) for k, v in s.items() if isinstance(v, Fraction)})
        grid[f"{N},{M_}"] = rec
    out["grid"] = grid
    row = {}
    for N in [16, 64, 256, 1024, 4096, 2 ** 16, 2 ** 20, 10 ** 9]:
        s = Q.stats_for(N, M_, tables)
        row[str(N)] = {"N*TV(U,Q)": float(N * s["TV(U,Q)"]), "N*Q(Omega^c)": float(N * s["Q(Omega^c)"]),
                       "N*delta": float(N * s["delta"]), "N*TV(U,D)": float(N * s["TV(U,D)"])}
    out["asymptotics"] = {"rows": row, "pred_N*TV(U,Q)": M_ * (M_ - 2) / 3, "pred_N*Q(Omega^c)": M_ * (M_ - 2) / 6,
                          "pred_N*delta": M_ * (M_ - 2) / 3, "pred_N*TV(U,D)": 2 * M_ * (M_ - 2) / 3}
    out["coeffs"] = {"q": {str(k): v for k, v in q.items()},
                     "e": {f"{k[0]}|{k[1]}": v for k, v in e.items()},
                     "tau": {str(k): v for k, v in tau.items()}}
    out["seconds"] = time.time() - t0
    with open("q_t_enum12.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out["asymptotics"], indent=1))
    for N in range(2, 13):
        g = grid[f"{N},{M_}"]
        print(N, "delta", round(g["delta_float"], 6), "TV(U,Q)", round(g["TV(U,Q)_float"], 6),
              "Qc", round(g["Q(Omega^c)_float"], 6), "TV(U,D)", round(g.get("TV(U,D)_float", float("nan")), 6))
    print("seconds", round(out["seconds"], 1))


if __name__ == "__main__":
    main()
