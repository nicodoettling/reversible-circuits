#!/usr/bin/env python3
"""E1: |Omega(N,m)| by independent methods.

Method 1: character formula (hook lengths, content sums).
Method 2: conjugacy-class walk with transition multiplicities.
Method 3: meet-in-the-middle over group elements (N <= 8).
Method 4: brute-force enumeration of words (tiny cases).
Run:  python3 -B e1_counts.py   -> e1_counts.json
"""
import itertools
import json
import platform
import sys
import time

from common import (omega_char, omega_classdp, omega_groupdp, transpositions,
                    is_identity_word, A_count)


def brute(N, m):
    ts = transpositions(N)
    return sum(1 for w in itertools.product(ts, repeat=m) if is_identity_word(N, w))


def main():
    t0 = time.time()
    out = {"python": sys.version, "platform": platform.platform(),
           "grid": {}, "checks": []}
    Nmax, mmax = 14, 14
    for N in range(2, Nmax + 1):
        for m in range(0, mmax + 1, 2):
            c1 = omega_char(N, m)
            c2 = omega_classdp(N, m)
            rec = {"N": N, "m": m, "char": c1, "classdp": c2}
            if N <= 8 and m <= 12:
                rec["groupdp"] = omega_groupdp(N, m)
            if (N <= 3 and m <= 8) or (N == 4 and m <= 6) or (N == 5 and m <= 4):
                rec["brute"] = brute(N, m)
            vals = {v for k, v in rec.items() if k in ("char", "classdp", "groupdp", "brute")}
            rec["agree"] = len(vals) == 1
            rec["A"] = A_count(N, m)
            out["grid"][f"{N},{m}"] = rec
            assert rec["agree"], rec
    # odd m must give zero
    for N in range(2, 9):
        for m in (1, 3, 5, 7):
            assert omega_char(N, m) == 0 and omega_classdp(N, m) == 0
    out["checks"].append("odd m gives |Omega|=0 for N<=8, m<=7 (both methods)")
    reg = {(3, 4): 27, (4, 4): 120, (4, 6): 3936}
    for (N, m), v in reg.items():
        assert out["grid"][f"{N},{m}"]["char"] == v
    out["checks"].append("regressions |Omega(3,4)|=27, |Omega(4,4)|=120, |Omega(4,6)|=3936 ok")
    # A1: brute-force count of A(N,m) on tiny cases vs formula
    for (N, m) in [(2, 2), (3, 2), (4, 2), (4, 4), (5, 4), (6, 4), (6, 6)]:
        ts = transpositions(N)
        cnt = 0
        for w in itertools.product(ts, repeat=m):
            letters = set(w)
            if len(letters) != m // 2:
                continue
            if any(w.count(t) != 2 for t in letters):
                continue
            pts = [x for t in letters for x in t]
            if len(set(pts)) != m:
                continue
            assert is_identity_word(N, w)
            cnt += 1
        assert cnt == A_count(N, m), (N, m, cnt, A_count(N, m))
    out["checks"].append("A1 formula and A subset Omega verified by enumeration for "
                         "(N,m) in (2,2),(3,2),(4,2),(4,4),(5,4),(6,4),(6,6)")
    out["seconds"] = time.time() - t0
    with open("e1_counts.json", "w") as f:
        json.dump(out, f, indent=1)
    # print a compact table
    print("N\\m " + " ".join(f"{m:>22}" for m in range(0, 13, 2)))
    for N in range(2, 13):
        print(f"{N:>3} " + " ".join(f"{out['grid'][f'{N},{m}']['char']:>22}" for m in range(0, 13, 2)))
    print("all methods agree; seconds", round(out["seconds"], 1))


if __name__ == "__main__":
    main()
