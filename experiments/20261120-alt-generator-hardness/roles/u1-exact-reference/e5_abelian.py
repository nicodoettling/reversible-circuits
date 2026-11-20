"""E5 (abelian instance): exact delta for G = (F_2)^n, S = columns of H.

T = words in which every symbol occurs an even number of times (C5(i)).
delta = U(Omega \\ T) = 1 - |T| / |Omega|,  Omega = words with sum of columns 0.

Methods for |Omega(m)|:
  CHARAB   2^-n * sum_{y in F_2^n} (sum_j (-1)^{<y,h_j>})^m
  DPAB     DP over the 2^n group elements
  CODEWT   sum over codewords x of ker H of W_k(m,|x|), where W_k(m,w) is the
           number of words of length m over k symbols whose parity vector is a
           fixed vector of weight w (Ehrenfest DP on the weight); the weight
           distribution of ker H is found by enumerating F_2^k
  BRUTE    all k^m words (k^m <= 2e6)
Methods for |T(m)|:
  CHART    2^-k * sum_w C(k,w) (k-2w)^m
  EHREN    W_k(m,0) from the Ehrenfest DP
  BRUTE    as above
delta's numerator |Omega \\ T| = sum over nonzero codewords x with |x| <= m,
|x| = m mod 2, of W_k(m,|x|): reported per codeword weight.

Instances: [7,4] Hamming parity check (n=3,k=7, injective, every column its
own inverse); the same plus a repeated column (k=8, non-injective phi);
[15,11] Hamming parity check (n=4,k=15).
Usage: python3 -B e5_abelian.py
"""

import itertools
from fractions import Fraction
from math import comb

from meta import Run

MMAX = 20


def cols_int(H):
    n, k = len(H), len(H[0])
    return [sum(H[i][j] << i for i in range(n)) for j in range(k)], n, k


def omega_charab(cols, n, m):
    tot = 0
    for y in range(2**n):
        s = sum(1 - 2 * (bin(y & c).count("1") & 1) for c in cols)
        tot += s**m
    assert tot % 2**n == 0
    return tot // 2**n


def omega_dpab(cols, n, mmax):
    cur = [0] * (2**n)
    cur[0] = 1
    out = [1]
    for _ in range(mmax):
        new = [0] * (2**n)
        for g, c in enumerate(cur):
            if c:
                for h in cols:
                    new[g ^ h] += c
        cur = new
        out.append(cur[0])
    return out


def ehrenfest(k, mmax):
    # E[j][w]: number of words of length j whose parity vector has weight w
    E = [[0] * (k + 1) for _ in range(mmax + 1)]
    E[0][0] = 1
    for j in range(mmax):
        for w in range(k + 1):
            c = E[j][w]
            if c:
                if w < k:
                    E[j + 1][w + 1] += c * (k - w)
                if w > 0:
                    E[j + 1][w - 1] += c * w
    W = [[0] * (k + 1) for _ in range(mmax + 1)]
    for j in range(mmax + 1):
        for w in range(k + 1):
            assert E[j][w] % comb(k, w) == 0
            W[j][w] = E[j][w] // comb(k, w)
    return W


def weight_distribution(cols, k):
    A = [0] * (k + 1)
    for x in range(2**k):
        s = 0
        for j in range(k):
            if x >> j & 1:
                s ^= cols[j]
        if s == 0:
            A[bin(x).count("1")] += 1
    return A


def t_chart(k, m):
    tot = sum(comb(k, w) * (k - 2 * w) ** m for w in range(k + 1))
    assert tot % 2**k == 0
    return tot // 2**k


def brute(cols, k, m):
    om = t = 0
    for w in itertools.product(range(k), repeat=m):
        s = 0
        par = 0
        for j in w:
            s ^= cols[j]
            par ^= 1 << j
        if s == 0:
            om += 1
            if par == 0:
                t += 1
    return om, t


def run_instance(name, H, note):
    cols, n, k = cols_int(H)
    dp = omega_dpab(cols, n, MMAX)
    W = ehrenfest(k, MMAX)
    A = weight_distribution(cols, k)
    rows = []
    ok_all = True
    for m in range(MMAX + 1):
        o1 = omega_charab(cols, n, m)
        o2 = dp[m]
        o3 = sum(A[w] * W[m][w] for w in range(k + 1))
        t1 = t_chart(k, m)
        t2 = W[m][0]
        meth = {"CHARAB": o1, "DPAB": o2, "CODEWT": o3}
        tm = {"CHART": t1, "EHREN": t2}
        if k**m <= 2_000_000:
            ob, tb = brute(cols, k, m)
            meth["BRUTE"] = ob
            tm["BRUTE"] = tb
        ok = len(set(meth.values())) == 1 and len(set(tm.values())) == 1
        ok_all &= ok
        by_weight = {w: A[w] * W[m][w] for w in range(1, k + 1) if A[w] and A[w] * W[m][w]}
        assert o1 - t1 == sum(by_weight.values())
        delta = Fraction(o1 - t1, o1) if o1 else None
        rows.append({"m": m, "Omega": o1, "T": t1, "delta": delta,
                     "delta_float": float(delta) if delta is not None else None,
                     "Omega_methods": meth, "T_methods": tm, "agree": ok,
                     "nonT_identity_words_by_codeword_weight": by_weight})
    print("%s: n=%d k=%d weight distribution of ker H %s all methods agree %s" % (name, n, k, A, ok_all))
    for r in rows:
        if r["m"] <= 12 or r["m"] % 4 == 0:
            print("  m=%2d |Omega|=%s |T|=%s delta=%s (%.6f) by weight %s" % (
                r["m"], r["Omega"], r["T"], r["delta"], r["delta_float"] or 0.0, r["nonT_identity_words_by_codeword_weight"]))
    return {"name": name, "note": note, "H_rows": H, "n": n, "k": k,
            "weight_distribution_kerH": A, "all_methods_agree": ok_all, "rows": rows}


def main():
    run = Run()
    H74 = [[1, 0, 1, 0, 1, 0, 1], [0, 1, 1, 0, 0, 1, 1], [0, 0, 0, 1, 1, 1, 1]]
    H74dup = [row + [row[0]] for row in H74]
    H15 = [[(j + 1) >> i & 1 for j in range(15)] for i in range(4)]
    inst = [run_instance("Hamming[7,4] parity check", H74, "columns = all nonzero vectors of F_2^3; injective"),
            run_instance("Hamming[7,4] + repeated column 1", H74dup, "k=8, phi non-injective (columns 1 and 8 equal)"),
            run_instance("Hamming[15,11] parity check", H15, "columns = all nonzero vectors of F_2^4")]
    run.write("e5_abelian.json", {
        "task": "E5 abelian instance: delta = U(Omega \\ T), T = all symbols of even multiplicity",
        "instances": inst,
    })


if __name__ == "__main__":
    main()
