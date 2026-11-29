#!/usr/bin/env python3
"""Exact checks for proofs/l0-abelian.md (WP1b): the abelian rung G = (F_2)^n.

Model.  A library is a matrix A in F_2^{n x M}; symbol j in [M] is the
translation x -> x + a_j by column j.  A word w in [M]^m evaluates to
A c(w), where c(w) in F_2^M is the parity vector of the letter counts.
Vectors of F_2^M and F_2^n are Python integers used as bit masks.

Target law: U_A(m; g), uniform on words with A c(w) = g.

All checks are exact (integers and Fractions).  The only pseudo-random choices
are the test libraries and one sampler smoke test; their seeds are fixed below
and recorded.  Standard library only.
"""

import argparse
import hashlib
import itertools
import json
import math
import platform
import random
import subprocess
import sys
import time
from fractions import Fraction
from math import comb

SEEDS = (17, 29, 43, 101, 202)


def popcount(x):
    return bin(x).count("1")


# --------------------------------------------------------------------------
# W_l(d; M): number of length-l words over M letters whose parity vector is a
# fixed vector of Hamming weight d.
# --------------------------------------------------------------------------

def w_table(M, lmax):
    D = min(M, lmax)
    W = [[0] * (D + 2) for _ in range(lmax + 1)]
    W[0][0] = 1
    for l in range(1, lmax + 1):
        prev = W[l - 1]
        cur = W[l]
        for d in range(0, D + 1):
            val = 0
            if d >= 1:
                val += d * prev[d - 1]
            if d < M:
                val += (M - d) * prev[d + 1]
            cur[d] = val
    return W


def w_get(W, l, d):
    row = W[l]
    return row[d] if 0 <= d < len(row) else 0


def krawtchouk(M, i, j):
    return sum((-1) ** s * comb(j, s) * comb(M - j, i - s) for s in range(0, i + 1))


def w_krawtchouk(M, m, j):
    total = sum(krawtchouk(M, i, j) * (M - 2 * i) ** m for i in range(M + 1))
    assert total % (1 << M) == 0
    return total >> M


def parity_vector(word):
    c = 0
    for j in word:
        c ^= 1 << j
    return c


# --------------------------------------------------------------------------
# Exact bridge sampler for words with a prescribed parity vector
# --------------------------------------------------------------------------

def bridge_sample(M, m, target_bits, W, rng):
    """Uniform word in [M]^m whose parity vector is the set `target_bits`."""
    diff = set(target_bits)             # coordinates where current != target
    word = []
    for l in range(m, 0, -1):
        d = len(diff)
        total = w_get(W, l, d)
        assert total > 0, "infeasible parity vector for this length"
        toward = d * w_get(W, l - 1, d - 1)
        if rng.randrange(total) < toward:
            j = rng.choice(sorted(diff)) if d <= 64 else rng.choice(tuple(diff))
            diff.remove(j)
        else:
            while True:
                j = rng.randrange(M)
                if j not in diff:
                    break
            diff.add(j)
        word.append(j)
    assert not diff
    return word


def bridge_probability(M, m, target, word, W):
    """Exact probability that bridge_sample outputs `word`."""
    y = 0
    prob = Fraction(1)
    for idx, j in enumerate(word):
        l = m - idx
        d = popcount(y ^ target)
        total = w_get(W, l, d)
        if total == 0:
            return Fraction(0)
        if (y ^ target) >> j & 1:
            prob *= Fraction(w_get(W, l - 1, d - 1), total)
        else:
            prob *= Fraction(w_get(W, l - 1, d + 1), total)
        y ^= 1 << j
    return prob if y == target else Fraction(0)


# --------------------------------------------------------------------------
# Libraries
# --------------------------------------------------------------------------

def syndromes(cols, M):
    """syn[c] = A c for every c in F_2^M."""
    syn = [0] * (1 << M)
    for c in range(1, 1 << M):
        low = c & -c
        syn[c] = syn[c ^ low] ^ cols[low.bit_length() - 1]
    return syn


def random_library(n, M, seed):
    rng = random.Random(seed)
    return [rng.randrange(1 << n) for _ in range(M)]


def dual_weights(cols, n, M):
    """Weights of y^T A for all y in F_2^n."""
    out = []
    for y in range(1 << n):
        wt = sum(popcount(a & y) & 1 for a in cols)
        out.append(wt)
    return out


# --------------------------------------------------------------------------
# Check groups
# --------------------------------------------------------------------------

def check_w(emit):
    cases = 0
    for M in range(1, 7):
        W = w_table(M, 8)
        for m in range(0, 9):
            for j in range(0, M + 1):
                assert w_get(W, m, j) == w_krawtchouk(M, m, j)
                cases += 1
    for M in range(1, 5):
        W = w_table(M, 6)
        for m in range(0, 7):
            hist = {}
            for w in itertools.product(range(M), repeat=m):
                c = parity_vector(w)
                hist[c] = hist.get(c, 0) + 1
            for c in range(1 << M):
                assert hist.get(c, 0) == w_get(W, m, popcount(c))
    # tau(m) <= (m-1)!!/M^(m/2)
    for M in (4, 16, 64, 1024):
        W = w_table(M, 24)
        for m in range(2, 25, 2):
            df = 1
            for x in range(m - 1, 0, -2):
                df *= x
            assert w_get(W, m, 0) <= df * M ** (m // 2)
    emit({"record": "w_counts", "recursion_vs_krawtchouk_cases": cases,
          "recursion_vs_enumeration": "M<=4, m<=6", "pairing_bound": "checked M in 4,16,64,1024; m<=24"})


def check_bridge(emit):
    cases = []
    for (M, m, target) in [(3, 4, 0), (3, 5, 0b001), (3, 6, 0b011), (4, 6, 0b0011),
                           (5, 4, 0), (5, 5, 0b10110), (2, 6, 0), (1, 4, 0), (6, 4, 0b001111)]:
        W = w_table(M, m)
        fiber = [w for w in itertools.product(range(M), repeat=m) if parity_vector(w) == target]
        size = w_get(W, m, popcount(target))
        assert len(fiber) == size
        total = Fraction(0)
        for w in itertools.product(range(M), repeat=m):
            p = bridge_probability(M, m, target, w, W)
            if parity_vector(w) == target:
                assert p == Fraction(1, size), "bridge sampler is not uniform"
            else:
                assert p == 0
            total += p
        assert total == 1
        cases.append({"M": M, "m": m, "target_weight": popcount(target), "fiber": size})
    emit({"record": "bridge_exact_law", "cases": cases, "uniform_on_fiber": True})
    # Full library {e_i}: every fiber U(m; g) is a bridge with target g.
    for (n, m) in [(3, 4), (3, 6), (4, 6)]:
        W = w_table(n, m)
        for g in range(1 << n):
            fiber = [w for w in itertools.product(range(n), repeat=m) if parity_vector(w) == g]
            assert len(fiber) == w_get(W, m, popcount(g))
            for w in fiber:
                assert bridge_probability(n, m, g, w, W) == Fraction(1, len(fiber))
        emit({"record": "full_library_exact", "n": n, "m": m, "all_endpoints_uniform": True})
    # Smoke test at a size where enumeration is impossible; identity and parity only.
    stats = []
    for seed in SEEDS[:3]:
        rng = random.Random(seed)
        n, m = 64, 400
        W = w_table(n, m)
        ok = 0
        for _ in range(20):
            w = bridge_sample(n, m, [], W, rng)
            assert len(w) == m and parity_vector(w) == 0
            ok += 1
        g_bits = sorted(rng.sample(range(n), 37))
        w = bridge_sample(n, m + 1, g_bits, W_ext(n, m + 1), rng)
        assert parity_vector(w) == sum(1 << b for b in g_bits)
        stats.append({"seed": seed, "n": n, "m": m, "identity_words_sampled": ok, "identity_ok": True})
    emit({"record": "bridge_smoke", "runs": stats,
          "note": "implementation smoke only; no statistical conclusion"})


def W_ext(M, lmax):
    return w_table(M, lmax)


def check_restricted(emit):
    special = {
        "repeated columns": (3, [1, 1, 2, 4, 4, 7]),
        "zero column": (3, [0, 1, 2, 3, 4, 5]),
        "I | I": (3, [1, 2, 4, 1, 2, 4]),
        "periodic (first bit set)": (3, [1, 3, 5, 7, 1, 3]),
        "rank deficient": (3, [1, 2, 3, 1, 2, 3]),
    }
    libs = [(f"random seed {s}", 3, random_library(3, 6, s)) for s in SEEDS]
    libs += [(name, n, cols) for name, (n, cols) in special.items()]
    for name, n, cols in libs:
        M = len(cols)
        syn = syndromes(cols, M)
        dw = dual_weights(cols, n, M)
        for m in (4, 6):
            W = w_table(M, m)
            words_by_c = {}
            ident = 0
            for w in itertools.product(range(M), repeat=m):
                c = parity_vector(w)
                if syn[c] == 0:
                    ident += 1
                    words_by_c[c] = words_by_c.get(c, 0) + 1
            # Lemma A1: count per kernel parity vector, and the total
            kernel = [c for c in range(1 << M) if syn[c] == 0]
            for c in kernel:
                assert words_by_c.get(c, 0) == w_get(W, m, popcount(c))
            assert ident == sum(w_get(W, m, popcount(c)) for c in kernel)
            # Lemma A3: theta from the dual weights
            theta_words = Fraction((1 << n) * ident, M ** m) - 1
            theta_dual = sum(Fraction(M - 2 * wt, M) ** m for wt in dw[1:])
            assert theta_words == theta_dual
            assert theta_dual >= 0
            trivial = Fraction(w_get(W, m, 0), ident)
            tau0 = Fraction(w_get(W, m, 0), M ** m)
            assert trivial == (1 << n) * tau0 / (1 + theta_words)
            dmin = min([popcount(c) for c in kernel if c] or [None], default=None)
            emit({"record": "restricted_library", "library": name, "n": n, "M": M, "m": m,
                  "identity_words": ident, "kernel_size": len(kernel), "d_min": dmin,
                  "theta": f"{theta_words.numerator}/{theta_words.denominator}",
                  "trivial_fraction": f"{trivial.numerator}/{trivial.denominator}"})


def check_local_moves(emit):
    n, M = 8, 12
    found = None
    for seed in range(0, 2000):
        cols = random_library(n, M, 100000 + seed)
        syn = syndromes(cols, M)
        kernel = [c for c in range(1, 1 << M) if syn[c] == 0]
        dmin = min(popcount(c) for c in kernel)
        if dmin >= 5:
            found = (100000 + seed, cols, syn, kernel, dmin)
            break
    assert found is not None
    seed, cols, syn, kernel, dmin = found
    weights = {}
    for c in kernel:
        weights[popcount(c)] = weights.get(popcount(c), 0) + 1
    report = {"record": "local_moves", "seed": seed, "n": n, "M": M, "columns": cols,
              "d_min": dmin, "kernel_weight_distribution": {str(k): v for k, v in sorted(weights.items())}}
    for r in (1, 2, 3):
        by_syn = {}
        for B in itertools.product(range(M), repeat=r):
            c = parity_vector(B)
            by_syn.setdefault(syn[c], set()).add(c)
        crossing = [s for s, cs in by_syn.items() if len(cs) > 1]
        if 2 * r < dmin:
            assert not crossing, "blocks shorter than d_min/2 must preserve the parity vector"
        report[f"r={r}"] = {
            "2r_below_dmin": 2 * r < dmin,
            "syndromes_with_two_parity_vectors": len(crossing),
        }
        if crossing:
            s = crossing[0]
            c1, c2 = sorted(by_syn[s])[:2]
            assert popcount(c1 ^ c2) >= dmin and syn[c1 ^ c2] == 0
            report[f"r={r}"]["example_difference_weight"] = popcount(c1 ^ c2)
    # classes of identity words of length m that small-block moves cannot join
    for m in (4, 6, 8):
        W = w_table(M, m)
        classes = [c for c in [0] + kernel if w_get(W, m, popcount(c)) > 0]
        trivial = w_get(W, m, 0)
        total = sum(w_get(W, m, popcount(c)) for c in classes)
        report[f"m={m}"] = {"parity_classes": len(classes), "trivial_words": trivial,
                            "identity_words": total}
        if m < dmin:
            assert len(classes) == 1 and total == trivial
    emit(report)


def planting_exhaustive(n, M, m, t, emit):
    """Exact TV between the planted and the null joint laws, all matrices."""
    W = w_table(M, 3 * m)
    Wm = [w_get(W, m, d) for d in range(M + 1)]
    pc = [popcount(c) for c in range(1 << M)]
    Mm = M ** m
    two_n = 1 << n
    nmats = 1 << (n * M)
    tau = lambda l: Fraction(w_get(W, l, 0), M ** l)
    tau0 = tau(m)
    mask = two_n - 1
    by_omega = {}
    theta_sum = Fraction(0)
    if t == 1:
        for a in range(nmats):
            cols = [(a >> (n * j)) & mask for j in range(M)]
            syn = syndromes(cols, M)
            wts = [0] * (M + 1)
            for c in range(1 << M):
                if syn[c] == 0:
                    wts[pc[c]] += 1
            omega = sum(wts[d] * Wm[d] for d in range(M + 1))
            # sum over identity words of |omega * f(c) - M^m|, f = 1 if c = 0 else 2^n
            s = Wm[0] * abs(omega - Mm)
            s += (omega - Wm[0]) * abs(omega * two_n - Mm)
            rec = by_omega.setdefault(omega, [0, 0])
            rec[0] += s
            rec[1] += 1
        tv = sum(Fraction(s, Mm * nmats * omega) for omega, (s, _) in by_omega.items()) / 2
        closed = Fraction(0)
        for omega, (_, cnt) in by_omega.items():
            theta = Fraction(two_n * omega, Mm) - 1
            assert theta >= 0
            theta_sum += cnt * theta
            closed += cnt * (theta - tau0 + two_n * tau0 * (1 - theta) / (1 + theta))
        closed = closed / (2 * nmats)
        mean_theta = theta_sum / nmats
        assert tv == closed, "closed form for TV_1 differs from enumeration"
        assert mean_theta == (two_n - 1) * tau0, "E_A theta != (2^n - 1) tau(m)"
        bound = (two_n - 1) * tau0
        assert tv <= bound
        lower = bound - two_n * tau0 * bound
        assert tv >= lower
        emit({"record": "planting_t1", "n": n, "M": M, "m": m, "matrices": nmats,
              "tv": f"{tv.numerator}/{tv.denominator}", "tv_float": float(tv),
              "bound": f"{bound.numerator}/{bound.denominator}", "bound_float": float(bound),
              "lower_float": float(lower),
              "mean_theta_equals_formula": True, "closed_form_equals_enumeration": True})
        return
    assert t == 2
    total = Fraction(0)
    M2m = Mm * Mm
    acc = {}
    for a in range(nmats):
        cols = [(a >> (n * j)) & mask for j in range(M)]
        syn = syndromes(cols, M)
        kernel = [c for c in range(1 << M) if syn[c] == 0]
        wts = [0] * (M + 1)
        for c in kernel:
            wts[pc[c]] += 1
        omega = sum(wts[d] * Wm[d] for d in range(M + 1))
        om2 = omega * omega
        # rank 0: (0,0); rank 1: one zero, or equal nonzero; rank 2: the rest
        s0 = Wm[0] * Wm[0] * abs(om2 - M2m)
        nz = omega - Wm[0]
        diag = sum(wts[d] * Wm[d] * Wm[d] for d in range(1, M + 1))
        s1 = (2 * Wm[0] * nz + diag) * abs(two_n * om2 - M2m)
        s2 = (nz * nz - diag) * abs(two_n * two_n * om2 - M2m)
        acc[om2] = acc.get(om2, 0) + s0 + s1 + s2
    tv = sum(Fraction(s, M2m * nmats * om2) for om2, s in acc.items()) / 2
    bound = (2 * (two_n - 1) * (tau(m) + 2 * tau(2 * m) + tau(3 * m))
             + 2 * tau(m) + tau(2 * m))
    assert tv <= bound, "t = 2 planting bound violated"
    emit({"record": "planting_t2", "n": n, "M": M, "m": m, "matrices": nmats,
          "tv": f"{tv.numerator}/{tv.denominator}", "tv_float": float(tv),
          "bound_float": float(bound)})


def planting_table(emit):
    """Least even m with (2^n - 1) tau(m) <= 2^-40 at cryptographic sizes."""
    for n, logM in [(64, 10), (64, 16), (128, 10), (128, 16), (128, 20), (256, 16), (256, 20)]:
        M = 1 << logM
        lmax = 160
        W = w_table(M, lmax)
        found = None
        for m in range(2, lmax + 1, 2):
            tau = Fraction(w_get(W, m, 0), M ** m)
            b = ((1 << n) - 1) * tau
            if b <= Fraction(1, 1 << 40):
                found = (m, b)
                break
        assert found is not None
        m, b = found
        log2b = math.log2(b.numerator) - math.log2(b.denominator)
        emit({"record": "planting_sizes", "n": n, "log2_M": logM, "least_even_m": m,
              "log2_tv_bound": log2b, "counting_lower_bound": 2 * n / logM,
              "word_bits": m * logM, "library_bits": n * M})


def check_saturated(emit):
    for M in (6, 8, 10, 12):
        m = math.ceil((M / 2) * (math.log(M) + 3))
        m += m % 2
        W = w_table(M, m)
        unif = Fraction(M ** m, 1 << (M - 1))
        eps = max(abs(Fraction(w_get(W, m, j)) / unif - 1) for j in range(0, M + 1, 2))
        ana = math.exp(M * math.exp(-2 * m / M)) - 1
        assert float(eps) <= ana
        wmax = max(w_get(W, m, j) for j in range(0, M + 1, 2))
        accs = []
        for seed in SEEDS[:3]:
            cols = random_library(3, M, seed)
            syn = syndromes(cols, M)
            even = [c for c in range(1 << M) if syn[c] == 0 and popcount(c) % 2 == 0]
            acc = Fraction(sum(w_get(W, m, popcount(c)) for c in even), wmax * len(even))
            assert acc >= (1 - eps) / (1 + eps)
            accs.append(float(acc))
        emit({"record": "saturated", "M": M, "m": m, "eps_inf_cube": float(eps),
              "analytic_bound": ana, "acceptance_min_over_seeds": min(accs)})


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    with open(__file__, "rb") as fh:
        script_hash = hashlib.sha256(fh.read()).hexdigest()
    try:
        commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True,
                                text=True, check=True).stdout.strip()
    except Exception:
        commit = "unknown"
    out = open(args.out, "a")

    def emit(rec):
        rec = dict(rec)
        rec["unit"] = "WP1b"
        out.write(json.dumps(rec, sort_keys=True) + "\n")
        out.flush()

    emit({"record": "run", "script": "scripts/check_l0.py", "script_sha256": script_hash,
          "command": " ".join(["python3", "-B"] + sys.argv), "commit": commit,
          "python": platform.python_version(), "seeds": list(SEEDS),
          "randomness": "seeded test libraries and one smoke test; all asserted facts are exact"})
    t0 = time.time()
    check_w(emit)
    check_bridge(emit)
    check_restricted(emit)
    check_local_moves(emit)
    for (n, M, m) in [(1, 3, 2), (1, 4, 4), (1, 6, 4), (1, 8, 4), (2, 3, 2), (2, 4, 4),
                      (2, 5, 4), (2, 6, 4), (2, 6, 6), (3, 4, 4), (3, 5, 4), (3, 6, 6)]:
        planting_exhaustive(n, M, m, 1, emit)
    for (n, M, m) in [(1, 4, 4), (1, 6, 4), (1, 8, 4), (2, 4, 4), (2, 6, 4)]:
        planting_exhaustive(n, M, m, 2, emit)
    planting_table(emit)
    check_saturated(emit)
    emit({"record": "run_done", "status": "all assertions passed",
          "seconds": round(time.time() - t0, 1)})
    out.close()
    print("all assertions passed")


if __name__ == "__main__":
    main()
