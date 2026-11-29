#!/usr/bin/env python3
"""Exact finite checks for proofs/c-dense.md (WP1a).

Target law: U_S(m; id), uniform on length-m words over a gate library S whose
product is the identity.  Compared law: Q_{m,r} = (iid uniform prefix of
k = m - r gates, then a uniform length-r completion to the identity, or the
failure symbol when no completion exists).

Conventions.  A word (s_1, ..., s_k) evaluates to the group product
s_1 s_2 ... s_k.  Permutations are tuples with (p*q)(x) = p[q[x]], so the
rightmost factor acts first.  F_2 matrices are tuples of row bitmasks acting on
column vectors.  Every library below consists of involutions, so the symbol
inverse map is the identity map on symbols.  Only word counts enter the
reported numbers, so they do not depend on the left/right action convention;
the convention is fixed and tested for definiteness.

Everything is deterministic and exact (Python integers and Fractions).  No
randomness and no seed.  Standard library only.
"""

import argparse
import hashlib
import itertools
import json
import math
import platform
import subprocess
import sys
import time
from fractions import Fraction
from math import isqrt


# --------------------------------------------------------------------------
# Group models
# --------------------------------------------------------------------------

def perm_mul(p, q):
    """(p*q)(x) = p[q[x]]: rightmost acts first."""
    return tuple(p[i] for i in q)


def transpositions(n):
    gens = []
    for i in range(n):
        for j in range(i + 1, n):
            p = list(range(n))
            p[i], p[j] = j, i
            gens.append(tuple(p))
    return gens


def model_symmetric(n):
    return {
        "name": f"S_{n} transpositions",
        "family": "transposition",
        "size_param": n,
        "identity": tuple(range(n)),
        "mul": perm_mul,
        "gens": transpositions(n),
    }


def model_hypercube(n):
    return {
        "name": f"F_2^{n} unit vectors",
        "family": "hypercube",
        "size_param": n,
        "identity": 0,
        "mul": lambda a, b: a ^ b,
        "gens": [1 << i for i in range(n)],
    }


PARITY = [bin(x).count("1") & 1 for x in range(1 << 8)]


def mat_mul(a, b, n):
    """Product of F_2 matrices given as tuples of row bitmasks (bit j = column j)."""
    out = []
    for row in a:
        acc = 0
        j = 0
        r = row
        while r:
            if r & 1:
                acc ^= b[j]
            r >>= 1
            j += 1
        out.append(acc)
    return tuple(out)


def gl_transvections(n):
    """All I + u c^T with u, c nonzero and c.u = 0 over F_2."""
    gens = []
    for u in range(1, 1 << n):
        for c in range(1, 1 << n):
            if PARITY[u & c]:
                continue
            rows = []
            for i in range(n):
                row = 1 << i
                if (u >> i) & 1:
                    row ^= c
                rows.append(row)
            gens.append(tuple(rows))
    return gens


def model_gl(n):
    return {
        "name": f"GL_{n}(F_2) transvections",
        "family": "transvection",
        "size_param": n,
        "identity": tuple(1 << i for i in range(n)),
        "mul": lambda a, b, n=n: mat_mul(a, b, n),
        "gens": gl_transvections(n),
    }


def f2_rank(rows):
    rows = list(rows)
    rank = 0
    while rows:
        pivot = rows.pop()
        if pivot:
            rank += 1
            low = pivot & -pivot
            rows = [r ^ pivot if r & low else r for r in rows]
    return rank


# --------------------------------------------------------------------------
# Finite group tables
# --------------------------------------------------------------------------

class Table:
    """Elements, right-multiplication by gates, inverses, and the coset data."""

    def __init__(self, model):
        self.model = model
        mul = model["mul"]
        ident = model["identity"]
        gens = model["gens"]
        assert len(set(gens)) == len(gens), "gate symbols must be distinct elements here"
        for s in gens:
            assert mul(s, s) == ident, "every gate in this script is an involution"
        index = {ident: 0}
        elems = [ident]
        rt = []
        dist = [0]
        head = 0
        while head < len(elems):
            g = elems[head]
            row = []
            for s in gens:
                h = mul(g, s)
                j = index.get(h)
                if j is None:
                    j = len(elems)
                    index[h] = j
                    elems.append(h)
                    dist.append(dist[head] + 1)
                row.append(j)
            rt.append(row)
            head += 1
        self.elems = elems
        self.index = index
        self.rt = rt
        self.dist = dist              # word length with respect to the library
        self.order = len(elems)
        self.nS = len(gens)
        # inverses: BFS order means every element is a product of gates;
        # recover inverses by following the right-multiplication table.
        inv = [None] * self.order
        inv[0] = 0
        # parent pointers: element j was first reached as rt[parent][s]
        parent = [None] * self.order
        for g in range(self.order):
            for si, j in enumerate(rt[g]):
                if parent[j] is None and j != 0:
                    parent[j] = (g, si)
        gens_idx = [index[s] for s in gens]
        # left multiplication by a gate, computed directly once per gate
        self.lt = None
        for j in range(1, self.order):
            g, si = parent[j]
            # j = g * s  =>  j^{-1} = s * g^{-1}; s is an involution
            inv[j] = index[mul(gens[si], elems[inv[g]])]
        self.inv = inv
        self.gens_idx = gens_idx
        # G_0 = <s s_0 : s in S>; index 1 or 2 because gates are involutions.
        s0 = 0
        seen = [False] * self.order
        seen[0] = True
        stack = [0]
        while stack:
            x = stack.pop()
            for si in range(self.nS):
                y = rt[rt[x][si]][s0]
                if not seen[y]:
                    seen[y] = True
                    stack.append(y)
        self.in_G0 = seen
        self.G0 = sum(seen)
        assert self.order % self.G0 == 0 and self.order // self.G0 in (1, 2)
        # normality of G_0 under conjugation by gates: s x s in G_0
        for x in range(self.order):
            if seen[x]:
                for s in gens:
                    y = index[mul(mul(s, elems[x]), s)]
                    assert seen[y], "G_0 must be normal"
        self.period = self.order // self.G0

    def in_coset(self, k, g):
        """Membership in C_k = s_0^k G_0."""
        if self.period == 1:
            return True
        return self.in_G0[g] == (k % 2 == 0)


def word_counts(tab, kmax):
    """counts[k][g] = number of length-k words with product g."""
    counts = [[0] * tab.order]
    counts[0][0] = 1
    for _ in range(kmax):
        prev = counts[-1]
        nxt = [0] * tab.order
        for g, c in enumerate(prev):
            if c:
                for j in tab.rt[g]:
                    nxt[j] += c
        counts.append(nxt)
    return counts


def frac_str(x):
    x = Fraction(x)
    return f"{x.numerator}/{x.denominator}"


def profile(tab, counts, k):
    """Exact chi_k^2, d_k, eps_inf(k), support size for the k-step law."""
    c = counts[k]
    total = tab.nS ** k
    G0 = tab.G0
    sumsq = 0
    l1 = 0
    linf = Fraction(0)
    supp = 0
    for g in range(tab.order):
        cg = c[g]
        if not tab.in_coset(k, g):
            assert cg == 0, "support must lie in the coset C_k"
            continue
        if cg:
            supp += 1
        sumsq += cg * cg
        dev = abs(cg * G0 - total)          # |delta_k(g)| * total
        l1 += dev
        f = Fraction(dev, total)
        if f > linf:
            linf = f
    chi2 = Fraction(G0 * sumsq, total * total) - 1
    d = Fraction(l1, 2 * total * G0)
    return {"k": k, "chi2": chi2, "d": d, "eps_inf": linf, "support": supp}


def tv_formula(tab, counts, m, r):
    """Exact TV(U_S(m;id), Q_{m,r}) from Lemma 1."""
    k = m - r
    ck, cr = counts[k], counts[r]
    cm_id = counts[m][0]
    assert cm_id > 0
    conv = 0
    num = 0
    scale = tab.nS ** k
    for g in range(tab.order):
        a = ck[g]
        if a == 0:
            continue
        b = cr[tab.inv[g]]
        conv += a * b
        num += abs(a * b * scale - a * cm_id)
    assert conv == cm_id, "Chapman-Kolmogorov identity for the return count"
    return Fraction(num, 2 * cm_id * scale)


def tv_literal(tab, m, r):
    """TV(U, Q) and prefix/window TV by enumerating every word of length m."""
    k = m - r
    nS = tab.nS
    rt = tab.rt
    # completion counts for each prefix product
    cr = word_counts(tab, r)[r]
    ident_words = []
    for w in itertools.product(range(nS), repeat=m):
        g = 0
        for s in w:
            g = rt[g][s]
        if g == 0:
            ident_words.append(w)
    total_id = len(ident_words)
    u = Fraction(1, total_id)
    diff = Fraction(0)
    q_mass = Fraction(0)
    for w in ident_words:
        g = 0
        for s in w[:k]:
            g = rt[g][s]
        comp = cr[tab.inv[g]]
        assert comp > 0
        q = Fraction(1, nS ** k * comp)
        q_mass += q
        diff += abs(u - q)
    fail = 1 - q_mass                       # mass of the failure symbol under Q
    assert fail >= 0
    tv = (diff + fail) / 2
    # law of the first k gates under U, and of a cyclically shifted window
    def window_tv(start):
        hist = {}
        for w in ident_words:
            key = tuple(w[(start + i) % m] for i in range(k))
            hist[key] = hist.get(key, 0) + 1
        acc = Fraction(0)
        unif = Fraction(1, nS ** k)
        for key in itertools.product(range(nS), repeat=k):
            acc += abs(Fraction(hist.get(key, 0), total_id) - unif)
        return acc / 2
    return {
        "identity_words": total_id,
        "tv": tv,
        "q_failure_mass": fail,
        "prefix_tv": window_tv(0),
        "shifted_window_tv": window_tv(1 if m > 1 else 0),
        "middle_window_tv": window_tv(m // 2),
    }


def check_bounds(tv, pr, pk):
    """Bounds (i) and (ii) of the C-dense theorem, compared exactly."""
    out = {}
    eps = pr["eps_inf"]
    if eps < 1:
        bound_i = eps / (1 - eps)
        out["bound_i"] = bound_i
        assert tv <= bound_i, "pointwise bound violated"
    eta2 = pk["chi2"] * pr["chi2"]
    if eta2 < 1:
        # tv <= (d_r + eta (1 + d_k)) / (1 - eta), compared without square roots
        lhs = tv - pr["d"]
        rhs_factor = 1 + pk["d"] + tv
        ok = lhs <= 0 or lhs * lhs <= eta2 * rhs_factor * rhs_factor
        assert ok, "L2 bound violated"
        eta = math.sqrt(float(eta2))
        out["bound_ii_float"] = (float(pr["d"]) + eta * (1 + float(pk["d"]))) / (1 - eta)
        out["eta2"] = eta2
    return out


# --------------------------------------------------------------------------
# Driver
# --------------------------------------------------------------------------

def run_model(model, kmax, literal_cases, emit):
    t0 = time.time()
    tab = Table(model)
    counts = word_counts(tab, kmax)
    name = model["name"]
    profs = [profile(tab, counts, k) for k in range(kmax + 1)]
    logS = math.log(tab.nS) if tab.nS > 1 else float("inf")
    emit({
        "record": "model",
        "model": name,
        "group_order": tab.order,
        "G0_order": tab.G0,
        "period": tab.period,
        "library_size": tab.nS,
        "diameter_in_library": max(tab.dist),
        "kmax": kmax,
    })
    # Lemma 4 (monotone chi), Lemma 3 (pointwise from L2), counting bound.
    for k in range(kmax + 1):
        p = profs[k]
        if k + 1 <= kmax:
            assert profs[k + 1]["chi2"] <= p["chi2"], "chi must be nonincreasing"
        assert p["support"] * (1 + p["chi2"]) >= tab.G0, "counting bound violated"
        assert tab.nS ** k >= p["support"]
        if 2 * k <= kmax:
            p2 = profs[2 * k]
            assert p2["eps_inf"] <= p["chi2"], "eps_inf(2k) <= chi_k^2 violated"
            ret = Fraction(tab.G0 * counts[2 * k][0], tab.nS ** (2 * k)) - 1
            assert ret == p["chi2"], "return identity |G_0| p_2k(id) - 1 = chi_k^2 violated"
        emit({
            "record": "profile",
            "model": name,
            "k": k,
            "chi2": frac_str(p["chi2"]),
            "chi2_float": float(p["chi2"]),
            "d": frac_str(p["d"]),
            "d_float": float(p["d"]),
            "eps_inf": frac_str(p["eps_inf"]),
            "eps_inf_float": float(p["eps_inf"]),
            "support": p["support"],
            "return_count": counts[k][0],
        })
    # Dense onset: least even m with theta_m = chi_{m/2}^2 <= eps^2.
    for eps2 in (Fraction(1, 4), Fraction(1, 100), Fraction(1, 10000)):
        onset = None
        for m in range(0, kmax + 1, 2):
            if counts[m][0] and profs[m // 2]["chi2"] <= eps2:
                onset = m
                break
        lower = 2 * math.log(tab.G0 / (1 + float(eps2))) / logS if tab.nS > 1 else 0.0
        if onset is not None:
            assert onset >= lower - 1e-9, "dense onset below the counting bound"
        emit({
            "record": "dense_onset",
            "model": name,
            "eps2": frac_str(eps2),
            "least_even_m": onset,
            "counting_lower_bound": lower,
        })
    # C-dense: exact TV and both bounds over a grid of (m, r).
    for m in range(2, kmax + 1):
        if counts[m][0] == 0:
            continue
        for r in range(0, m + 1):
            k = m - r
            tv = tv_formula(tab, counts, m, r)
            if r == 0 or r == m:
                # r = m: empty prefix, Q = U.  r = 0: Q outputs an iid word,
                # which is an identity word with probability p_m(id).
                expect = Fraction(0) if r == m else 1 - Fraction(counts[m][0], tab.nS ** m)
                assert tv == expect
                continue
            b = check_bounds(tv, profs[r], profs[k])
            rec = {
                "record": "cdense",
                "model": name,
                "m": m,
                "r": r,
                "tv": frac_str(tv),
                "tv_float": float(tv),
            }
            if "bound_i" in b:
                rec["bound_i"] = frac_str(b["bound_i"])
                rec["bound_i_float"] = float(b["bound_i"])
            if "bound_ii_float" in b:
                rec["bound_ii_float"] = b["bound_ii_float"]
            if (m, r) in literal_cases or r == m // 2 or r == m - 1 or r == 1:
                emit(rec)
    # Literal enumeration of every word for the tiny cases.
    for (m, r) in literal_cases:
        lit = tv_literal(tab, m, r)
        formula = tv_formula(tab, counts, m, r)
        assert lit["tv"] == formula, "literal TV differs from Lemma 1"
        assert lit["prefix_tv"] == formula, "prefix-marginal TV differs from TV(U,Q)"
        assert lit["shifted_window_tv"] == formula, "rotation invariance of windows failed"
        assert lit["middle_window_tv"] == formula, "rotation invariance of windows failed"
        assert lit["identity_words"] == counts[m][0]
        emit({
            "record": "literal",
            "model": name,
            "m": m,
            "r": r,
            "identity_words": lit["identity_words"],
            "tv": frac_str(lit["tv"]),
            "q_failure_mass": frac_str(lit["q_failure_mass"]),
            "matches_formula": True,
            "window_tv_equal": True,
        })
    emit({"record": "model_done", "model": name, "seconds": round(time.time() - t0, 2)})
    return tab, counts, profs


def transvection_length_check(tab, model, emit):
    """Compare library word length with rank(g - 1) on GL_n(F_2)."""
    n = model["size_param"]
    ident = model["identity"]
    hist = {}
    mismatches = 0
    examples = []
    for j, g in enumerate(tab.elems):
        rk = f2_rank([g[i] ^ ident[i] for i in range(n)])
        key = (rk, tab.dist[j])
        hist[key] = hist.get(key, 0) + 1
        if rk != tab.dist[j]:
            mismatches += 1
            if len(examples) < 3:
                examples.append({"rows": list(g), "rank": rk, "length": tab.dist[j]})
    emit({
        "record": "transvection_length",
        "model": model["name"],
        "rank_length_histogram": [
            {"rank_g_minus_1": a, "library_length": b, "count": c}
            for (a, b), c in sorted(hist.items())
        ],
        "mismatches": mismatches,
        "examples": examples,
    })


def symmetric_counting_bound(emit):
    """Counting lower bound m >= 2 ln(|A_N|/(1+eps^2)) / ln C(N,2), eps = 1/2."""
    for N in (10, 100, 10 ** 3, 10 ** 4, 10 ** 6):
        lnG0 = math.lgamma(N + 1) - math.log(2)
        bound = 2 * (lnG0 - math.log(1.25)) / math.log(N * (N - 1) / 2)
        emit({
            "record": "symmetric_counting_bound",
            "N": N,
            "eps2": "1/4",
            "m_lower_bound": bound,
            "ratio_to_N": bound / N,
        })


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", required=True, help="results file (JSON lines, appended)")
    ap.add_argument("--quick", action="store_true", help="skip GL_4(F_2)")
    args = ap.parse_args()

    here = __file__
    with open(here, "rb") as fh:
        script_hash = hashlib.sha256(fh.read()).hexdigest()
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True
        ).stdout.strip()
    except Exception:
        commit = "unknown"

    out = open(args.out, "a")

    def emit(rec):
        rec = dict(rec)
        rec["unit"] = "WP1a"
        out.write(json.dumps(rec, sort_keys=True) + "\n")
        out.flush()

    emit({
        "record": "run",
        "script": "scripts/check_cdense.py",
        "script_sha256": script_hash,
        "command": " ".join(["python3", "-B"] + sys.argv),
        "commit": commit,
        "python": platform.python_version(),
        "seed": None,
        "randomness": "none; deterministic exact arithmetic",
        "quick": args.quick,
    })

    # convention test: rightmost acts first, and words evaluate left to right
    a, b = (1, 0, 2), (0, 2, 1)
    assert perm_mul(a, b) == (1, 2, 0) and perm_mul(a, b)[2] == a[b[2]]

    plans = [
        (model_symmetric(2), 12, [(2, 1), (4, 2)]),
        (model_symmetric(3), 24, [(4, 1), (4, 2), (4, 3), (6, 3)]),
        (model_symmetric(4), 40, [(4, 1), (4, 2), (4, 3), (6, 2), (6, 3), (6, 4)]),
        (model_symmetric(5), 60, []),
        (model_symmetric(6), 80, []),
        (model_hypercube(1), 8, [(2, 1), (4, 2)]),
        (model_hypercube(3), 40, [(4, 2), (6, 3)]),
        (model_hypercube(6), 80, []),
        (model_hypercube(10), 120, []),
        (model_gl(2), 16, [(4, 2), (6, 3)]),
        (model_gl(3), 24, [(4, 2)]),
    ]
    if not args.quick:
        plans.append((model_gl(4), 24, []))

    mandatory = {("S_3 transpositions", 4): 27,
                 ("S_4 transpositions", 4): 120,
                 ("S_4 transpositions", 6): 3936}
    for model, kmax, literal in plans:
        tab, counts, profs = run_model(model, kmax, literal, emit)
        for (name, m), val in mandatory.items():
            if name == model["name"]:
                assert counts[m][0] == val, f"mandatory count {name} m={m}"
                emit({"record": "mandatory_count", "model": name, "m": m, "count": val})
        if model["family"] == "transvection":
            transvection_length_check(tab, model, emit)

    symmetric_counting_bound(emit)
    emit({"record": "run_done", "status": "all assertions passed"})
    out.close()
    print("all assertions passed")


if __name__ == "__main__":
    main()
