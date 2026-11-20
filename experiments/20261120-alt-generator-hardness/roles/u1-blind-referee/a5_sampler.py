#!/usr/bin/env python3
"""A5: exact sampler for D(N,m) from fair bits, exactness check, bit-cost data.

Sampler D-SAMP(N,m):
  1. uniform perfect matching of positions 0..m-1: repeatedly pair the smallest
     unmatched position with a uniform choice among the other unmatched ones;
  2. m distinct points x_0..x_{m-1} of [N], drawn sequentially uniformly
     (rejection of repeats); transposition tau_j = (x_{2j}, x_{2j+1});
  3. write tau_j at both positions of the j-th pair (pairs ordered by first position).
Uniform integers in {0..k-1} from fair bits: rejection with ceil(log2 k) bits.
Truncated variant: at most K trials per uniform draw; on failure output the
fixed identity word ((0 1))^m.
Exactness: the map (matching choices, ordered distinct point sequence) -> word
is exactly 2^(m/2)-to-1 onto A(N,m) (checked by enumeration below).
Run: python3 -B a5_sampler.py -> a5_sampler.json
"""
import itertools
import json
import math
import random
import sys
from fractions import Fraction

from common import A_count, dfact, is_identity_word


class Bits:
    def __init__(self, seed):
        self.r = random.Random(seed)
        self.used = 0

    def bit(self):
        self.used += 1
        return self.r.getrandbits(1)


class Budget:
    def __init__(self, T):
        self.T = T          # None = unlimited
        self.trials = 0


def uniform_below(k, bits, budget):
    """uniform in {0..k-1}; each trial uses ceil(log2 k) bits; None on budget exhaustion."""
    if k == 1:
        return 0
    b = (k - 1).bit_length()
    while True:
        if budget.T is not None and budget.trials >= budget.T:
            return None
        budget.trials += 1
        x = 0
        for _ in range(b):
            x = 2 * x + bits.bit()
        if x < k:
            return x


def sample_D(N, m, bits, T=None):
    """exact sampler; with a global trial budget T it returns None on exhaustion.
    A point trial draws ceil(log2 N) bits and succeeds iff x < N and x unused."""
    budget = Budget(T)
    unmatched = list(range(m))
    pairs = []
    while unmatched:
        a = unmatched.pop(0)
        j = uniform_below(len(unmatched), bits, budget)
        if j is None:
            return None
        b = unmatched.pop(j)
        pairs.append((a, b))
    used = set()
    xs = []
    lam = (N - 1).bit_length()
    while len(xs) < m:
        if T is not None and budget.trials >= T:
            return None
        budget.trials += 1
        x = 0
        for _ in range(lam):
            x = 2 * x + bits.bit()
        if x < N and x not in used:
            used.add(x)
            xs.append(x)
    word = [None] * m
    for j, (a, b) in enumerate(pairs):
        t = tuple(sorted((xs[2 * j], xs[2 * j + 1])))
        word[a] = t
        word[b] = t
    return tuple(word)


def sample_D_truncated(N, m, bits, T):
    w = sample_D(N, m, bits, T)
    if w is None:
        return ((0, 1),) * m, True
    return w, False


def exact_expected_bits(N, m):
    lam = (N - 1).bit_length()
    e = sum(Fraction(lam * 2 ** lam, N - i) for i in range(m))
    for k in range(m - 1, 1, -2):
        b = (k - 1).bit_length()
        e += Fraction(b * 2 ** b, k)
    return e


def exactness_check(N, m):
    """enumerate all (matching choice sequence, ordered distinct points)."""
    counts = {}
    choice_ranges = [range(m - 1 - 2 * i) for i in range(m // 2)]
    for choices in itertools.product(*choice_ranges):
        unmatched = list(range(m))
        pairs = []
        for j in choices:
            a = unmatched.pop(0)
            b = unmatched.pop(j)
            pairs.append((a, b))
        for xs in itertools.permutations(range(N), m):
            word = [None] * m
            for jj, (a, b) in enumerate(pairs):
                t = tuple(sorted((xs[2 * jj], xs[2 * jj + 1])))
                word[a] = t
                word[b] = t
            w = tuple(word)
            counts[w] = counts.get(w, 0) + 1
    ok = (len(counts) == A_count(N, m) and set(counts.values()) == {2 ** (m // 2)}
          and all(is_identity_word(N, w) for w in counts))
    return ok, len(counts)


def main():
    out = {"python": sys.version, "exactness": [], "cost": []}
    for (N, m) in [(2, 2), (4, 2), (4, 4), (5, 4), (6, 4), (6, 6), (7, 6), (8, 6)]:
        ok, n = exactness_check(N, m)
        assert ok, (N, m)
        out["exactness"].append({"N": N, "m": m, "distinct_words": n, "each_hit_2^(m/2)_times": ok})
    # empirical frequency test on a tiny case (several seeds)
    N, m = 5, 4
    target = A_count(N, m)
    for seed in (1, 2, 3):
        bits = Bits(seed)
        freq = {}
        T = 120000
        for _ in range(T):
            w = sample_D(N, m, bits)
            freq[w] = freq.get(w, 0) + 1
        chi2 = sum((c - T / target) ** 2 / (T / target) for c in freq.values()) + (target - len(freq)) * T / target
        out.setdefault("chi2_N5_m4", []).append({"seed": seed, "support": len(freq), "target_support": target,
                                                 "chi2": chi2, "dof": target - 1})
    # bit cost versus entropy log2|A|
    for lam in (8, 16, 32, 64):
        for N in (2 ** lam, 2 ** lam - 1, 2 ** (lam - 1) + 1):
            for m in (4, 16, 64):
                if 4 * m * m > N:
                    continue
                for seed in (11, 12, 13):
                    bits = Bits(seed * 1000 + lam)
                    reps = 400
                    tot = 0
                    for _ in range(reps):
                        before = bits.used
                        w = sample_D(N, m, bits)
                        assert is_identity_word(N, w) if N <= 64 else True
                        tot += bits.used - before
                    ent = math.log2(dfact(m - 1)) + sum(math.log2(N - i) for i in range(m)) - m / 2
                    bound_pow2 = m * lam / (1 - m / N) + sum(2 * math.ceil(math.log2(k)) for k in range(1, m, 2) if k > 1)
                    bound_gen = 2 * m * lam * N / (N - m) + sum(2 * math.ceil(math.log2(k)) for k in range(1, m, 2) if k > 1)
                    out["cost"].append({"lambda": lam, "N": N, "m": m, "seed": seed, "mean_bits": tot / reps,
                                        "exact_expected_bits": float(exact_expected_bits(N, m)),
                                        "entropy_log2|A|": ent,
                                        "proved_expected_bound": bound_pow2 if N == 2 ** lam else bound_gen})
    # truncated sampler (global budget T = 12m + 16*lambda trials): abort frequency
    trunc = []
    for (N, m) in [(5, 4), (6, 4), (16, 4), (64, 8)]:
        lam = (N - 1).bit_length()
        for T in (3 * m // 2 + 2, 3 * m, 12 * m + 16 * lam):
            bits = Bits(777 + T + N)
            aborts = 0
            reps = 20000
            for _ in range(reps):
                w, ab = sample_D_truncated(N, m, bits, T)
                assert is_identity_word(N, w)
                aborts += ab
            trunc.append({"N": N, "m": m, "budget_T": T, "abort_rate": aborts / reps,
                          "proved_bound_if_T=12m+16lam": (2.0 ** -lam) if T == 12 * m + 16 * lam else None})
    out["truncated"] = trunc
    with open("a5_sampler.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out["exactness"]))
    print(json.dumps(out["chi2_N5_m4"]))
    for c in out["cost"]:
        if c["seed"] == 11:
            print(c)
    print(trunc)


if __name__ == "__main__":
    main()
