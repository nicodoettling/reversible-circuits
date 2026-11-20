"""Print the markdown tables used in report.md from the JSON results."""

import json
from fractions import Fraction


def fr(x):
    if isinstance(x, list):
        return Fraction(int(x[0]), int(x[1]))
    return Fraction(int(x))


def e1():
    d = json.load(open("e1_omega.json"))
    ms = [0, 2, 4, 6, 8, 10, 12]
    print("| N | " + " | ".join("m=%d" % m for m in ms) + " |")
    print("|---|" + "---|" * len(ms))
    for n in range(2, 13):
        cells = []
        for m in ms:
            c = d["cells"]["%d,%d" % (n, m)]
            meth = sorted(set(c["methods"]) - {"CLASSFULL"})
            cells.append("%s (%d)" % (c["value"], len(meth)))
        print("| %d | %s |" % (n, " | ".join(cells)))


def e2():
    d = json.load(open("e2_tv_ud.json"))
    cols = ["m", "2m", "m^2", "4m^2", 1000, 10**4, 10**6, 10**9]
    print("| m | lim N*TV | " + " | ".join("N=%s" % c for c in cols) + " |")
    print("|---|---|" + "---|" * len(cols))
    for m in [4, 6, 8, 10, 12, 16, 20, 24, 30, 40]:
        blob = d["by_m"][str(m)]
        rows = {r["N"]: r for r in blob["rows"]}
        vals = []
        for c in cols:
            n = {"m": m, "2m": 2 * m, "m^2": m * m, "4m^2": 4 * m * m}.get(c, c)
            vals.append("%.4f" % rows[n]["N_TV_float"])
        L = fr(blob["limit_N_TV"])
        print("| %d | %s = %.4f | %s |" % (m, L, float(L), " | ".join(vals)))


def e2_small():
    d = json.load(open("e2_tv_ud.json"))
    print("| N | " + " | ".join("m=%d" % m for m in (4, 6, 8, 10, 12)) + " |")
    print("|---|" + "---|" * 5)
    for n in list(range(4, 21)) + [24, 30, 40, 50, 60, 80, 100]:
        cells = []
        for m in (4, 6, 8, 10, 12):
            rows = {r["N"]: r for r in d["by_m"][str(m)]["rows"]}
            if n in rows:
                tv = fr(rows[n]["TV"])
                cells.append("%.5f / %.3f" % (float(tv), float(n * tv)))
            else:
                cells.append("-")
        print("| %d | %s |" % (n, " | ".join(cells)))


def e3():
    d = json.load(open("e3_tv_uq.json"))
    Ns = [2, 3, 4, 5, 6, 8, 10, 12, 100, 1000, 10**6]
    for key, label in (("TV_U_Q", "TV(U,Q)"), ("Q_Omega_complement", "Q(Omega^c)")):
        print("\n%s (N*value in parentheses for N >= 100)\n" % label)
        print("| m | " + " | ".join("N=%d" % n for n in Ns) + " | lim N*value |")
        print("|---|" + "---|" * (len(Ns) + 1))
        for m in (2, 4, 6, 8, 10, 12):
            blob = d["by_m"][str(m)]
            rows = {r["N"]: r for r in blob["rows"]}
            cells = []
            for n in Ns:
                v = fr(rows[n][key])
                cells.append("%.5f" % float(v) if n < 100 else "%.4f" % float(n * v))
            lim = fr(blob["limit_N_TV_U_Q" if key == "TV_U_Q" else "limit_N_Q_Omega_complement"])
            print("| %d | %s | %s |" % (m, " | ".join(cells), lim))


def e5():
    d = json.load(open("e5_delta.json"))
    Ns = list(range(2, 13))
    print("| m | " + " | ".join("N=%d" % n for n in Ns) + " |")
    print("|---|" + "---|" * len(Ns))
    for m in (2, 4, 6, 8, 10, 12):
        rows = {r["N"]: r for r in d["by_m"][str(m)]["rows"]}
        print("| %d | %s |" % (m, " | ".join("%.5f" % float(fr(rows[n]["delta"])) for n in Ns)))
    print()
    Ns2 = [20, 40, 100, 1000, 10**4, 10**6]
    print("| m | " + " | ".join("N*delta, N=%d" % n for n in Ns2) + " | lim N*delta | delta/TV(U,D) at N=10^6 |")
    print("|---|" + "---|" * (len(Ns2) + 2))
    for m in (4, 6, 8, 10, 12):
        blob = d["by_m"][str(m)]
        rows = {r["N"]: r for r in blob["rows"]}
        print("| %d | %s | %s | %.6f |" % (m, " | ".join("%.4f" % rows[n]["N_delta_float"] for n in Ns2),
                                         fr(blob["limit_N_delta"]), rows[10**6]["delta_over_TVUD_float"]))
    print()
    print("Exact delta on the E1 grid (fractions):")
    for m in (4, 6):
        rows = {r["N"]: r for r in d["by_m"][str(m)]["rows"]}
        print("m=%d: " % m + ", ".join("N=%d: %s" % (n, fr(rows[n]["delta"])) for n in range(2, 9)))


def e4():
    d = json.load(open("e4_locality.json"))
    print("| pair | G vs G' | phi inj. | phi(S) inv.-closed | r* | |B_r*| | 2r*+1 | first m with sets differing | witness (identity in) |")
    print("|---|---|---|---|---|---|---|---|---|")
    for p in d["pairs"] + d["inverse_closed_extensions"]:
        rs = p["r_star"]
        bs = next(b["size"] for b in p["ball_checks"] if b["r"] == rs)
        w = "".join(p.get("witness_word", []))
        where = "G" if p.get("witness_eval_G") in ("0", "id", "[[1,0],[0,1]]", "000000") else "G'"
        print("| %s | %s vs %s | %s | %s | %d | %d | %d | %s | %s (%s) |" % (
            p["name"].split()[0], p["G"], p["G_prime"], p["G_phi_injective"], p["G_phiS_closed_under_inverses"],
            rs, bs, 2 * rs + 1, p["first_m_sets_differ"], w, where))


def e5ab():
    d = json.load(open("e5_abelian.json"))
    for inst in d["instances"]:
        print("\n%s (n=%d, k=%d), weight distribution of ker H: %s, all methods agree: %s\n" % (
            inst["name"], inst["n"], inst["k"], inst["weight_distribution_kerH"], inst["all_methods_agree"]))
        print("| m | |Omega| | |T| | delta | methods for |Omega| |")
        print("|---|---|---|---|---|")
        for r in inst["rows"]:
            if r["m"] in (2, 3, 4, 5, 6, 8, 10, 12, 16, 20):
                dl = "%s = %.6f" % (fr(r["delta"]), float(fr(r["delta"]))) if r["delta"] is not None else "-"
                print("| %d | %s | %s | %s | %s |" % (r["m"], r["Omega"], r["T"], dl, ",".join(sorted(r["Omega_methods"]))))


if __name__ == "__main__":
    import sys

    {"e1": e1, "e2": e2, "e2s": e2_small, "e3": e3, "e4": e4, "e5": e5, "e5ab": e5ab}[sys.argv[1]]()
