#!/usr/bin/env python3
"""Exact checks for Statement B (locality), role u1-author-bc.

Run:  python3 -B check_b.py --out check_b.json

A library is (symbols, e, step) where step(g, i, sign) = g * phi(s_i)^sign.
Only the standard library is used.  Every reported fact is exact (finite
enumeration); nothing here proves a universal statement.

Checks
  E4   pairs of libraries: largest radius r_max (up to a cap) at which the
       induced rooted labeled balls are isomorphic, first length m* at which
       the identity-word sets differ, first length at which the signed
       identity-word sets differ.
       Asserted:  m* >= 2 r_max + 2                       (B2)
                  signed-first-difference in {2r_max+2, 2r_max+3}   (B2')
                  m* <= 2 r_max + 3 when phi(S) is inverse-closed    (B3)
  B1   every prefix of every identity word lies in B_floor(m/2).
  B3   out-ball witness, path-ball witness, loop-graph criterion.
  B4   quotients: first length of strict inclusion equals the positive
       systole of the kernel.
"""
import argparse
import itertools
import json
import sys
import time


# ----------------------------------------------------------------------------
# Libraries
# ----------------------------------------------------------------------------

def lib_cyclic(n, vals, names):
    """Z/n (n >= 1) or Z (n = 0); symbol i maps to vals[i]."""
    if n:
        def step(g, i, sign):
            return (g + sign * vals[i]) % n
    else:
        def step(g, i, sign):
            return g + sign * vals[i]
    return {"name": ("Z/%d" % n if n else "Z") + str(list(zip(names, vals))),
            "symbols": list(names), "e": 0, "step": step}


def lib_zn2(n, vals, names):
    """(Z/n)^2; symbol i maps to the pair vals[i]."""
    def step(g, i, sign):
        return ((g[0] + sign * vals[i][0]) % n, (g[1] + sign * vals[i][1]) % n)
    return {"name": "(Z/%d)^2%s" % (n, list(zip(names, vals))),
            "symbols": list(names), "e": (0, 0), "step": step}


def lib_dihedral(n, names=("s", "t")):
    """D_n of order 2n acting on Z/n: s: x -> -x, t: x -> 1 - x.
    Elements are affine maps (eps, k): x -> eps*x + k.  Products act
    rightmost first.  Both generators are involutions."""
    gens = [(-1, 0), (-1, 1)]

    def mul(p, q):
        return (p[0] * q[0], (p[0] * q[1] + p[1]) % n)

    def step(g, i, sign):
        return mul(g, gens[i])          # involutions: sign is irrelevant
    return {"name": "D_%d{s,t}" % n, "symbols": list(names), "e": (1, 0),
            "step": step}


def perm_mul(p, q):
    """(p q)(x) = p(q(x)): rightmost first."""
    return tuple(p[x] for x in q)


def perm_inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def lib_perm(name, gens, names):
    invs = [perm_inv(g) for g in gens]
    e = tuple(range(len(gens[0])))

    def step(g, i, sign):
        return perm_mul(g, gens[i] if sign > 0 else invs[i])
    return {"name": name, "symbols": list(names), "e": e, "step": step}


def transpositions(n):
    out, names = [], []
    for a in range(n):
        for b in range(a + 1, n):
            p = list(range(n))
            p[a], p[b] = b, a
            out.append(tuple(p))
            names.append("(%d%d)" % (a + 1, b + 1))
    return out, names


def lib_transp(n):
    gens, names = transpositions(n)
    return lib_perm("S_%d,transpositions" % n, gens, names)


def lib_racg_transp(n):
    """Right-angled Coxeter group W_n on the transposition symbols of [n]:
    t^2 = 1 and tu = ut for disjoint t, u.  An element is the tuple of its
    n 'point stacks' (projection normal form; see proof-c.md, Lemma T3)."""
    pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
    names = ["(%d%d)" % (a + 1, b + 1) for a, b in pairs]
    e = tuple(() for _ in range(n))

    def step(g, i, sign):
        a, b = pairs[i]
        sa, sb = g[a], g[b]
        g = list(g)
        if sa and sb and sa[-1] == b and sb[-1] == a:
            g[a], g[b] = sa[:-1], sb[:-1]
        else:
            g[a], g[b] = sa + (b,), sb + (a,)
        return tuple(g)
    return {"name": "W_%d (RACG on transposition symbols)" % n,
            "symbols": names, "e": e, "step": step}


def lib_free(letters, names, name):
    """Free group; symbol i is the letter letters[i] in {+-1, +-2, ...}
    (negative = inverse).  Elements are reduced tuples."""
    def step(g, i, sign):
        x = sign * letters[i]
        if g and g[-1] == -x:
            return g[:-1]
        return g + (x,)
    return {"name": name, "symbols": list(names), "e": (), "step": step}


def lib_z_free_z2(names=("a", "b")):
    """Gamma = <b> * <c | c^2> = Z * Z/2 with a = c b.  Letters: 1 = b,
    -1 = b^-1, 2 = c.  This is F(a,b) / <<(a b^-1)^2>>."""
    def mul_letter(g, x):
        if g and ((x == 2 and g[-1] == 2) or (x != 2 and g[-1] == -x)):
            return g[:-1]
        return g + (x,)

    def step(g, i, sign):
        if i == 0:                       # a = c b ; a^-1 = b^-1 c
            seq = (2, 1) if sign > 0 else (-1, 2)
        else:                            # b
            seq = (1,) if sign > 0 else (-1,)
        for x in seq:
            g = mul_letter(g, x)
        return g
    return {"name": "Z*Z/2 with a=cb, b=b", "symbols": list(names),
            "e": (), "step": step}


# ----------------------------------------------------------------------------
# Balls and isomorphism of induced rooted labeled subgraphs
# ----------------------------------------------------------------------------

def ball(lib, r, signs=(1, -1)):
    """Vertices at distance <= r from e, using the given edge directions.
    signs=(1,-1): undirected ball B_r.  signs=(1,): out-ball B^+_r.
    signs=(-1,): in-ball B^-_r."""
    step, k = lib["step"], len(lib["symbols"])
    dist = {lib["e"]: 0}
    frontier = [lib["e"]]
    for d in range(1, r + 1):
        nxt = []
        for g in frontier:
            for i in range(k):
                for sg in signs:
                    h = step(g, i, sg)
                    if h not in dist:
                        dist[h] = d
                        nxt.append(h)
        frontier = nxt
    return dist


def iso_induced(lib1, V1, lib2, V2):
    """Is there a bijection f: V1 -> V2 with f(e) = e' and
    (g phi(s) = h  iff  f(g) phi'(s) = f(h)) for all g, h in V1, s in S?
    Such an f is forced along labeled edges, so the test is deterministic
    whenever V1 is connected inside itself (true for all sets used here)."""
    s1, s2 = lib1["step"], lib2["step"]
    k = len(lib1["symbols"])
    assert k == len(lib2["symbols"])
    if len(V1) != len(V2):
        return False
    f = {lib1["e"]: lib2["e"]}
    stack = [lib1["e"]]
    while stack:
        g = stack.pop()
        for i in range(k):
            for sg in (1, -1):
                h = s1(g, i, sg)
                if h in V1:
                    h2 = s2(f[g], i, sg)
                    if h in f:
                        if f[h] != h2:
                            return False
                    else:
                        f[h] = h2
                        stack.append(h)
    if len(f) != len(V1):
        return False        # V1 not connected inside itself: cannot decide
    if len(set(f.values())) != len(f):
        return False
    if any(v not in V2 for v in f.values()):
        return False
    for g in V1:
        for i in range(k):
            h = s1(g, i, 1)
            h2 = s2(f[g], i, 1)
            in1, in2 = h in V1, h2 in V2
            if in1 != in2:
                return False
            if in1 and f[h] != h2:
                return False
    return True


def balls_iso(lib1, lib2, r):
    return iso_induced(lib1, ball(lib1, r), lib2, ball(lib2, r))


def out_balls_iso(lib1, lib2, r):
    return iso_induced(lib1, ball(lib1, r, (1,)), lib2, ball(lib2, r, (1,)))


def d_sets_iso(lib1, lib2, r):
    """D_r = B^+_r union B^-_r with induced edges."""
    V1 = set(ball(lib1, r, (1,))) | set(ball(lib1, r, (-1,)))
    V2 = set(ball(lib2, r, (1,))) | set(ball(lib2, r, (-1,)))
    return iso_induced(lib1, V1, lib2, V2)


def path_balls_iso(lib1, lib2, r):
    """Ball of radius r keeping only edges with an endpoint in B_(r-1)."""
    d1, d2 = ball(lib1, r), ball(lib2, r)
    if len(d1) != len(d2):
        return False
    s1, s2 = lib1["step"], lib2["step"]
    k = len(lib1["symbols"])
    f = {lib1["e"]: lib2["e"]}
    stack = [lib1["e"]]
    while stack:
        g = stack.pop()
        for i in range(k):
            for sg in (1, -1):
                h = s1(g, i, sg)
                if h in d1 and min(d1[g], d1[h]) <= r - 1:
                    h2 = s2(f[g], i, sg)
                    if h in f:
                        if f[h] != h2:
                            return False
                    else:
                        f[h] = h2
                        stack.append(h)
    if len(f) != len(d1) or len(set(f.values())) != len(f):
        return False
    if any(v not in d2 for v in f.values()):
        return False
    for g in d1:
        for i in range(k):
            h, h2 = s1(g, i, 1), s2(f[g], i, 1)
            e1 = h in d1 and min(d1[g], d1[h]) <= r - 1
            e2 = h2 in d2 and min(d2[f[g]], d2[h2]) <= r - 1
            if e1 != e2 or (e1 and f[h] != h2):
                return False
    return True


# ----------------------------------------------------------------------------
# Identity words
# ----------------------------------------------------------------------------

def compare_identity_words(lib1, lib2, mcap, signed=False):
    """Depth-first enumeration of all words of length <= mcap.
    Returns per-length counts of identity words in each library and the first
    length at which the two identity-word sets differ, with a witness."""
    s1, s2 = lib1["step"], lib2["step"]
    e1, e2 = lib1["e"], lib2["e"]
    k = len(lib1["symbols"])
    letters = [(i, 1) for i in range(k)]
    if signed:
        letters += [(i, -1) for i in range(k)]
    c1 = [0] * (mcap + 1)
    c2 = [0] * (mcap + 1)
    wit = [None] * (mcap + 1)
    word = []

    def rec(g1, g2, depth):
        a, b = g1 == e1, g2 == e2
        if a:
            c1[depth] += 1
        if b:
            c2[depth] += 1
        if a != b and wit[depth] is None:
            wit[depth] = list(word)
        if depth == mcap:
            return
        for (i, sg) in letters:
            word.append((i, sg))
            rec(s1(g1, i, sg), s2(g2, i, sg), depth + 1)
            word.pop()

    rec(e1, e2, 0)
    first = next((m for m in range(mcap + 1) if wit[m] is not None), None)
    return c1, c2, first, wit


def fmt_word(lib, w):
    return " ".join(lib["symbols"][i] + ("" if sg > 0 else "^-1") for i, sg in w)


def prefixes_in_half_ball(lib, mcap):
    """B1: every prefix product of every identity word of length m <= mcap
    is at undirected distance <= floor(m/2).  Sharper: prefix i is in
    B^+_i and in B^-_(m-i)."""
    step, e, k = lib["step"], lib["e"], len(lib["symbols"])
    dist = ball(lib, mcap)
    dplus = ball(lib, mcap, (1,))
    dminus = ball(lib, mcap, (-1,))
    ok = True
    worst = [0] * (mcap + 1)       # max prefix distance seen, per length
    pref = [e]

    def rec(depth):
        nonlocal ok
        if pref[-1] == e:
            m = depth
            for i, p in enumerate(pref):
                if dist[p] > m // 2:
                    ok = False
                if dplus.get(p, 10**9) > i or dminus.get(p, 10**9) > m - i:
                    ok = False
                worst[m] = max(worst[m], dist[p])
        if depth == mcap:
            return
        for i in range(k):
            pref.append(step(pref[-1], i, 1))
            rec(depth + 1)
            pref.pop()

    rec(0)
    return ok, worst


def loop_graph(lib, L):
    """Vertices and labeled edges traversed by identity words of length <= L."""
    step, e, k = lib["step"], lib["e"], len(lib["symbols"])
    verts, edges = {e}, set()
    path = [e]
    lab = []

    def rec(depth):
        if path[-1] == e and depth > 0:
            for j in range(depth):
                verts.add(path[j])
                edges.add((path[j], lab[j]))
        if depth == L:
            return
        for i in range(k):
            path.append(step(path[-1], i, 1))
            lab.append(i)
            rec(depth + 1)
            path.pop()
            lab.pop()

    rec(0)
    return verts, edges


def loop_graphs_iso(lib1, lib2, L):
    V1, E1 = loop_graph(lib1, L)
    V2, E2 = loop_graph(lib2, L)
    if len(V1) != len(V2) or len(E1) != len(E2):
        return False
    s1, s2 = lib1["step"], lib2["step"]
    f = {lib1["e"]: lib2["e"]}
    stack = [lib1["e"]]
    out1 = {}
    for (g, i) in E1:
        out1.setdefault(g, []).append(i)
    while stack:
        g = stack.pop()
        for i in out1.get(g, []):
            h, h2 = s1(g, i, 1), s2(f[g], i, 1)
            if (f[g], i) not in E2:
                return False
            if h in f:
                if f[h] != h2:
                    return False
            else:
                f[h] = h2
                stack.append(h)
    return len(f) == len(V1) and len(set(f.values())) == len(f)


def inverse_closed(lib, cap=1):
    """Is phi(S) closed under inverses (as a set of group elements)?"""
    step, e, k = lib["step"], lib["e"], len(lib["symbols"])
    img = {step(e, i, 1) for i in range(k)}
    return all(step(e, i, -1) in img for i in range(k))


def injective(lib):
    step, e, k = lib["step"], lib["e"], len(lib["symbols"])
    return len({step(e, i, 1) for i in range(k)}) == k


# ----------------------------------------------------------------------------
# Pair analysis
# ----------------------------------------------------------------------------

def analyse_pair(tag, lib1, lib2, rcap, mcap, scap, note=""):
    t0 = time.time()
    iso = [balls_iso(lib1, lib2, r) for r in range(rcap + 1)]
    # isomorphism at r implies isomorphism at every smaller radius
    for r in range(1, rcap + 1):
        assert (not iso[r]) or iso[r - 1], (tag, r)
    rmax = max(r for r in range(rcap + 1) if iso[r]) if iso[0] else -1
    capped = rmax == rcap
    c1, c2, first, wit = compare_identity_words(lib1, lib2, mcap)
    s1, s2, sfirst, swit = compare_identity_words(lib1, lib2, scap, signed=True)
    ic = inverse_closed(lib1) and inverse_closed(lib2)
    rec = {
        "pair": tag, "lib1": lib1["name"], "lib2": lib2["name"], "note": note,
        "symbols": lib1["symbols"],
        "phi_injective": [injective(lib1), injective(lib2)],
        "phi_inverse_closed": [inverse_closed(lib1), inverse_closed(lib2)],
        "ball_iso_by_radius": iso, "r_max": rmax, "r_cap_reached": capped,
        "identity_word_counts_lib1": c1, "identity_word_counts_lib2": c2,
        "first_m_differ": first,
        "witness": fmt_word(lib1, wit[first]) if first is not None else None,
        "signed_identity_counts_lib1": s1, "signed_identity_counts_lib2": s2,
        "first_signed_length_differ": sfirst,
        "signed_witness": fmt_word(lib1, swit[sfirst]) if sfirst is not None else None,
        "m_cap": mcap, "signed_cap": scap,
    }
    checks = {}
    if rmax >= 0:
        # B2: agreement for all m <= 2 r_max + 1
        checks["B2_agree_up_to_2r+1"] = (first is None) or (first >= 2 * rmax + 2)
        if 2 * rmax + 1 > mcap:
            checks["B2_agree_up_to_2r+1"] = None      # cap too small to test
    if not capped and rmax >= 0:
        # B2': signed words first differ at 2r_max+2 or 2r_max+3
        if scap >= 2 * rmax + 3:
            checks["B2prime_signed_first_diff_in_window"] = sfirst in (2 * rmax + 2, 2 * rmax + 3)
        if ic and mcap >= 2 * rmax + 3:
            checks["B3_converse_inverse_closed"] = first in (2 * rmax + 2, 2 * rmax + 3)
    rec["checks"] = checks
    rec["seconds"] = round(time.time() - t0, 2)
    return rec


def analyse_quotient(tag, libG, libH, mcap, note=""):
    """B4.  libH is the quotient library (same symbols).  The positive
    systole is found by breadth-first search on pairs (g, pi(g))."""
    sG, sH = libG["step"], libH["step"]
    k = len(libG["symbols"])

    def systole(signs, cap):
        seen = {(libG["e"], libH["e"])}
        frontier = [(libG["e"], libH["e"])]
        for d in range(1, cap + 1):
            nxt = []
            for (g, h) in frontier:
                for i in range(k):
                    for sg in signs:
                        p = (sG(g, i, sg), sH(h, i, sg))
                        if p not in seen:
                            seen.add(p)
                            nxt.append(p)
            if any(h == libH["e"] and g != libG["e"] for (g, h) in nxt):
                return d
            frontier = nxt
        return None

    sys_pos = systole((1,), mcap + 2)
    sys_und = systole((1, -1), mcap + 2)
    c1, c2, first, wit = compare_identity_words(libG, libH, mcap)
    incl = all(a <= b for a, b in zip(c1, c2))
    rec = {
        "pair": tag, "G": libG["name"], "H": libH["name"], "note": note,
        "phi_inverse_closed_G": inverse_closed(libG),
        "identity_word_counts_G": c1, "identity_word_counts_H": c2,
        "first_m_strict_inclusion": first,
        "witness": fmt_word(libG, wit[first]) if first is not None else None,
        "positive_systole": sys_pos, "undirected_systole": sys_und,
        "TV_uniform_laws_by_m": [
            (None if b == 0 else "%d/%d" % (b - a, b)) for a, b in zip(c1, c2)],
        "checks": {
            "counts_G_le_H": incl,
            "first_strict_equals_positive_systole": first == sys_pos,
            "undirected_systole_le_positive": (sys_und is not None and sys_pos is not None
                                               and sys_und <= sys_pos) or sys_pos is None,
        },
    }
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="check_b.json")
    args = ap.parse_args()
    t0 = time.time()
    out = {"python": sys.version, "argv": sys.argv, "pairs": [], "quotients": [],
           "other": {}}

    aA = ("a", "A")
    P = out["pairs"]
    # 1. inverse-closed, injective, even cycle
    P.append(analyse_pair("P1", lib_cyclic(6, (1, -1), aA), lib_cyclic(8, (1, -1), aA),
                          rcap=5, mcap=9, scap=9, note="inverse-closed, phi injective"))
    # 2. inverse-closed, odd cycle: first difference at 2r+3
    P.append(analyse_pair("P2", lib_cyclic(5, (1, -1), aA), lib_cyclic(7, (1, -1), aA),
                          rcap=5, mcap=9, scap=9, note="inverse-closed, phi injective"))
    # 3. finite versus infinite
    P.append(analyse_pair("P3", lib_cyclic(8, (1, -1), aA), lib_cyclic(0, (1, -1), aA),
                          rcap=6, mcap=10, scap=10, note="Z/8 versus Z"))
    # 4. dihedral groups, two involutions
    P.append(analyse_pair("P4", lib_dihedral(4), lib_dihedral(6), rcap=7, mcap=12, scap=10,
                          note="involutions, inverse-closed"))
    # 5. transposition library versus its right-angled Coxeter cover
    P.append(analyse_pair("P5", lib_transp(3), lib_racg_transp(3), rcap=3, mcap=8, scap=5,
                          note="S_3 transpositions versus W_3 = Z/2*Z/2*Z/2"))
    P.append(analyse_pair("P6", lib_transp(4), lib_racg_transp(4), rcap=3, mcap=6, scap=5,
                          note="S_4 transpositions versus W_4"))
    # 7. non-injective phi, same multiplicity pattern
    P.append(analyse_pair("P7", lib_cyclic(6, (1, 1, -1), ("a", "a2", "A")),
                          lib_cyclic(8, (1, 1, -1), ("a", "a2", "A")),
                          rcap=5, mcap=8, scap=7, note="phi not injective (a, a2 equal)"))
    # 8. non-injective versus injective: differs at radius 1
    P.append(analyse_pair("P8", lib_cyclic(2, (1, 1), ("a", "b")),
                          lib_zn2(2, ((1, 0), (0, 1)), ("a", "b")),
                          rcap=3, mcap=6, scap=6, note="Z/2 with a=b versus (Z/2)^2"))
    # 9. not inverse-closed, one generator
    P.append(analyse_pair("P9", lib_cyclic(7, (1,), ("a",)), lib_cyclic(10, (1,), ("a",)),
                          rcap=6, mcap=12, scap=12, note="phi(S) not inverse-closed"))
    # 10. not inverse-closed: the undirected ball is far from necessary
    P.append(analyse_pair("P10", lib_zn2(5, ((1, 0), (0, 1)), ("a", "b")),
                          lib_cyclic(5, (1, 1), ("a", "b")),
                          rcap=3, mcap=7, scap=5,
                          note="not inverse-closed; (Z/5)^2 versus Z/5 with a=b; "
                               "identity words agree far beyond 2 r_max + 3"))
    # 11. free group versus Z * Z/2 (positive monoids both free)
    P.append(analyse_pair("P11", lib_free((1, 2), ("a", "b"), "F_2 on {a,b} (no inverse symbols)"),
                          lib_z_free_z2(), rcap=4, mcap=9, scap=6,
                          note="not inverse-closed; F_2 versus F_2/<<(a b^-1)^2>>"))
    # 12. two matrices and inverses mod p versus the free group
    for (p, cc) in ((5, 1), (7, 1), (7, 2), (13, 2)):
        gens = [(1, cc, 0, 1), (1, 0, cc, 1)]

        def mk(p, gens):
            def mul(x, y):
                return ((x[0] * y[0] + x[1] * y[2]) % p, (x[0] * y[1] + x[1] * y[3]) % p,
                        (x[2] * y[0] + x[3] * y[2]) % p, (x[2] * y[1] + x[3] * y[3]) % p)

            def inv(x):
                return (x[3] % p, (-x[1]) % p, (-x[2]) % p, x[0] % p)
            g4 = gens + [inv(g) for g in gens]
            i4 = [inv(g) for g in g4]

            def step(g, i, sign):
                return mul(g, g4[i] if sign > 0 else i4[i])
            return {"name": "SL_2(F_%d){a,b,a^-1,b^-1},c=%d" % (p, cc),
                    "symbols": ["a", "b", "A", "B"], "e": (1, 0, 0, 1), "step": step}
        P.append(analyse_pair("P12_p%d_c%d" % (p, cc), mk(p, gens),
                              lib_free((1, 2, -1, -2), ("a", "b", "A", "B"),
                                       "F_2 on {a,b,A,B}"),
                              rcap=6, mcap=11 if cc == 2 and p == 13 else 9, scap=7,
                              note="a=[[1,c],[0,1]], b=[[1,0],[c,1]] mod p versus free group"))

    for rec in P:
        for name, val in rec["checks"].items():
            assert val is not False, (rec["pair"], name)

    # ---- B1 -----------------------------------------------------------------
    b1 = {}
    for lib, mcap in ((lib_transp(3), 8), (lib_transp(4), 6), (lib_cyclic(7, (1,), ("a",)), 14),
                      (lib_cyclic(5, (1, -1), aA), 10), (lib_dihedral(5), 12),
                      (lib_cyclic(9, (1, 3), ("a", "b")), 10)):
        ok, worst = prefixes_in_half_ball(lib, mcap)
        assert ok
        b1[lib["name"]] = {"m_cap": mcap, "all_prefixes_in_half_ball": ok,
                           "max_prefix_distance_by_m": worst,
                           "floor_m_over_2_attained": [m for m in range(mcap + 1)
                                                       if worst[m] == m // 2 and m > 0]}
    out["other"]["B1"] = b1

    # ---- B3: out-ball witness ----------------------------------------------
    z3, z = lib_cyclic(3, (1,), ("a",)), lib_cyclic(0, (1,), ("a",))
    c1, c2, first, wit = compare_identity_words(z3, z, 6)
    out["other"]["B3_out_ball_witness"] = {
        "lib1": z3["name"], "lib2": z["name"],
        "out_balls_iso_r1": out_balls_iso(z3, z, 1),
        "undirected_balls_iso_r1": balls_iso(z3, z, 1),
        "first_m_differ": first, "witness": fmt_word(z3, wit[first]),
        "comment": "out-balls of radius 1 isomorphic, a^3 separates at m = 3 = 2r+1"}
    assert out_balls_iso(z3, z, 1) and not balls_iso(z3, z, 1) and first == 3
    # general r: Z/(r+2) versus Z, out-balls of radius r, difference at r+2
    ob = []
    for r in range(1, 7):
        l1 = lib_cyclic(r + 2, (1,), ("a",))
        c1, c2, first, wit = compare_identity_words(l1, z, r + 3)
        ob.append({"r": r, "n": r + 2, "out_balls_iso": out_balls_iso(l1, z, r),
                   "first_m_differ": first})
        assert out_balls_iso(l1, z, r) and first == r + 2
    out["other"]["B3_out_ball_radius_r_plus_1"] = ob

    # ---- B3: path-ball witness (induced sphere edges are needed) ------------
    pb = []
    zz = lib_cyclic(0, (1, -1), aA)
    for r in range(1, 6):
        l1 = lib_cyclic(2 * r + 1, (1, -1), aA)
        c1, c2, first, wit = compare_identity_words(l1, zz, 2 * r + 2)
        pb.append({"r": r, "n": 2 * r + 1,
                   "path_balls_iso": path_balls_iso(l1, zz, r),
                   "induced_balls_iso": balls_iso(l1, zz, r),
                   "first_m_differ": first})
        assert path_balls_iso(l1, zz, r) and not balls_iso(l1, zz, r) and first == 2 * r + 1
    out["other"]["B3_path_ball_witness"] = pb
    # radius optimality: Z/(2r+2) versus Z
    ro = []
    for r in range(0, 6):
        l1 = lib_cyclic(2 * r + 2, (1, -1), aA)
        c1, c2, first, wit = compare_identity_words(l1, zz, 2 * r + 3)
        ro.append({"r": r, "n": 2 * r + 2, "induced_balls_iso": balls_iso(l1, zz, r),
                   "first_m_differ": first})
        assert balls_iso(l1, zz, r) and first == 2 * r + 2
    out["other"]["B3_radius_optimal"] = ro

    # ---- B3: D_r is weaker than B_r; loop graph is the exact object ---------
    f2 = lib_free((1, 2), ("a", "b"), "F_2 on {a,b}")
    g2 = lib_z_free_z2()
    out["other"]["B3_D_r_versus_B_r"] = {
        "lib1": f2["name"], "lib2": g2["name"],
        "D_iso_by_radius": [d_sets_iso(f2, g2, r) for r in range(0, 5)],
        "B_iso_by_radius": [balls_iso(f2, g2, r) for r in range(0, 5)]}
    lg = []
    for (l1, l2, cap) in ((lib_zn2(5, ((1, 0), (0, 1)), ("a", "b")),
                           lib_cyclic(5, (1, 1), ("a", "b")), 7),
                          (lib_cyclic(7, (1,), ("a",)), lib_cyclic(10, (1,), ("a",)), 11),
                          (lib_cyclic(6, (1, -1), aA), lib_cyclic(8, (1, -1), aA), 8),
                          (lib_transp(3), lib_racg_transp(3), 6)):
        c1, c2, first, wit = compare_identity_words(l1, l2, cap)
        row = {"lib1": l1["name"], "lib2": l2["name"], "first_m_differ": first,
               "loop_iso_by_L": [loop_graphs_iso(l1, l2, L) for L in range(cap + 1)]}
        for L in range(cap + 1):
            agree = first is None or L < first
            assert row["loop_iso_by_L"][L] == agree, (row, L)
        lg.append(row)
    out["other"]["B3_loop_graph_criterion"] = lg

    # ---- B4 -----------------------------------------------------------------
    Q = out["quotients"]
    Q.append(analyse_quotient("Q1", lib_cyclic(12, (1, -1), aA), lib_cyclic(6, (1, -1), aA), 8,
                              note="Z/12 -> Z/6, inverse-closed"))
    Q.append(analyse_quotient("Q2", lib_zn2(5, ((1, 0), (0, 1)), ("a", "b")),
                              lib_cyclic(5, (1, 1), ("a", "b")), 7,
                              note="(Z/5)^2 -> Z/5, (x,y) -> x+y; not inverse-closed: "
                                   "undirected systole 2, positive systole 5"))
    # S_4 -> S_3 through the Klein four-group, transposition symbols
    t4, n4 = transpositions(4)
    # action of S_4 on the three pairings {12|34, 13|24, 14|23}
    pairings = [frozenset({frozenset({0, 1}), frozenset({2, 3})}),
                frozenset({frozenset({0, 2}), frozenset({1, 3})}),
                frozenset({frozenset({0, 3}), frozenset({1, 2})})]

    def act(p):
        return tuple(pairings.index(frozenset(frozenset(p[x] for x in blk) for blk in pr))
                     for pr in pairings)
    Q.append(analyse_quotient("Q3", lib_perm("S_4,transpositions", t4, n4),
                              lib_perm("S_3 = S_4/V_4, images of the six transpositions",
                                       [act(p) for p in t4], n4), 5,
                              note="kernel V_4 contains (12)(34) of length 2"))
    Q.append(analyse_quotient("Q4", lib_racg_transp(4), lib_transp(4), 6,
                              note="W_4 -> S_4; kernel first met at length 4"))
    Q.append(analyse_quotient("Q5", lib_dihedral(6), lib_dihedral(3), 8,
                              note="D_6 -> D_3 (reduce mod 3)"))
    for rec in Q:
        for name, val in rec["checks"].items():
            assert val, (rec["pair"], name)

    out["seconds"] = round(time.time() - t0, 2)
    with open(args.out, "w") as fh:
        json.dump(out, fh, indent=1)
    # short console summary
    for rec in P:
        print("%-8s r_max=%s%s first_m=%s signed_first=%s  %s | %s" % (
            rec["pair"], rec["r_max"], "+" if rec["r_cap_reached"] else "",
            rec["first_m_differ"], rec["first_signed_length_differ"],
            rec["lib1"], rec["lib2"]))
    for rec in Q:
        print("%-8s first_strict=%s sys+=%s sys=%s  %s -> %s" % (
            rec["pair"], rec["first_m_strict_inclusion"], rec["positive_systole"],
            rec["undirected_systole"], rec["G"], rec["H"]))
    print("all assertions passed; %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
