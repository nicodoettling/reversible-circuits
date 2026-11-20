#!/usr/bin/env python3
"""E5 abelian instance: G = F_2^n, S = columns h_1..h_k of a public matrix H,
T = words in which every symbol occurs an even number of times.
delta(m) = U(T^c) = 1 - |T|/|Omega|.  Two independent methods:
  Fourier:   |Omega| = 2^-n sum_y (sum_s (-1)^{y.h_s})^m ,
             |T|     = 2^-k sum_j C(k,j) (k-2j)^m ;
  brute force enumeration of S^m for small m.
Also: words in Omega \\ T  <->  words whose parity vector is a nonzero codeword
x of ker H with wt(x) <= m, wt(x) = m mod 2 (checked by enumeration).
Run: python3 -B abelian_instance.py -> abelian_instance.json
"""
import itertools
import json
from fractions import Fraction
from math import comb


def instance(name, cols, n, mmax, brute_max):
    k = len(cols)
    res = {"name": name, "n": n, "k": k, "columns": cols, "rows": []}
    # code ker H
    code = [x for x in itertools.product((0, 1), repeat=k)
            if all(sum(x[i] * cols[i][r] for i in range(k)) % 2 == 0 for r in range(n))]
    wts = {}
    for x in code:
        wts[sum(x)] = wts.get(sum(x), 0) + 1
    res["weight_enumerator_of_kerH"] = dict(sorted(wts.items()))
    for m in range(0, mmax + 1):
        om = 0
        for y in itertools.product((0, 1), repeat=n):
            s = sum((-1) ** (sum(y[r] * c[r] for r in range(n)) % 2) for c in cols)
            om += s ** m
        assert om % 2 ** n == 0
        om //= 2 ** n
        T = sum(comb(k, j) * (k - 2 * j) ** m for j in range(k + 1))
        assert T % 2 ** k == 0
        T //= 2 ** k
        row = {"m": m, "Omega": om, "T": T,
               "delta": str(1 - Fraction(T, om)) if om else None,
               "delta_float": float(1 - Fraction(T, om)) if om else None}
        if m <= brute_max:
            bo, bt, bnon = 0, 0, 0
            for w in itertools.product(range(k), repeat=m):
                par = [0] * k
                for s in w:
                    par[s] ^= 1
                tot = [0] * n
                for s in w:
                    for r in range(n):
                        tot[r] ^= cols[s][r]
                if any(tot):
                    continue
                bo += 1
                if not any(par):
                    bt += 1
                else:
                    x = tuple(par)
                    assert x in code and sum(x) <= m and (sum(x) - m) % 2 == 0
                    bnon += 1
            assert (bo, bt) == (om, T), (name, m, bo, bt, om, T)
            row["brute_ok"] = True
        res["rows"].append(row)
    return res


def main():
    # [7,4] Hamming code parity-check matrix: columns = all nonzero vectors of F_2^3
    ham = [[(i >> r) & 1 for r in range(3)] for i in range(1, 8)]
    # [8,4] extended Hamming (min distance 4): columns (1, v) for v in F_2^3
    ext = [[1] + [(i >> r) & 1 for r in range(3)] for i in range(0, 8)]
    out = {"instances": [instance("Hamming [7,4] parity check (n=3,k=7)", ham, 3, 12, 7),
                         instance("extended Hamming [8,4] parity check (n=4,k=8)", ext, 4, 12, 6)]}
    with open("abelian_instance.json", "w") as f:
        json.dump(out, f, indent=1)
    for inst in out["instances"]:
        print(inst["name"], inst["weight_enumerator_of_kerH"])
        for r in inst["rows"]:
            print("  m", r["m"], "Omega", r["Omega"], "T", r["T"], "delta", r["delta"], r.get("brute_ok", ""))


if __name__ == "__main__":
    main()
