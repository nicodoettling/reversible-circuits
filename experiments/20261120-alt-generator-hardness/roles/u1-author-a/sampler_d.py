#!/usr/bin/env python3
"""Exact sampler for D(N,m) in the fair-random-bit model (claim A5), with checks.

Run:  python3 -B sampler_d.py            (writes out_sampler.json)

Sampler  SampleD(N, m)      (points are 0..N-1 in the code)
-----------------------
  lam = ceil(log2 N) = (N-1).bit_length().
  1. Points.  Repeat: read lam fair bits as an integer x; accept x if x < N and
     x is not among the points accepted so far.  Stop after m accepted points
     x_1, ..., x_m.  (A uniformly random injective m-tuple.)
  2. Matching.  free = [1..m].  Repeat m/2 times: remove the smallest element a
     of free; draw j uniform in {0,...,|free|-1} by rejection from
     ceil(log2 |free|) fair bits; remove the j-th smallest element b of free;
     record the pair {a, b}.  (A uniformly random perfect matching; the i-th
     recorded pair is the pair with the i-th smallest minimum.)
  3. Output the word with the transposition (x_{2i-1} x_{2i}) at both positions
     of the i-th recorded pair.

  Truncated variant SampleD_r: every rejection loop is given at most r trials;
  if one loop fails r times the fixed identity word ((0 1), ..., (0 1)) is
  returned.  Its output is an identity word on every execution and it reads at
  most r * (m*lam + sum of the matching bit lengths) bits.

Checks in this file
  S1  idealised bijection: over all (injective tuple, matching) pairs every
      word of A(N,m) is produced exactly 2^(m/2) times (exhaustive, small cells)
  S2  bit-level exhaustive enumeration of SampleD_r for tiny cells: the output
      law is exactly (1-p) D + p delta_fallback with p the predicted abort
      probability, and every output is an identity word
  S3  seeded Monte Carlo: every output lies in A(N,m); mean number of bits
      against the exact expectation; frequency table against uniform
      (empirical, several seeds)
  S4  |A(N,m)| is not a power of two for N >= 3 (so no exact sampler with a
      bounded number of fair bits exists): grid check of the proved statement
  S5  entropy lower bound log2 |A| against the exact expected bit count
"""
import json
import math
import random
import sys
import time
from fractions import Fraction
from itertools import permutations

import lib_exact as L

t0 = time.time()


def note(msg):
    print(f"[{time.time() - t0:7.1f}s] {msg}", flush=True)


class Abort(Exception):
    pass


class RandomBits:
    """Fair bits from a seeded Mersenne twister (for Monte Carlo only)."""

    def __init__(self, seed):
        self.rng = random.Random(seed)
        self.used = 0

    def bits(self, b):
        self.used += b
        return self.rng.getrandbits(b) if b else 0


class ScriptedBits:
    """Fair bits read from a fixed bit string (for exhaustive enumeration)."""

    def __init__(self, value, length):
        self.value = value
        self.length = length
        self.used = 0

    def bits(self, b):
        if self.used + b > self.length:
            raise RuntimeError("script exhausted")
        shift = self.length - self.used - b
        x = (self.value >> shift) & ((1 << b) - 1)
        self.used += b
        return x


def uniform_below(src, s, max_trials=None):
    """Exact uniform draw from {0,...,s-1} by rejection; (s-1).bit_length() bits per trial."""
    if s == 1:
        return 0
    b = (s - 1).bit_length()
    trials = 0
    while True:
        x = src.bits(b)
        trials += 1
        if x < s:
            return x
        if max_trials is not None and trials >= max_trials:
            raise Abort()


def sample_D(N, m, src, max_trials=None):
    """Return a word (list of m transpositions (a,b), a<b) distributed as D(N,m).

    With max_trials = r the truncated sampler SampleD_r is run instead."""
    assert m % 2 == 0 and 2 <= m <= N
    lam = (N - 1).bit_length()
    try:
        pts = []
        seen = set()
        while len(pts) < m:
            trials = 0
            while True:
                x = src.bits(lam)
                trials += 1
                if x < N and x not in seen:
                    break
                if max_trials is not None and trials >= max_trials:
                    raise Abort()
            seen.add(x)
            pts.append(x)
        free = list(range(m))
        word = [None] * m
        i = 0
        while free:
            a = free.pop(0)
            j = uniform_below(src, len(free), max_trials)
            b = free.pop(j)
            x, y = pts[2 * i], pts[2 * i + 1]
            t = (x, y) if x < y else (y, x)
            word[a] = t
            word[b] = t
            i += 1
        return word
    except Abort:
        return [(0, 1)] * m


def sparse_is_identity(word):
    """Identity test that stores images of touched points only (any N)."""
    img = {}
    for (a, b) in word:
        ia, ib = img.get(a, a), img.get(b, b)
        img[a], img[b] = ib, ia
    return all(k == v for k, v in img.items())


def expected_bits(N, m):
    """Exact expected number of fair bits read by SampleD(N, m)."""
    lam = (N - 1).bit_length()
    e = sum(Fraction(lam * 2 ** lam, N - j) for j in range(m))
    for s in range(m - 1, 1, -2):
        b = (s - 1).bit_length()
        e += Fraction(b * 2 ** b, s)
    return e


def abort_probability(N, m, r):
    """Exact probability that SampleD_r returns the fallback word."""
    lam = (N - 1).bit_length()
    ok = Fraction(1)
    for j in range(m):
        ok *= 1 - (1 - Fraction(N - j, 2 ** lam)) ** r
    for s in range(m - 1, 1, -2):
        b = (s - 1).bit_length()
        ok *= 1 - (1 - Fraction(s, 2 ** b)) ** r
    return 1 - ok


def max_bits(N, m, r):
    lam = (N - 1).bit_length()
    return r * (m * lam + sum((s - 1).bit_length() for s in range(m - 1, 1, -2)))


out = {"script": "sampler_d.py", "python": sys.version.split()[0]}
all_ok = True

# ---------------------------------------------------------------- S1
s1 = {}
for (N, m) in [(2, 2), (3, 2), (4, 4), (5, 4), (6, 4), (6, 6), (7, 6)]:
    def all_matchings(free):
        if not free:
            yield []
            return
        a = free[0]
        for j in range(1, len(free)):
            b = free[j]
            rest = free[1:j] + free[j + 1:]
            for mt in all_matchings(rest):
                yield [(a, b)] + mt
    counts = {}
    for pts in permutations(range(N), m):
        for mt in all_matchings(list(range(m))):
            word = [None] * m
            for i, (a, b) in enumerate(mt):
                x, y = pts[2 * i], pts[2 * i + 1]
                t = (x, y) if x < y else (y, x)
                word[a] = t
                word[b] = t
            w = tuple(word)
            counts[w] = counts.get(w, 0) + 1
    ok = (len(counts) == L.size_A(N, m)) and all(c == 2 ** (m // 2) for c in counts.values()) \
        and all(L.in_A(w) and L.is_identity_word(w, N) for w in counts)
    s1[f"{N},{m}"] = {"distinct_outputs": len(counts), "size_A": L.size_A(N, m),
                      "each_word_hit": 2 ** (m // 2), "ok": ok}
    all_ok &= ok
out["S1_bijection"] = s1
note(f"S1 done ok={all(v['ok'] for v in s1.values())}")

# ---------------------------------------------------------------- S2
s2 = {}
for (N, m, r) in [(2, 2, 2), (3, 2, 3), (4, 2, 3), (4, 4, 2), (5, 4, 1), (6, 4, 1), (5, 2, 3)]:
    Lbits = max_bits(N, m, r)
    counts = {}
    weight_total = 0
    for value in range(2 ** Lbits):
        src = ScriptedBits(value, Lbits)
        w = tuple(sample_D(N, m, src, max_trials=r))
        counts[w] = counts.get(w, 0) + 1
    total = 2 ** Lbits
    p = abort_probability(N, m, r)
    fallback = tuple([(0, 1)] * m)
    A = L.size_A(N, m)
    ok = all(L.is_identity_word(w, N) for w in counts)
    for w, c in counts.items():
        pred = (1 - p) * Fraction(1, A) if L.in_A(w) else Fraction(0)
        if w == fallback:
            pred += p
        if Fraction(c, total) != pred:
            ok = False
    if sum(1 for w in counts if L.in_A(w)) != A:
        ok = False
    s2[f"{N},{m},r={r}"] = {"script_bits": Lbits, "abort_probability": f"{p.numerator}/{p.denominator}",
                           "outputs": len(counts), "ok": ok}
    all_ok &= ok
    note(f"S2 {(N, m, r)} bits={Lbits} ok={ok}")
out["S2_bit_level_exhaustive"] = s2

# ---------------------------------------------------------------- S3
s3 = {}
for (N, m, trials) in [(4, 4, 36000), (6, 4, 54000), (8, 6, 60000), (64, 8, 20000), (2 ** 16, 16, 5000),
                       (2 ** 64, 64, 500), (10 ** 9 + 7, 40, 1000)]:
    per_seed = []
    exp_bits = expected_bits(N, m)
    for seed in (20261120, 1, 2, 3):
        src = RandomBits(seed)
        freq = {}
        good = True
        for _ in range(trials):
            w = sample_D(N, m, src)
            if not (L.in_A(w) and sparse_is_identity(w)):
                good = False
            if N <= 8:
                freq[tuple(w)] = freq.get(tuple(w), 0) + 1
        rec = {"seed": seed, "all_outputs_in_A": good, "mean_bits": src.used / trials}
        if N <= 8:
            A = L.size_A(N, m)
            expct = trials / A
            chi2 = sum((c - expct) ** 2 / expct for c in freq.values()) + (A - len(freq)) * expct
            rec["chi2"] = chi2
            rec["chi2_dof"] = A - 1
            rec["chi2_z"] = (chi2 - (A - 1)) / math.sqrt(2 * (A - 1))
        per_seed.append(rec)
        all_ok &= good
    s3[f"{N},{m}"] = {"trials_per_seed": trials, "exact_expected_bits": float(exp_bits),
                      "log2_size_A": math.log2(L.size_A(N, m)), "per_seed": per_seed}
    note(f"S3 {(N, m)} expected_bits={float(exp_bits):.2f} means={[round(x['mean_bits'], 2) for x in per_seed]}")
out["S3_monte_carlo"] = s3

# ---------------------------------------------------------------- S4, S5
s4_ok = True
for N in range(3, 200):
    for m in range(2, N + 1, 2):
        a = L.size_A(N, m)
        if a & (a - 1) == 0:
            s4_ok = False
out["S4_size_A_not_power_of_two_3<=N<200"] = s4_ok
all_ok &= s4_ok
s5 = []
for lam in (8, 16, 32, 64, 128, 256):
    N = 2 ** lam
    for m in (2, 4, 8, 16, 32, 64):
        if 4 * m * m > N:
            continue
        A = L.size_A(N, m)
        ent = math.log2(A)
        eb = float(expected_bits(N, m))
        s5.append({"lambda": lam, "m": m, "log2_size_A": ent, "expected_bits": eb, "ratio": eb / ent,
                   "simple_upper_bound_lam*m*N/(N-m+1)+(m-2)*ceil(log2(m-1))":
                       lam * m * N / (N - m + 1) + (m - 2) * max(0, (m - 2).bit_length())})
        if not (ent <= eb):
            all_ok = False
out["S5_bits_vs_entropy"] = s5

out["all_ok"] = bool(all_ok)
out["seconds"] = round(time.time() - t0, 1)
with open("out_sampler.json", "w") as fh:
    json.dump(out, fh, indent=1, sort_keys=True)
note(f"ALL OK = {all_ok}")
sys.exit(0 if all_ok else 1)
