#!/usr/bin/env python3
"""Checks for source-audit.md (WP2): the Pauli / transvection dictionary.

Conventions follow arXiv:2603.19110v1, Section 3.  A phase-free n-qubit Pauli
is a vector (a | b) in F_2^{2n}; here the low n bits of an integer hold `a`
and the high n bits hold `b`.  The symplectic product is
(a1|b1) . (a2|b2) = a1.b2 + a2.b1.  The symplectic transvection of v is
T_v(w) = w + (v . w) v.

Parts 1-3 are exhaustive and exact.  Parts 4-5 use seeded pseudo-random
instances (seeds recorded) and report counts; they illustrate an obstruction
and are labelled empirical in the write-up.  Standard library only.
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

SEEDS = (17, 29, 43)


def popcount(x):
    return bin(x).count("1")


def symp(u, v, n):
    mask = (1 << n) - 1
    return (popcount((u & mask) & (v >> n)) + popcount((v & mask) & (u >> n))) & 1


def transvect(v, w, n):
    return w ^ v if symp(v, w, n) else w


def as_table(v, n):
    return tuple(transvect(v, w, n) for w in range(1 << (2 * n)))


def compose(f, g):
    """(f o g)(w) = f[g[w]]."""
    return tuple(f[x] for x in g)


def check_dictionary(n, emit):
    dim = 2 * n
    size = 1 << dim
    ident = tuple(range(size))
    tabs = {v: as_table(v, n) for v in range(1, size)}
    for v, t in tabs.items():
        assert compose(t, t) == ident                      # involution
        for w1 in range(size):                             # preserves the form
            for w2 in range(w1 + 1, size):
                assert symp(t[w1], t[w2], n) == symp(w1, w2, n)
    commute_ok = 0
    for u in range(1, size):
        for v in range(u + 1, size):
            comm = compose(tabs[u], tabs[v]) == compose(tabs[v], tabs[u])
            assert comm == (symp(u, v, n) == 0)
            commute_ok += 1
    # conjugation: T_b T_a T_b = T_{T_b(a)}  (Hurwitz move on labels)
    for a in range(1, size):
        for b in range(1, size):
            lhs = compose(tabs[b], compose(tabs[a], tabs[b]))
            assert lhs == tabs[transvect(b, a, n)]
    # transitivity on nonzero vectors in at most two transvections
    for w1 in range(1, size):
        for w2 in range(1, size):
            if w1 == w2:
                continue
            if symp(w1, w2, n):
                assert transvect(w1 ^ w2, w1, n) == w2
            else:
                assert any(symp(w1, z, n) and symp(z, w2, n) for z in range(1, size))
    emit({"record": "transvection_dictionary", "n": n, "vectors": size - 1,
          "involution_and_symplectic": True, "commute_iff_orthogonal_pairs": commute_ok,
          "conjugation_T_b_T_a_T_b_equals_T_of_T_b_a": True,
          "transitive_on_nonzero_vectors": True})
    return tabs


def isotropic_subspaces(n, k):
    """All k-dimensional isotropic subspaces of F_2^{2n}, as frozensets of vectors."""
    size = 1 << (2 * n)
    found = set()

    def span(basis):
        s = {0}
        for b in basis:
            s |= {x ^ b for x in s}
        return frozenset(s)

    def rec(basis, sp):
        if len(basis) == k:
            found.add(sp)
            return
        for v in range(1, size):
            if v in sp:
                continue
            if all(symp(v, b, n) == 0 for b in basis):
                rec(basis + [v], span(basis + [v]))

    rec([], frozenset({0}))
    return found


def outer_sum(vectors, dim):
    """sum of v v^T over F_2, as a tuple of row integers."""
    rows = [0] * dim
    for v in vectors:
        for i in range(dim):
            if (v >> i) & 1:
                rows[i] ^= v
    return tuple(rows)


def check_commuting_products(n, tabs, emit):
    dim = 2 * n
    size = 1 << dim
    ident = tuple(range(size))
    zero = tuple([0] * dim)
    stats = {}
    for k in range(1, n + 1):
        subs = isotropic_subspaces(n, k)
        all_product_identity = 0
        for sp in subs:
            vecs = sorted(x for x in sp if x)
            # product of ALL nonzero vectors' transvections
            prod = ident
            for v in vecs:
                prod = compose(prod, tabs[v])
            is_id = prod == ident
            assert is_id == (outer_sum(vecs, dim) == zero)
            assert is_id == (k >= 3)
            all_product_identity += is_id
            # every sub-multiset with multiplicities 0/1: identity iff sum v v^T = 0,
            # and the diagonal of sum x_i v_i v_i^T equals sum x_i v_i
            if len(vecs) <= 7:
                for mask in range(1 << len(vecs)):
                    chosen = [vecs[i] for i in range(len(vecs)) if (mask >> i) & 1]
                    prod = ident
                    for v in chosen:
                        prod = compose(prod, tabs[v])
                    S = outer_sum(chosen, dim)
                    assert (prod == ident) == (S == zero)
                    diag = 0
                    for i in range(dim):
                        diag |= ((S[i] >> i) & 1) << i
                    xor = 0
                    for v in chosen:
                        xor ^= v
                    assert diag == xor
        stats[str(k)] = {"subspaces": len(subs), "full_products_equal_identity": all_product_identity}
    emit({"record": "commuting_transvections", "n": n, "by_dimension": stats,
          "identity_iff_sum_of_outer_products_zero": True,
          "diagonal_of_product_is_additive_codeword": True})


def uniqueness_table(emit):
    """First-moment bound on spurious decodings of a structured sympLPN(n, n, p) sample.

    E[number of nonzero codewords of qubit weight <= r] = (2^n - 1) Vol(r) / (4^n - 1),
    Vol(r) = sum_{j <= r} C(n, j) 3^j, for a uniformly random n-dimensional isotropic code.
    """
    for n in (128, 256, 512, 1024, 4096):
        p = 1 / math.sqrt(n)
        for label, w in (("mean", math.ceil(p * n)),
                         ("mean + 6 sd", math.ceil(p * n + 6 * math.sqrt(p * n)))):
            r = 2 * w
            vol = sum(math.comb(n, j) * 3 ** j for j in range(r + 1))
            log2_bound = math.log2((2 ** n - 1) * vol) - math.log2(4 ** n - 1)
            emit({"record": "uniqueness_first_moment", "n": n, "p": p, "noise_weight_cap": w,
                  "cap": label, "log2_expected_spurious": log2_bound})


# ---- F_2 matrices as lists of row integers ---------------------------------

def rank(rows):
    rows = [r for r in rows if r]
    rk = 0
    while rows:
        piv = rows.pop()
        rk += 1
        low = piv & -piv
        rows = [r ^ piv if r & low else r for r in rows]
        rows = [r for r in rows if r]
    return rk


def left_mul_transvection(u, c, Z):
    """(1 + u c^T) Z for a matrix Z given by rows."""
    ctz = 0
    for i, row in enumerate(Z):
        if (c >> i) & 1:
            ctz ^= row
    return [row ^ ctz if (u >> i) & 1 else row for i, row in enumerate(Z)]


def rank_minus_identity(Z):
    return rank([row ^ (1 << i) for i, row in enumerate(Z)])


def random_transvection(n, rng):
    while True:
        u = rng.randrange(1, 1 << n)
        c = rng.randrange(1, 1 << n)
        if popcount(u & c) % 2 == 0:
            return (u, c)


def peeling_experiment(n, k, t, trials, seed):
    """Greedy decoding of x from Z = prod_i T_i^{x_i} * E by the rank of Z - 1."""
    rng = random.Random(seed)
    exact = 0
    bit_errors = 0
    for _ in range(trials):
        gens = [random_transvection(n, rng) for _ in range(k)]
        x = [rng.randrange(2) for _ in range(k)]
        noise = [random_transvection(n, rng) for _ in range(t)]
        Z = [1 << i for i in range(n)]
        for (u, c) in reversed(noise):
            Z = left_mul_transvection(u, c, Z)
        for i in reversed(range(k)):
            if x[i]:
                Z = left_mul_transvection(gens[i][0], gens[i][1], Z)
        guess = []
        cur = Z
        for i in range(k):
            trial = left_mul_transvection(gens[i][0], gens[i][1], cur)
            if rank_minus_identity(trial) < rank_minus_identity(cur):
                guess.append(1)
                cur = trial
            else:
                guess.append(0)
        errs = sum(a != b for a, b in zip(guess, x))
        bit_errors += errs
        exact += errs == 0
    return exact, bit_errors


def check_peeling(emit):
    for (n, k, t) in [(16, 8, 4), (24, 12, 6), (24, 16, 8), (16, 40, 4), (24, 60, 6)]:
        runs = []
        for seed in SEEDS:
            exact, bit_errors = peeling_experiment(n, k, t, 200, seed)
            runs.append({"seed": seed, "trials": 200, "exactly_decoded": exact,
                         "bit_error_rate": bit_errors / (200 * k)})
        emit({"record": "peeling_by_rank", "group": f"GL_{n}(F_2)", "n": n,
              "public_transvections": k, "noise_transvections": t,
              "regime": "below diameter" if k + t <= n else "beyond diameter",
              "runs": runs})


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
        rec["unit"] = "WP2"
        out.write(json.dumps(rec, sort_keys=True) + "\n")
        out.flush()

    emit({"record": "run", "script": "scripts/check_wp2.py", "script_sha256": script_hash,
          "command": " ".join(["python3", "-B"] + sys.argv), "commit": commit,
          "python": platform.python_version(), "seeds": list(SEEDS),
          "randomness": "parts 1-3 exhaustive and exact; peeling experiment seeded"})
    for n in (1, 2):
        tabs = check_dictionary(n, emit)
        check_commuting_products(n, tabs, emit)
    # n = 3: the dictionary identities on all 63 vectors, commuting products on all subspaces
    tabs = check_dictionary(3, emit)
    check_commuting_products(3, tabs, emit)
    uniqueness_table(emit)
    check_peeling(emit)
    emit({"record": "run_done", "status": "all assertions passed"})
    out.close()
    print("all assertions passed")


if __name__ == "__main__":
    main()
