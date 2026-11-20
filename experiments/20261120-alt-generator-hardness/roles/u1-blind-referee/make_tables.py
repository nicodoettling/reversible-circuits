#!/usr/bin/env python3
"""Print the markdown tables quoted in blind-report.md from the JSON outputs.
Run after e1_counts.py, a2_structure.py, q_t_enum.py, q_t_enum12.py:
    python3 -B make_tables.py
"""
import json

e1 = json.load(open("e1_counts.json"))
a2 = json.load(open("a2_structure.json"))
qt = json.load(open("q_t_enum.json"))
qt12 = json.load(open("q_t_enum12.json"))
grid = dict(qt["grid"])
grid.update(qt12["grid"])

ms = list(range(2, 13, 2))
print("### E1 |Omega(N,m)|\n")
print("| N | " + " | ".join(f"m={m}" for m in ms) + " |")
print("|---|" + "---|" * len(ms))
for N in range(2, 13):
    print(f"| {N} | " + " | ".join(str(e1['grid'][f'{N},{m}']['char']) for m in ms) + " |")

print("\n### E2 TV(U,D) exact (float shown), N >= m\n")
print("| N | " + " | ".join(f"m={m}" for m in ms) + " |")
print("|---|" + "---|" * len(ms))
for N in range(2, 13):
    row = []
    for m in ms:
        g = a2["E2_grid"].get(f"{N},{m}")
        row.append(f"{g['TV_float']:.6f}" if g else "-")
    print(f"| {N} | " + " | ".join(row) + " |")

print("\n### E2 N*TV(U,D) against N\n")
Ns = ["16", "64", "256", "1024", "4096", "65536", "1048576", "1000000000"]
print("| m | limit 2m(m-2)/3 | " + " | ".join(f"N={n}" for n in Ns) + " | series L0, L1, L2 |")
print("|---|---|" + "---|" * len(Ns) + "---|")
for m in ms + [16, 20, 30]:
    d = a2["E2_NTV"][str(m)]
    row = [f"{d['N*TV'][n]:.4f}" if n in d["N*TV"] else "-" for n in Ns]
    print(f"| {m} | {d['limit_2m(m-2)/3']} | " + " | ".join(row) + " | " + ", ".join(d["series_L0_L1_L2"]) + " |")

for key, title in [("delta", "E5 delta = U(T^c), transposition T"),
                   ("TV(U,Q)", "E3 TV(U,Q)"), ("Q(Omega^c)", "E3 Q(Omega^c)")]:
    print(f"\n### {title} (exact; float shown)\n")
    print("| N | " + " | ".join(f"m={m}" for m in ms) + " |")
    print("|---|" + "---|" * len(ms))
    for N in range(2, 13):
        row = []
        for m in ms:
            g = grid.get(f"{N},{m}")
            row.append(f"{g[key + '_float']:.6f}" if g and (key + "_float") in g else "-")
        print(f"| {N} | " + " | ".join(row) + " |")

print("\n### Large-N constants (N = 10^9)\n")
print("| m | N*TV(U,Q) | m(m-2)/3 | N*Q(Omega^c) | m(m-2)/6 | N*delta | m(m-2)/3 | N*TV(U,D) | 2m(m-2)/3 |")
print("|---|---|---|---|---|---|---|---|---|")
asym = dict(qt["asymptotics"])
asym["12"] = qt12["asymptotics"]
for m in range(4, 13, 2):
    r = asym[str(m)]["rows"]["1000000000"]
    print(f"| {m} | {r['N*TV(U,Q)']:.6f} | {m*(m-2)/3:.6f} | {r['N*Q(Omega^c)']:.6f} | {m*(m-2)/6:.6f} | "
          f"{r['N*delta']:.6f} | {m*(m-2)/3:.6f} | {r['N*TV(U,D)']:.6f} | {2*m*(m-2)/3:.6f} |")
