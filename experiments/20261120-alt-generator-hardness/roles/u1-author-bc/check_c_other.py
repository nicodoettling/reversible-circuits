#!/usr/bin/env python3
"""Exact checks for Statement C: C3 (hidden-T model), C4 (q-sample formulas),
C5(i) (abelian instance), C5(iii) (two matrices and their inverses).

Run:  python3 -B check_c_other.py --out check_c_other.json

Standard library only; every asserted fact is exact (Fractions / integers).
Nothing here proves a universal statement.
"""
import argparse
import itertools
import json
import sys
import time
from fractions import Fraction
from math import comb


# ----------------------------------------------------------------------------
# C5(i): abelian library, T = all-even words
# ----------------------------------------------------------------------------

def W_table(M, mmax):
    """W[l][d] = number of words of length l over M letters whose parity
    vector is a fixed vector of weight d  (Lemma A1 of l0-abelian.md)."""
    W = [[0] * (M + 2) for _ in range(mmax + 1)]
    W[0][0] = 1
    for l in range(1, mmax + 1):
        for d in range(0, M + 1):
            a = d * W[l - 1][d - 1] if d >= 1 else 0
            b = (M - d) * W[l - 1][d + 1] if d + 1 <= M else 0
            W[l][d] = a + b
    return W


def abelian_instance(n, cols, mmax, enumerate_upto):
    """cols: list of M integers < 2^n (columns of A as bit masks)."""
    M = len(cols)
    W = W_table(M, mmax)
    # kernel of A as parity vectors (bit masks over M letters)
    kernel = []
    for c in range(1 << M):
        s = 0
        for j in range(M):
            if c >> j & 1:
                s ^= cols[j]
        if s == 0:
            kernel.append(c)
    dmin = min((bin(c).count("1") for c in kernel if c), default=None)
    rows = {}
    for m in range(0, mmax + 1):
        omega = sum(W[m][bin(c).count("1")] for c in kernel)
        teven = W[m][0]
        # characters: lambda_y = 1 - 2 wt(y^T A)/M
        theta = Fraction(0)
        for y in range(1, 1 << n):
            wt = sum(bin(y & col).count("1") & 1 for col in cols)
            theta += Fraction(M - 2 * wt, M) ** m
        tau = Fraction(teven, M ** m)
        assert Fraction(omega, M ** m) == (1 + theta) / 2 ** n       # Lemma A3
        row = {"omega": omega, "T_even": teven, "theta_m(A)": str(theta),
               "2^n tau(m)": str(2 ** n * tau)}
        if omega:
            delta = 1 - Fraction(teven, omega)
            row["delta_A"] = str(delta)
            row["delta_A_float"] = float(delta)
            if m % 2 == 0:
                assert delta == 1 - 2 ** n * tau / (1 + theta)
                assert delta >= 1 - 2 ** n * tau
                row["A6_lower_bound_1-2^n tau"] = str(1 - 2 ** n * tau)
            if dmin is None or m < dmin:
                assert delta == 0
        if m <= enumerate_upto:
            om = te = light = 0
            found = set()
            for w in itertools.product(range(M), repeat=m):
                s = 0
                c = 0
                for j in w:
                    s ^= cols[j]
                    c ^= 1 << j
                if s == 0:
                    om += 1
                    if c == 0:
                        te += 1
                    else:
                        # finder output: nonzero codeword of weight <= m
                        assert c in kernel and 0 < bin(c).count("1") <= m
                        assert bin(c).count("1") % 2 == m % 2
                        light += 1
                        found.add(c)
            assert (om, te) == (omega, teven), (m, om, te, omega, teven)
            row["enumerated"] = True
            row["distinct_light_codewords_found"] = len(found)
        rows["m=%d" % m] = row
    return {"n": n, "M": M, "columns": cols, "dim_ker": len(kernel).bit_length() - 1,
            "d_min": dmin, "by_m": rows}


def abelian_average(n, M, m):
    """All 2^(nM) matrices: E_A[delta_A] >= 1 - 2^n tau(m), E_A theta = (2^n-1) tau."""
    W = W_table(M, m)
    tau = Fraction(W[m][0], M ** m)
    tot_delta = Fraction(0)
    tot_theta = Fraction(0)
    count = 0
    for cols in itertools.product(range(1 << n), repeat=M):
        omega = 0
        for c in range(1 << M):
            s = 0
            for j in range(M):
                if c >> j & 1:
                    s ^= cols[j]
            if s == 0:
                omega += W[m][bin(c).count("1")]
        theta = Fraction(omega * 2 ** n, M ** m) - 1
        tot_theta += theta
        tot_delta += 1 - Fraction(W[m][0], omega)
        count += 1
    Ed, Et = tot_delta / count, tot_theta / count
    assert Et == (2 ** n - 1) * tau
    assert Ed >= 1 - 2 ** n * tau
    upper = (1 - tau) / (1 + (2 ** n - 1) * tau)
    assert Ed <= upper
    return {"n": n, "M": M, "m": m, "matrices": count, "tau(m)": str(tau),
            "E_A[delta_A]": str(Ed), "E_A[delta_A]_float": float(Ed),
            "A6_bound_1-2^n tau": str(1 - 2 ** n * tau),
            "A6_bound_float": float(1 - 2 ** n * tau),
            "Jensen_upper_(1-tau)/(1+(2^n-1)tau)": float(upper),
            "E_A[theta]": str(Et)}


# ----------------------------------------------------------------------------
# C5(iii): two matrices and their inverses, T = freely trivial words
# ----------------------------------------------------------------------------

def tree_returns(q, mmax):
    """Closed walks of length m at the root of the q-regular tree
    (q = 4: freely trivial words over a, b, a^-1, b^-1)."""
    dist = {0: 1}
    out = [1]
    for _ in range(mmax):
        new = {}
        for d, c in dist.items():
            if d == 0:
                new[1] = new.get(1, 0) + q * c
            else:
                new[d - 1] = new.get(d - 1, 0) + c
                new[d + 1] = new.get(d + 1, 0) + (q - 1) * c
        dist = new
        out.append(dist.get(0, 0))
    return out


def sl2_library(p, c):
    """a = [[1,c],[0,1]], b = [[1,0],[c,1]] in SL_2(F_p).  c = 1: a and b
    generate SL_2(Z) in characteristic 0 (not free: a b^-1 a = b^-1 a b^-1).
    c = 2: Sanov's pair, free in characteristic 0 (literature fact, used here
    only to choose the example)."""
    def mul(x, y):
        return ((x[0] * y[0] + x[1] * y[2]) % p, (x[0] * y[1] + x[1] * y[3]) % p,
                (x[2] * y[0] + x[3] * y[2]) % p, (x[2] * y[1] + x[3] * y[3]) % p)

    def inv(x):
        return (x[3] % p, (-x[1]) % p, (-x[2]) % p, x[0] % p)
    a, b = (1, c % p, 0, 1), (1, 0, c % p, 1)
    gens = [a, b, inv(a), inv(b)]          # symbols a, b, A, B
    return mul, gens, (1, 0, 0, 1)


def free_reduce(word):
    """word over 0..3 with inverse pairs (0,2), (1,3)."""
    st = []
    for x in word:
        if st and st[-1] == (x + 2) % 4:
            st.pop()
        else:
            st.append(x)
    return tuple(st)


def formal_inverse(word):
    return tuple((x + 2) % 4 for x in reversed(word))


def cayley_instance(p, c, mmax, enum_upto):
    mul, gens, e = sl2_library(p, c)
    # return counts by a walk over the group
    dist = {e: 1}
    omega = [1]
    order = None
    seen = {e}
    frontier = [e]
    while frontier:                      # group generated (for the record)
        nxt = []
        for g in frontier:
            for s in gens:
                h = mul(g, s)
                if h not in seen:
                    seen.add(h)
                    nxt.append(h)
        frontier = nxt
    order = len(seen)
    for _ in range(mmax):
        new = {}
        for g, cnt in dist.items():
            for s in gens:
                h = mul(g, s)
                new[h] = new.get(h, 0) + cnt
        dist = new
        omega.append(dist.get(e, 0))
    tree = tree_returns(4, mmax)
    rows = {}
    for m in range(mmax + 1):
        if omega[m]:
            d = 1 - Fraction(tree[m], omega[m])
            rows["m=%d" % m] = {"omega": omega[m], "freely_trivial": tree[m],
                                "delta": str(d), "delta_float": float(d)}
        else:
            assert tree[m] == 0
            rows["m=%d" % m] = {"omega": 0, "freely_trivial": 0, "delta": None}
    first_pos = {par: next((m for m in range(mmax + 1) if m % 2 == par and omega[m] > tree[m]),
                           None) for par in (0, 1)}

    def ev(word):
        g = e
        for x in word:
            g = mul(g, gens[x])
        return g

    # equivalence of Lemma H1 on all words of length <= enum_upto
    checked = 0
    for m in range(1, enum_upto + 1):
        cnt_out = 0
        for w in itertools.product(range(4), repeat=m):
            if ev(w) != e:
                continue
            r = free_reduce(w)
            if not r:
                continue
            cnt_out += 1
            # (1) => (2): nonempty reduced relation, same parity, length <= m
            assert ev(r) == e and len(r) <= m and (m - len(r)) % 2 == 0
            # (2) => (3): balanced collision of distinct reduced words
            h = (len(r) + 1) // 2
            u, v = r[:h], formal_inverse(r[h:])
            assert u != v and ev(u) == ev(v)
            assert free_reduce(u) == u and free_reduce(v) == v
            assert len(u) <= (m + 1) // 2 and len(v) <= m // 2
            checked += 1
        assert cnt_out == omega[m] - tree[m]
    # (3) => (1): every collision of distinct reduced words pads to a word outside T
    red_words = [()]
    layer = [()]
    for _ in range(3):
        nxt = []
        for u in layer:
            for x in range(4):
                if not u or u[-1] != (x + 2) % 4:
                    nxt.append(u + (x,))
        red_words += nxt
        layer = nxt
    coll = 0
    for u in red_words:
        for v in red_words:
            if u != v and ev(u) == ev(v):
                r = free_reduce(u + formal_inverse(v))
                assert r and ev(r) == e and (len(u) + len(v) - len(r)) % 2 == 0
                w = r + (0, 2) * ((len(u) + len(v) - len(r)) // 2)
                assert len(w) == len(u) + len(v) and ev(w) == e and free_reduce(w)
                coll += 1
    red_first = None
    for m in range(1, mmax + 1):         # shortest nonempty reduced relation
        if omega[m] > tree[m]:
            red_first = m
            break
    return {"p": p, "c": c, "generators": "a=[[1,%d],[0,1]], b=[[1,0],[%d,1]]" % (c, c),
            "group_order": order, "by_m": rows,
            "shortest_reduced_relation_length": red_first,
            "first_m_with_delta_positive_by_parity": first_pos,
            "words_outside_T_checked_for_collision_map": checked,
            "collisions_among_reduced_words_len_le_3": coll}


# ----------------------------------------------------------------------------
# C3: hidden declared-trivial set
# ----------------------------------------------------------------------------

def hidden_T_model(K, q):
    """Omega = {0..K-1}; T uniform among subsets of size K/2.
    mu = law of q iid uniform samples from T, averaged over T.
    nu = U^q.  Exact TV(mu, nu) and the bound of Proposition C3.3."""
    half = K // 2
    subsets = list(itertools.combinations(range(K), half))
    nT = len(subsets)
    tv = Fraction(0)
    coll_mu = Fraction(0)
    coll_nu = Fraction(0)
    for tup in itertools.product(range(K), repeat=q):
        D = set(tup)
        # Pr_T[D subset T] = C(K-|D|, half-|D|)/C(K, half)
        pin = Fraction(comb(K - len(D), half - len(D)), nT) if len(D) <= half else Fraction(0)
        mu = pin / half ** q
        nu = Fraction(1, K ** q)
        tv += abs(mu - nu)
        if len(D) < q:
            coll_mu += mu
            coll_nu += nu
    tv /= 2
    bound = max(coll_mu, coll_nu)
    assert tv <= bound <= Fraction(q * (q - 1), K)
    # for a single fixed T the distance is 1 - 2^-q (law conditioned on T^q)
    return {"K": K, "q": q, "TV_T_averaged_vs_uniform": str(tv), "TV_float": float(tv),
            "bound_max_collision": str(bound), "bound_q(q-1)/K": str(Fraction(q * (q - 1), K)),
            "TV_for_fixed_known_T": str(1 - Fraction(1, 2 ** q)), "delta": "1/2"}


# ----------------------------------------------------------------------------
# C4: q-sample formulas on an explicit small law
# ----------------------------------------------------------------------------

def q_sample_formulas():
    """TV(U^q, U_T^q) = 1 - (1-delta)^q and the advantage of the test
    'some word outside T' for a sampler with P(T^c) = p, by enumeration."""
    out = []
    for (K, t, q) in ((6, 4, 1), (6, 4, 2), (6, 4, 3), (8, 7, 3), (5, 2, 4)):
        # Omega = range(K), T = range(t)
        delta = Fraction(K - t, K)
        tv = Fraction(0)
        for tup in itertools.product(range(K), repeat=q):
            pu = Fraction(1, K ** q)
            pt = Fraction(1, t ** q) if all(x < t for x in tup) else Fraction(0)
            tv += abs(pu - pt)
        tv /= 2
        assert tv == 1 - (1 - delta) ** q
        assert tv <= q * delta
        out.append({"K": K, "|T|": t, "q": q, "delta": str(delta),
                    "TV(U^q,U_T^q)": str(tv), "q*delta": str(q * delta)})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="check_c_other.json")
    args = ap.parse_args()
    t0 = time.time()
    out = {"python": sys.version, "argv": sys.argv}

    # C5(i)
    out["C5i_abelian_instances"] = [
        abelian_instance(3, [1, 2, 4, 3, 5, 7], 8, 8),
        abelian_instance(4, [1, 2, 4, 8, 15, 3, 12], 8, 6),
        abelian_instance(2, [1, 2, 3, 1, 2, 3], 8, 8),
    ]
    out["C5i_abelian_average_over_all_matrices"] = [
        abelian_average(2, 4, 4), abelian_average(2, 4, 6), abelian_average(2, 5, 6),
        abelian_average(1, 8, 4), abelian_average(3, 4, 4)]
    print("C5(i) done %.1fs" % (time.time() - t0), flush=True)

    # C5(iii)
    out["C5iii_cayley"] = [cayley_instance(5, 1, 40, 8), cayley_instance(7, 1, 40, 8),
                           cayley_instance(13, 1, 40, 7),
                           cayley_instance(5, 2, 40, 8), cayley_instance(7, 2, 40, 8),
                           cayley_instance(13, 2, 40, 7), cayley_instance(31, 2, 40, 7),
                           cayley_instance(61, 2, 32, 6)]
    assert tree_returns(4, 8) == [1, 0, 4, 0, 28, 0, 232, 0, 2092]
    print("C5(iii) done %.1fs" % (time.time() - t0), flush=True)

    # C3
    out["C3_hidden_T"] = [hidden_T_model(K, q) for (K, q) in
                          ((8, 1), (8, 2), (8, 3), (8, 4), (12, 2), (12, 3), (16, 2), (16, 3))]
    # C4
    out["C4_q_sample"] = q_sample_formulas()

    out["seconds"] = round(time.time() - t0, 2)
    with open(args.out, "w") as fh:
        json.dump(out, fh, indent=1)

    for inst in out["C5i_abelian_instances"]:
        print("abelian n=%d M=%d d_min=%s" % (inst["n"], inst["M"], inst["d_min"]))
        for m in range(2, 9, 2):
            r = inst["by_m"]["m=%d" % m]
            print("   m=%d |Omega|=%d |T_even|=%d delta_A=%s  1-2^n tau=%s" % (
                m, r["omega"], r["T_even"], r.get("delta_A"), r.get("A6_lower_bound_1-2^n tau")))
    for r in out["C5i_abelian_average_over_all_matrices"]:
        print("   avg n=%d M=%d m=%d: E delta=%.5f >= %.5f (A6), <= %.5f" % (
            r["n"], r["M"], r["m"], r["E_A[delta_A]_float"], r["A6_bound_float"],
            r["Jensen_upper_(1-tau)/(1+(2^n-1)tau)"]))
    for inst in out["C5iii_cayley"]:
        mm = len(inst["by_m"]) - 1
        print("SL_2(F_%d) c=%d order %d first delta>0 by parity %s shortest reduced relation %s" % (
            inst["p"], inst["c"], inst["group_order"],
            inst["first_m_with_delta_positive_by_parity"],
            inst["shortest_reduced_relation_length"]))
        print("   " + " ".join("%d:%.3f" % (m, inst["by_m"]["m=%d" % m]["delta_float"])
                               for m in range(2, mm + 1, 2)))
    for r in out["C3_hidden_T"]:
        print("hidden T: K=%d q=%d TV=%s bound=%s" % (r["K"], r["q"], r["TV_T_averaged_vs_uniform"],
                                                     r["bound_max_collision"]))
    print("all assertions passed; %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
