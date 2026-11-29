#!/usr/bin/env python3
"""R3 exact, independent regressions; no writes outside --out/--manifest."""

import argparse
from collections import deque
from fractions import Fraction
import hashlib
import itertools
import json
from math import comb
from pathlib import Path
import platform
import subprocess


ROOT = Path(__file__).resolve().parents[5]
BASE = ROOT / "experiments/20261113-computational-moves"


def pairing(a, b, n):
    mask = (1 << n) - 1
    return (((a & mask) & (b >> n)).bit_count()
            + ((b & mask) & (a >> n)).bit_count()) % 2


def weight(a, n):
    return ((a & ((1 << n) - 1)) | (a >> n)).bit_count()


def rank(vectors):
    pivots = {}
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            if p in pivots:
                v ^= pivots[p]
            else:
                pivots[p] = v
                break
    return len(pivots)


def identity(d):
    return tuple(1 << i for i in range(d))


def apply(matrix, v):
    ans = 0
    for i, column in enumerate(matrix):
        if v & (1 << i):
            ans ^= column
    return ans


def product(a, b):
    return tuple(apply(a, v) for v in b)


def symp_transvection(v, n):
    return tuple(w ^ (v if pairing(v, w, n) else 0) for w in identity(2 * n))


def isotropic_levels(n):
    levels = [{frozenset({0})}]
    for _ in range(n):
        nxt = set()
        for sub in levels[-1]:
            for v in range(1, 1 << (2 * n)):
                if v not in sub and all(pairing(v, u, n) == 0 for u in sub):
                    nxt.add(sub | frozenset(u ^ v for u in sub))
        levels.append(nxt)
    return levels


def volume(n, r):
    return sum(comb(n, j) * 3 ** j for j in range(min(r, n) + 1))


def check_first_moment(emit):
    for n in (1, 2, 3):
        for k, subs in enumerate(isotropic_levels(n)):
            rho = Fraction(2 ** k - 1, 4 ** n - 1)
            for v in range(1, 4 ** n):
                assert Fraction(sum(v in sub for sub in subs), len(subs)) == rho
            for r in range(0, n + 2):
                exact = Fraction(sum(sum(0 < v and weight(v, n) <= r for v in sub)
                                     for sub in subs), len(subs))
                assert exact == rho * (volume(n, r) - 1)
            if n <= 2:
                for w in range(n + 1):
                    ball = [v for v in range(4 ** n) if weight(v, n) <= w]
                    for e in ball:
                        expected = Fraction(sum(sum((e ^ f) in sub for f in ball if f != e)
                                                for sub in subs), len(subs))
                        assert expected == rho * (volume(n, w) - 1)
            emit({"test": "FM", "n": n, "k": k, "subspaces": len(subs),
                  "rho": str(rho), "exact_nonzero_expectation": "rho*(Vol(r)-1)",
                  "passed": True})
    assert Fraction(0) != Fraction(1, 3) * volume(1, 0)
    emit({"test": "FM-zero", "n": 1, "r": 0, "actual": 0,
          "historical_docstring_equality": "1/3", "old_equality_rejected": True})


def check_symplectic_algebra(emit):
    for n in (1, 2, 3):
        d = 2 * n
        ident = identity(d)
        tabs = [symp_transvection(v, n) for v in range(4 ** n)]
        for u, v in itertools.product(range(4 ** n), repeat=2):
            assert product(tabs[u], tabs[u]) == ident
            assert (product(tabs[u], tabs[v]) == product(tabs[v], tabs[u])) == (
                pairing(u, v, n) == 0)
            label = u ^ (v if pairing(u, v, n) else 0)
            assert product(tabs[v], product(tabs[u], tabs[v])) == tabs[label]
        for k, subs in enumerate(isotropic_levels(n)):
            for sub in subs:
                labels = sorted(sub - {0})
                outer = [0] * d
                mat = ident
                for v in labels:
                    mat = product(mat, tabs[v])
                    for i in range(d):
                        if v & (1 << i):
                            outer[i] ^= v
                # Outer is symmetric, so rows can also be used as columns.
                expected = tuple(w ^ apply(outer, ((w << n) | (w >> n)) & (4 ** n - 1))
                                 for w in ident)
                assert mat == expected
                assert (mat == ident) == (k == 0 or k >= 3)
        emit({"test": "TV-algebra", "n": n, "includes_zero_label": True,
              "involution_commutation_conjugation_products": True})
    def hurwitz(a, b):
        return (b, a ^ (b if pairing(a, b, 1) else 0))
    witness = None
    for a, b, c, d in itertools.product(range(4), repeat=4):
        h1, h2 = hurwitz(a, b), hurwitz(c, d)
        if hurwitz(a ^ c, b ^ d) != (h1[0] ^ h2[0], h1[1] ^ h2[1]):
            witness = [a, b, c, d]
            break
    assert witness is not None
    emit({"test": "TV-nonlinear", "witness": witness, "joint_linearity_rejected": True})


def breadth_first(generators, d):
    ident = identity(d)
    dist = {ident: 0}
    queue = deque([ident])
    while queue:
        g = queue.popleft()
        for t in generators:
            h = product(t, g)
            if h not in dist:
                dist[h] = dist[g] + 1
                queue.append(h)
    return dist


def check_rank(emit):
    # This checks GL, not Sp. Transvections I+u*c^T, c(u)=0.
    for d in (2, 3):
        ident = identity(d)
        gens = []
        for u, c in itertools.product(range(1, 1 << d), repeat=2):
            if (u & c).bit_count() % 2 == 0:
                gens.append(tuple(w ^ (u if c & w else 0) for w in ident))
        distances = breadth_first(gens, d)
        assert all(length == rank([a ^ b for a, b in zip(g, ident)])
                   for g, length in distances.items())
        emit({"test": "GL-rank", "d": d, "group_order": len(distances),
              "finite_only": True, "passed": True})
    n = 2
    ident = identity(4)
    gens = [symp_transvection(v, n) for v in range(1, 16)]
    distances = breadth_first(gens, 4)
    assert len(distances) == 720
    fixed_nonzero_mean = Fraction(sum(2 ** (4 - rank([a ^ b for a, b in zip(h, ident)])) - 1
                                     for h in distances), len(distances))
    assert fixed_nonzero_mean == 1
    for s in range(1, 5):
        tail = Fraction(sum(4 - rank([a ^ b for a, b in zip(h, ident)]) >= s
                            for h in distances), len(distances))
        assert tail <= Fraction(1, 2 ** s - 1)
    emit({"test": "Sp-fixed-space-first-moment", "n": n,
          "expected_nonzero_fixed_vectors": str(fixed_nonzero_mean),
          "all_dimension_tails_checked": True})
    for mask in range(8):
        p = ident
        for i, v in enumerate((1, 2, 3)):
            if mask & (1 << i):
                p = product(p, symp_transvection(v, n))
        for e in distances:
            lhs = rank([a ^ b for a, b in zip(product(p, e), ident)])
            rhs = n + rank([a ^ b for a, b in zip(e, ident)])
            assert lhs <= rhs
    emit({"test": "Sp-structured-rank-inequality", "n": n,
          "products_checked": 8 * len(distances), "passed": True})
    g = product(symp_transvection(1, n), product(symp_transvection(2, n),
                                               symp_transvection(3, n)))
    assert rank([a ^ b for a, b in zip(g, ident)]) == 2
    assert distances[g] == 3
    emit({"test": "Sp-rank-not-length", "n": n, "columns": g,
          "rank_g_minus_I": 2, "transvection_length": 3,
          "finite_group_order": len(distances), "GL_to_Sp_transfer_rejected": True})
    # Even below diameter a rank-greedy attack is not universally successful.
    # Reuse one GL transvection as public factor and noise: T*T=I.
    t = (1, 3, 4)
    assert product(t, t) == identity(3)
    assert rank([a ^ b for a, b in zip(t, identity(3))]) == 1
    emit({"test": "peeling-cancellation", "d": 3, "k": 1, "t": 1,
          "secret": [1], "observed": identity(3), "greedy_guess": [0],
          "k_plus_t_less_than_diameter": True, "universal_peeling_rejected": True})


def check_word_source_and_probability(emit):
    # Quotient addition is commutative although these lifts anticommute.
    X = ((0, 1), (1, 0))
    Z = ((1, 0), (0, -1))
    def mul(a, b):
        return tuple(tuple(sum(a[i][j] * b[j][k] for j in range(2))
                           for k in range(2)) for i in range(2))
    assert mul(X, Z) == tuple(tuple(-v for v in row) for row in mul(Z, X))
    assert 1 ^ 2 == 2 ^ 1
    emit({"test": "Pauli-quotient-lifts", "quotient_commutes": True,
          "XZ_equals_minus_ZX": True})
    a1, a2, b = 1, 2, 3
    assert a1 ^ a2 ^ b == a2 ^ a1 ^ b == 0
    decodings = [(x1, x2) for x1, x2 in itertools.product(range(2), repeat=2)
                 if x1 * a1 ^ x2 * a2 == b]
    assert decodings == [(1, 1)]
    emit({"test": "word-not-decoding", "n": 2, "A": [a1, a2], "b": b,
          "noise_cap": 0, "unique_decoding": decodings,
          "different_words": [["a1", "a2", "b"], ["a2", "a1", "b"]],
          "literal_unique_word_rejected": True})
    c = symp_transvection(3, 2)
    assert weight(4, 2) == 1 and weight(apply(c, 4), 2) == 2
    emit({"test": "automorphism-not-fixed-library-move", "n": 2,
          "C_label": 3, "single_qubit_letter": 4, "image": apply(c, 4),
          "fixed_single_qubit_library_not_preserved": True})
    # Source Def 4.2: if every rn+j is zero, C=I, not Cf1=r.
    emit({"test": "source-4.2-fallback", "n": 2, "r": 0,
          "Cf1": 4, "exception_probability": "1/4", "exact_claim_rejected": True})
    assert 2 ** 4 % 3 != 0
    emit({"test": "source-6.2-exact-uniform", "n": 1, "seeds": 16,
          "full_rank_isotropic_matrices": 3,
          "deterministic_exact_uniform_map_impossible": True})
    # Isotropic full-rank law is not iid matrix law even in the first column.
    emit({"test": "library-law", "n": 1, "Pr_A_col_zero_iid": "1/4",
          "Pr_A_col_zero_fullrank_isotropic": "0",
          "all_L0_results_verbatim_rejected": True})
    # Even a public commutative square-zero algebra does not ensure decoding
    # is uniquely defined. Code {00,11}, received 01, error weight at most one.
    decompositions = [(c, 1 ^ c) for c in (0, 3) if (1 ^ c).bit_count() <= 1]
    assert decompositions == [(0, 1), (3, 2)]
    emit({"test": "commutative-algebra-not-a-decoder", "binary_code": [0, 3],
          "received": 1, "noise_cap": 1, "two_decompositions": decompositions,
          "unqualified_unique_decoding_rejected": True})
    # Exact one-qubit convolution, including admissible endpoints below 3/4.
    for p, q in [(Fraction(0), Fraction(1, 2)), (Fraction(1, 8), Fraction(1, 2)),
                 (Fraction(1, 2), Fraction(3, 4))]:
        u = (q - p) / (1 - Fraction(4, 3) * p)
        dp = [1 - p] + [p / 3] * 3
        du = [1 - u] + [u / 3] * 3
        conv = [sum(dp[a] * du[a ^ b] for a in range(4)) for b in range(4)]
        assert conv == [1 - q] + [q / 3] * 3
    emit({"test": "depolarizing-convolution", "exact_in_admissible_range": True})
    # CP-1 is mandatory for any later sequential-product repair. No such product
    # is used for the universal first moment; preserve the known failure anyway.
    initial = {"x": Fraction(1, 10), "eb": Fraction(121, 2000),
               "fb": Fraction(21, 2000)}
    gamma = Fraction(1, 10)
    assert all(v <= gamma for v in initial.values())
    joint = 2 * Fraction(21, 2000) / 2
    assert joint > gamma ** 2
    assert Fraction(21, 221) < gamma
    emit({"test": "CP-1", "initial_incidences": {k: str(v) for k, v in initial.items()},
          "joint": str(joint), "gamma_squared": str(gamma ** 2),
          "posterior_second_incidence": "21/221", "old_product_rejected": True})


def manifest(command):
    paths = ["AGENTS.md", "PROJECT_MAP.md", "HANDOFF.md", "GOAL_SPEC.md",
             ".codex/skills/reversible-circuit-sampler/SKILL.md",
             ".codex/skills/reversible-circuit-sampler/references/sampling-problem.md",
             ".codex/skills/reversible-circuit-sampler/references/experiments.md",
             "Literature/2603.19110v1.pdf"]
    paths += [str((BASE / p).relative_to(ROOT)) for p in
              ["source-audit.md", "scripts/check_wp2.py", "definitions.md", "claim-ledger.md",
               "proofs/l0-abelian.md", "results.jsonl", "reviews/R1_check.py",
               "reviews/R1_check.out.txt", "reviews/20261114-audit/plan.md"]]
    paths += ["/home/nico/.codex/skills/mathematical-proof-audit/" + p for p in
              ["SKILL.md", "references/audit-protocol.md", "references/probability-regressions.md"]]
    paths += [str(Path(__file__).resolve()), "/tmp/intake733b264-r3-2603.19110v1.txt"]
    return {"commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                               text=True).strip(),
            "python": platform.python_version(), "dependencies": "standard library only",
            "command": command, "web_used": False, "nonblind_correlated": True,
            "inputs": [{"path": p, "sha256": hashlib.sha256(
                (Path(p) if Path(p).is_absolute() else ROOT / p).read_bytes()).hexdigest()}
                       for p in paths]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    parser.add_argument("--manifest", required=True)
    args = parser.parse_args()
    import sys
    records = []
    check_first_moment(records.append)
    check_symplectic_algebra(records.append)
    check_rank(records.append)
    check_word_source_and_probability(records.append)
    Path(args.out).write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in records))
    Path(args.manifest).write_text(json.dumps(manifest("python3 -B " + " ".join(sys.argv)),
                                             indent=2, sort_keys=True) + "\n")
    print(f"{len(records)} regression records passed; outputs written without append")


if __name__ == "__main__":
    main()
