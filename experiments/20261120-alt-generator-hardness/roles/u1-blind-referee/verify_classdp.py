#!/usr/bin/env python3
"""Independent confirmation of every |Omega(u,k)| used for the exact h(k,v)
in the A2 constant (u <= 32, even k <= 60): conjugacy-class walk (elementary,
no representation theory) versus the character formula.
Run: python3 -B verify_classdp.py -> verify_classdp.json
"""
import json
import time
from multiprocessing import Pool

from common import class_transitions, omega_char


def classdp_all(u, kmax=60):
    if u <= 1:
        return {k: (1 if k == 0 else 0) for k in range(0, kmax + 1, 2)}
    ident = (1,) * u
    vec = {ident: 1}
    res = {0: 1}
    for step in range(1, kmax + 1):
        new = {}
        for mu, c in vec.items():
            for nu, k in class_transitions(mu):
                new[nu] = new.get(nu, 0) + c * k
        vec = new
        if step % 2 == 0:
            res[step] = vec.get(ident, 0)
    return res


def check(u):
    t0 = time.time()
    dp = classdp_all(u)
    ok = all(dp[k] == omega_char(u, k) for k in dp)
    return u, ok, time.time() - t0


def main():
    with Pool(32) as pool:
        res = pool.map(check, list(range(0, 33)))
    out = {"all_agree": all(ok for _, ok, _ in res), "per_u": [{"u": u, "agree": ok, "sec": s} for u, ok, s in res]}
    with open("verify_classdp.json", "w") as f:
        json.dump(out, f, indent=1)
    print(out["all_agree"], max(s for _, _, s in res))


if __name__ == "__main__":
    main()
