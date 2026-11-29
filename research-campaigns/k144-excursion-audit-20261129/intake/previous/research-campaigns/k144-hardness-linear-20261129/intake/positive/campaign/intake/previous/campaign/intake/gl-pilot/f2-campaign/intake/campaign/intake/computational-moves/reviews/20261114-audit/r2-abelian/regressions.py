#!/usr/bin/env python3
"""R2 exact finite audit. Independent enumeration; no author code imports."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
import hashlib
from itertools import permutations, product
from math import comb, prod
from pathlib import Path
import json
import platform
import subprocess
import time


def counts(M, m):
    hist = [0] * (1 << M)
    hist[0] = 1
    for _ in range(m):
        nxt = [0] * len(hist)
        for c, mass in enumerate(hist):
            for j in range(M):
                nxt[c ^ (1 << j)] += mass
        hist = nxt
    assert sum(hist) == M ** m
    return hist


def return_count(M, m):
    numerator = sum(comb(M, i) * (M - 2 * i) ** m for i in range(M + 1))
    assert numerator % (1 << M) == 0
    return numerator // (1 << M)


def rank(vectors):
    pivots = {}
    for x in vectors:
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                break
    return len(pivots)


def syndrome(cols, c):
    out = 0
    for j, col in enumerate(cols):
        if (c >> j) & 1:
            out ^= col
    return out


def parity(w):
    out = 0
    for j in w:
        out ^= 1 << j
    return out


def rank_law(number, dimension):
    law = {0: F(1)}
    for _ in range(number):
        nxt = defaultdict(F)
        for r, mass in law.items():
            dep = F(1 << r, 1 << dimension)
            nxt[r] += mass * dep
            if r < dimension:
                nxt[r + 1] += mass * (1 - dep)
        law = dict(nxt)
    assert sum(law.values()) == 1
    return law


def saturated_tv(n, M, t):
    L = M - 1
    out = F(0)
    for rho, pr in rank_law(t, L).items():
        for s, ps in rank_law(n, L - rho).items():
            exponent = t * s - n * rho
            ratio = F(2) ** exponent
            out += pr * ps * max(1 - ratio, 0)
    return out


def exact_joint(n, M, m, t):
    """Aggregate literal parity-tuple/matrix masses, not the claimed TV formula."""
    weights = counts(M, m)
    active = [c for c, mass in enumerate(weights) if mass]
    matrices = []
    for cols in product(range(1 << n), repeat=M):
        kernel = frozenset(c for c in active if syndrome(cols, c) == 0)
        omega = sum(weights[c] for c in kernel)
        assert omega > 0
        matrices.append((kernel, omega))
    totals = Counter()
    full_rank_mass = 0
    word_mass = M ** (m * t)
    for cs in product(active, repeat=t):
        rho = rank(cs)
        mass = prod(weights[c] for c in cs)
        if rho == t:
            full_rank_mass += mass
        for kernel, omega in matrices:
            if all(c in kernel for c in cs):
                totals[omega, rho] += mass
    tv = F(0)
    planted_total = F(0)
    null_total = F(0)
    for (omega, rho), mass in totals.items():
        p = F(mass, word_mass * (1 << (n * (M - rho))))
        q = F(mass, (1 << (n * M)) * omega ** t)
        planted_total += p
        null_total += q
        tv += abs(p - q) / 2
    assert planted_total == null_total == 1
    tau = lambda l: F(counts(M, l)[0], M ** l)
    bound = (t * ((1 << n) - 1)
             * sum(comb(t, k) * tau(m * (k + 1)) for k in range(t + 1))
             + sum(comb(t, k) * tau(m * k) for k in range(1, t + 1)))
    assert tv <= bound
    rank_prob = F(full_rank_mass, word_mass)
    if t > M - n:
        assert tv >= rank_prob * (1 - F(1, 1 << t))
    if t > M - 1 - n:
        assert tv >= rank_prob * (1 - F(1, 1 << t))
    return {"n": n, "M": M, "m": m, "t": t, "tv": tv,
            "A7_2_bound": bound, "full_rank_probability": rank_prob,
            "rank_lower_bound": rank_prob * (1 - F(1, 1 << t)),
            "saturated_limit_tv": saturated_tv(n, M, t),
            "single_sample_bound": ((1 << n) - 1) * tau(m)}


def run(emit):
    # A1/A2 boundaries, literally enumerate counts, including odd and zero.
    checked = 0
    lower_failures = []
    for n in range(1, 6):
        for m in range(0, 13, 2):
            theta = F((1 << (n - 1)) * counts(n, m)[0], n ** m) - 1
            spectral = sum(F(comb(n, i), 2) * F(n - 2 * i, n) ** m
                           for i in range(1, n))
            assert theta == spectral
            lower = n * F(n - 2, n) ** m
            if lower > theta:
                lower_failures.append({"n": n, "m": m, "theta": theta,
                                       "claimed_lower": lower})
            if n >= 3:
                assert theta >= lower
            checked += 1
    assert any(x["n"] == 1 and x["m"] == 2 for x in lower_failures)
    assert any(x["n"] == 2 and x["m"] == 0 for x in lower_failures)
    emit("R2-CUBE", checked=checked, lower_failures=lower_failures)

    # Every A, every endpoint, all parities, degenerate matrices included.
    cases = 0
    for n in (0, 1, 2):
        for M in range(1, 5):
            for cols in product(range(1 << n), repeat=M):
                for m in range(0, 7):
                    W = counts(M, m)
                    hist = Counter()
                    for w in product(range(M), repeat=m):
                        hist[syndrome(cols, parity(w))] += 1
                    for g in range(1 << n):
                        total = sum(W[c] for c in range(1 << M)
                                    if syndrome(cols, c) == g)
                        assert total == hist[g]
                        fourier = sum((-1) ** ((g & y).bit_count() % 2)
                                      * F(sum((-1) ** ((a & y).bit_count() % 2)
                                              for a in cols), M) ** m
                                      for y in range(1 << n)) / (1 << n)
                        assert fourier == F(total, M ** m)
                    cases += 1
    emit("R2-COUNTS-SPECTRUM", matrix_length_cases=cases,
         scope="n=0..2, M=1..4, m=0..6, all matrices/endpoints; exact")

    # A5 consequence as written is false at odd length: only one parity class.
    cols = (1, 2, 4, 8, 15)
    kernel = [c for c in range(32) if syndrome(cols, c) == 0]
    assert kernel == [0, 31]
    W = counts(5, 5)
    active = [c for c in kernel if W[c]]
    assert active == [31] and W[31] == 120
    start = tuple(range(5))
    reached = {start}
    todo = [start]
    while todo:
        w = todo.pop()
        for i in range(4):
            v = list(w)
            v[i], v[i + 1] = v[i + 1], v[i]
            v = tuple(v)
            if v not in reached:
                reached.add(v)
                todo.append(v)
    assert len(reached) == 120 and all(syndrome(cols, parity(w)) == 0 for w in reached)
    emit("R2-ODD-CONFINEMENT", n=4, M=5, m=5, r=2, columns=cols,
         dmin=5, parity_classes=active, connected_words=len(reached),
         finding="2r<dmin and one matching nonzero codeword do not imply reducibility at odd m")

    # A6' bound can be vacuous even though length-r factoring is easy.
    cols = (66, 226, 144, 75, 221, 83, 239, 74, 100, 249, 32, 76)
    dmin = min(c.bit_count() for c in range(1, 1 << 12) if syndrome(cols, c) == 0)
    assert dmin == 5
    canonical = {}
    groups = defaultdict(list)
    for b in product(range(12), repeat=2):
        h = syndrome(cols, parity(b))
        canonical.setdefault(h, b)
        groups[h].append(b)
    assert all(parity(b) == parity(canonical[syndrome(cols, parity(b))])
               for b in product(range(12), repeat=2))
    maxW = max(counts(12, 2))
    collision_bound = sum(F(len(bs), 12 ** 2) * F(maxW, len(bs)) for bs in groups.values())
    assert collision_bound > 1
    emit("R2-FACTORING", n=8, M=12, r=2, columns=cols, dmin=dmin,
         syndromes=len(groups), nonzero_finder_success=0,
         claimed_collision_upper_bound=collision_bound,
         factorizer="store first of all 144 ordered pairs per syndrome")

    # A8: rank(A) is not rank([A;1...1]), and g in im A need not suffice.
    witnesses = []
    for cols, n, m, g in [((1, 1), 1, 4, 1), ((1,), 1, 2, 1),
                           ((0, 0), 1, 3, 0), ((0, 0), 1, 4, 1),
                           ((1, 2, 3), 2, 5, 0), ((1, 2, 4, 8), 4, 2, 15)]:
        M = len(cols)
        affine = [c for c in range(1 << M)
                  if syndrome(cols, c) == g and c.bit_count() % 2 == m % 2]
        words = sum(counts(M, m)[c] for c in affine)
        witnesses.append({"columns": cols, "n": n, "m": m, "g": g,
                          "rank_A": rank(cols), "affine_size": len(affine),
                          "word_fiber_size": words})
    assert witnesses[0]["rank_A"] == 1 and witnesses[0]["affine_size"] == 0
    assert witnesses[-1]["affine_size"] == 1 and witnesses[-1]["word_fiber_size"] == 0
    emit("R2-REACHABILITY", cases=witnesses)

    # A7 new t>=3 exact finite tests, including t at and beyond alleged budget.
    params = [(1, 3, 0, 3), (1, 3, 2, 2), (1, 4, 8, 3), (1, 4, 20, 3),
              (1, 4, 8, 4), (2, 4, 6, 2), (2, 4, 6, 3), (1, 5, 40, 4)]
    for args in params:
        emit("R2-JOINT", **exact_joint(*args))

    # Actual finite parameters with a tiny single-sample bound and large joint TV.
    # q differs from uniform-even parity by pointwise relative error <= cube_defect.
    n, M, m, t = 1, 17, 1000, 16
    cube_defect = F((1 << (M - 1)) * return_count(M, m), M ** m) - 1
    assert 0 <= cube_defect < F(1, 10 ** 30)
    tv_limit = saturated_tv(n, M, t)
    comparison_loss = t * cube_defect / 2 + t * cube_defect / (1 - cube_defect)
    finite_lower = tv_limit - comparison_loss
    delta = ((1 << n) - 1) * F(return_count(M, m), M ** m)
    assert finite_lower > F(1, 4) and delta < F(1, 65535)
    emit("R2-BUDGET", n=n, M=M, m=m, t=t,
         saturated_limit_tv=tv_limit, finite_tv_lower=finite_lower,
         comparison_loss=comparison_loss, cube_defect=cube_defect,
         single_sample_bound=delta,
         finding="t=M-n, single bound near 2^-16, joint TV > 1/4")

    # Rank-only saturated boundary sequence: one-sample delta tends to zero.
    for M in (5, 9, 17, 33, 65):
        L = M - 1
        full_rank = rank_law(L, L)[L]
        lower = full_rank * (1 - F(1, 1 << L))
        assert lower > F(1, 4)
        emit("R2-BUDGET-SEQUENCE", n=1, M=M, t=L,
             saturated_delta=F(1, 1 << L), full_rank_probability=full_rank,
             rank_event_tv_lower=lower)

    # Exact A8 rational envelope, no floating-point exp/real Bernoulli primitive.
    checked = 0
    for M, m in ((1, 3), (2, 4), (3, 7), (4, 10), (5, 14)):
        W = counts(M, m)
        envelope = max(W[c] for c in range(1 << M) if c.bit_count() % 2 == m % 2)
        for cols in product(range(2), repeat=M):
            for g in (0, 1):
                affine = [c for c in range(1 << M)
                          if syndrome(cols, c) == g and c.bit_count() % 2 == m % 2]
                if not affine:
                    continue
                omega = sum(W[c] for c in affine)
                assert omega > 0
                acceptance = F(omega, len(affine) * envelope)
                for c in affine:
                    accepted = F(1, len(affine)) * F(W[c], envelope) / acceptance
                    assert accepted == F(W[c], omega)
                checked += 1
    emit("R2-A8-RATIONAL-ENVELOPE", checked_affine_systems=checked,
         status="proposed repair check only; not a fresh-review certification")

    # Historical general-lemma regressions: treated as dependencies, not re-audits.
    ts = []
    for i in range(4):
        for j in range(i + 1, 4):
            p = list(range(4))
            p[i], p[j] = p[j], p[i]
            ts.append(tuple(p))
    fs = Counter(tuple(a[b[i]] for i in range(4)) for a, b in product(ts, repeat=2))
    bridge_count = sum(f ** 2 for f in fs.values())
    assert bridge_count == 120
    mirror_tv = sum(f ** 2 * abs(F(1, bridge_count) - F(1, 36 * f))
                    for f in fs.values()) / 2
    assert mirror_tv == F(2, 15)
    pair_masses = sorted({F(1, 36 * f) for f in fs.values()})
    assert len(pair_masses) > 1
    emit("R2-INHERITED-S4", mirror_tv=mirror_tv, pair_masses=pair_masses,
         observation="exchangeable within equal-product pairs, not uniform on all pairs")

    # CP-1: exact canonical support-restriction regression, no product inference.
    gamma = F(1, 10)
    pA, pC, pD = F(21, 2000), F(1, 20), F(879, 1000)
    assert 2 * pA + 2 * pC + pD == 1
    incidences = {"x": 2 * pC, "e_b": pA + pC, "f_b": pA}
    assert all(p <= gamma for p in incidences.values())
    two_hits = 2 * pA / 2
    second = F(21, 221)
    assert two_hits > gamma ** 2 and second < gamma
    emit("R2-INHERITED-CP1", posterior_A=pA, posterior_C=pC, posterior_D=pD,
         incidences=incidences, two_hits=two_hits, false_product=gamma ** 2,
         second_residual=second,
         applicability="A7 uses conditional likelihood ratios and union bounds, not the refuted marginal product")

    # Exact fair-bit obstruction: full cube n=3,m=2 has three equiprobable words.
    assert counts(3, 2)[0] == 3
    assert all((1 << k) % 3 for k in range(100))
    emit("R2-FAIR-BITS", M=3, m=2, identity_words=3,
         reason="finite fair-bit depth only gives dyadic probabilities; 1/3 needs unbounded rejection")


def encode(x):
    if isinstance(x, F):
        return str(x.numerator) + "/" + str(x.denominator)
    raise TypeError(type(x).__name__)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    with args.out.open("w") as out:
        def emit(record, **fields):
            out.write(json.dumps({"record": record, **fields}, default=encode, sort_keys=True) + "\n")
            out.flush()
            print(record, flush=True)
        emit("run", command="python3 -B " + " ".join(__import__("sys").argv),
             python=platform.python_version(), seeds=None,
             randomness="none; exhaustive integers/Fractions",
             script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             commit=subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip())
        run(emit)
        emit("run_done", status="all assertions passed", seconds=time.monotonic() - start)


if __name__ == "__main__":
    main()
