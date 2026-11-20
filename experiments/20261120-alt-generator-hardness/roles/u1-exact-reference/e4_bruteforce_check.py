"""Independent re-count of the E4 identity-word sets by brute force.

Own group arithmetic (no import from e4_locality.py): every word of S^m with
|S|^m <= BUDGET is evaluated letter by letter in both groups; the counts
|Omega_m|, |Omega'_m|, |Omega_m cap Omega'_m| are compared with the
meet-in-the-middle values stored in e4_locality.json.
Writes e4_bruteforce_check.json.
"""

import itertools
import json

from meta import Run

BUDGET = 600_000


def cyc_mul(n):
    return lambda a, b: (a + b) % n


def perm_mul(p, q):
    return tuple(p[x] for x in q)


def xor(a, b):
    return a ^ b


def sl2_mul(p):
    def f(x, y):
        return ((x[0] * y[0] + x[1] * y[2]) % p, (x[0] * y[1] + x[1] * y[3]) % p,
                (x[2] * y[0] + x[3] * y[2]) % p, (x[2] * y[1] + x[3] * y[3]) % p)
    return f


def refl(n, k):  # i -> k - i mod n
    return tuple((k - i) % n for i in range(n))


def cyc(n):
    return tuple((i + 1) % n for i in range(n))


def tr(n, a, b):
    p = list(range(n))
    p[a], p[b] = p[b], p[a]
    return tuple(p)


def libs():
    L = {}
    L["P1"] = (["s"], (cyc_mul(6), 0, {"s": 1}), (cyc_mul(7), 0, {"s": 1}))
    L["P2"] = (["a", "b", "c"], (perm_mul, (0, 1, 2), {"a": refl(3, 0), "b": refl(3, 0), "c": refl(3, 1)}),
               (perm_mul, (0, 1, 2, 3), {"a": refl(4, 0), "b": refl(4, 0), "c": refl(4, 1)}))
    ts = [(a, b) for a in range(4) for b in range(a + 1, 4)]
    L["P3"] = (["t%d%d" % t for t in ts], (perm_mul, (0, 1, 2, 3), {"t%d%d" % t: tr(4, *t) for t in ts}),
               (xor, 0, {"t%d%d" % t: 1 << i for i, t in enumerate(ts)}))
    L["P4"] = (["x", "y"], (perm_mul, tuple(range(5)), {"x": cyc(5), "y": tr(5, 0, 1)}),
               (perm_mul, tuple(range(6)), {"x": cyc(6), "y": tr(6, 0, 1)}))
    L["P5"] = (["x", "x2", "y"], (perm_mul, tuple(range(5)), {"x": cyc(5), "x2": cyc(5), "y": tr(5, 0, 1)}),
               (perm_mul, tuple(range(6)), {"x": cyc(6), "x2": cyc(6), "y": tr(6, 0, 1)}))
    for name, p, q in (("P6", 11, 13), ("P7", 101, 103)):
        L[name] = (["a", "b"], (sl2_mul(p), (1, 0, 0, 1), {"a": (1, 2, 0, 1), "b": (1, 0, 2, 1)}),
                   (sl2_mul(q), (1, 0, 0, 1), {"a": (1, 2, 0, 1), "b": (1, 0, 2, 1)}))
    return L


def main():
    run = Run()
    stored = json.load(open("e4_locality.json"))
    st = {p["name"].split()[0]: p for p in stored["pairs"]}
    import multiprocessing as mp

    names = list(libs())
    with mp.get_context("fork").Pool(len(names)) as pool:
        res = pool.map(check_pair, [(n, st[n]) for n in names])
    out = {}
    all_ok = True
    for name, rows, ok in res:
        out[name] = rows
        all_ok &= ok
        print(name, "m<=%d" % rows[-1]["m"], "all match:", ok)
    run.write("e4_bruteforce_check.json", {"budget_words_per_m": BUDGET, "all_match": all_ok, "pairs": out})
    print("all_match", all_ok)


def check_pair(args):
    name, stored_pair = args
    S, (mulG, eG, phG), (mulH, eH, phH) = libs()[name]
    all_ok = True
    rows = []
    for m in range(0, 30):
        if len(S) ** m > BUDGET:
            break
        om = omp = both = 0
        for w in itertools.product(S, repeat=m):
            g, h = eG, eH
            for s in w:
                g = mulG(g, phG[s])
                h = mulH(h, phH[s])
            a, b = g == eG, h == eH
            om += a
            omp += b
            both += a and b
        ref = next(r for r in stored_pair["identity_word_sets"] if r["m"] == m) if m <= max(
            r["m"] for r in stored_pair["identity_word_sets"]) else None
        ok = ref is None or (ref["Omega"] == om and ref["Omega_prime"] == omp and ref["intersection"] == both)
        all_ok &= ok
        rows.append({"m": m, "Omega": om, "Omega_prime": omp, "intersection": both,
                     "matches_MITM": ok if ref is not None else "not stored"})
    return name, rows, all_ok


if __name__ == "__main__":
    main()
