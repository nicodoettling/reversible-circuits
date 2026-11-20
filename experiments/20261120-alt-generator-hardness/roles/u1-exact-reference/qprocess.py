"""Method QDEF: the law Q(N,m) built literally from its definition.

Q: draw a uniform perfect matching of the positions {1..m}, an independent
uniform transposition for each matched pair, and write each pair's
transposition at both of its positions.  Every (matching, tuple) outcome has
probability 1 / ((m-1)!! * M^(m/2)).  We enumerate all outcomes and
accumulate the multiplicity of each resulting word (no formula for Q(w) is
used).  Afterwards the multiplicities are compared with the closed form
c(w) = prod_t (n_t - 1)!!  (n_t = multiplicity of letter t), which is
reported as a check, not used.

U(N,m) is uniform on Omega(N,m); |Omega| is supplied by the caller (E1
methods).  Identity of a word is decided by composing its letters.

TV(U,Q) = 1/2 * ( sum_{w in supp Q} |U(w) - Q(w)| + |Omega \\ supp Q| / |Omega| ).
"""

import itertools
from fractions import Fraction


def perfect_matchings(elems):
    elems = list(elems)
    if not elems:
        yield []
        return
    a = elems[0]
    for i in range(1, len(elems)):
        b = elems[i]
        rest = elems[1:i] + elems[i + 1:]
        for pm in perfect_matchings(rest):
            yield [(a, b)] + pm


def dfact(k):
    r = 1
    while k > 1:
        r *= k
        k -= 2
    return r


def q_definitional(n, m, omega_size):
    ts = [(a, b) for a in range(n) for b in range(a + 1, n)]
    M = len(ts)
    r = m // 2
    pms = list(perfect_matchings(range(m)))
    assert len(pms) == dfact(m - 1)
    qcount = {}
    for pm in pms:
        for tup in itertools.product(range(M), repeat=r):
            w = [0] * m
            for (i, j), x in zip(pm, tup):
                w[i] = x
                w[j] = x
            w = tuple(w)
            qcount[w] = qcount.get(w, 0) + 1
    Z = dfact(m - 1) * M**r
    assert sum(qcount.values()) == Z
    ident = list(range(n))
    q_nonid = 0
    abs_sum = Fraction(0)
    omega_in_supp = 0
    formula_ok = True
    for w, c in qcount.items():
        mult = {}
        for x in w:
            mult[x] = mult.get(x, 0) + 1
        cf = 1
        for v in mult.values():
            cf *= dfact(v - 1) if v % 2 == 0 else 0
        if cf != c:
            formula_ok = False
        perm = list(ident)
        for x in w:
            a, b = ts[x]
            perm[a], perm[b] = perm[b], perm[a]
        if perm == ident:
            omega_in_supp += 1
            abs_sum += abs(Fraction(1, omega_size) - Fraction(c, Z))
        else:
            q_nonid += c
            abs_sum += Fraction(c, Z)
    tv = (abs_sum + Fraction(omega_size - omega_in_supp, omega_size)) / 2
    return {
        "N": n,
        "m": m,
        "Z": Z,
        "support_size": len(qcount),
        "Q_Omega_complement": Fraction(q_nonid, Z),
        "TV_U_Q": tv,
        "omega_in_support": omega_in_supp,
        "omega_size": omega_size,
        "c_formula_matches_definition": formula_ok,
    }
