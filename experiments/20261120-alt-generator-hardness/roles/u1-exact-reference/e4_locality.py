"""E4: library pairs with isomorphic rooted labelled Cayley balls, different groups.

For a library (S, G, phi), Cay has an edge g -s-> g*phi(s) for every g, s.
d is the distance in the underlying undirected graph and B_r = {g: d(e,g) <= r}
with the induced labelled directed edges, rooted at e.

Hypothesis of B2 (checked by computation, not assumed): a bijection
f: B_r -> B'_r, f(e) = e', with g*phi(s) = h  <=>  f(g)*phi'(s) = f(h) for all
g, h in B_r and s in S.  Since each vertex has exactly one out- and one
in-edge per label in the full Cayley graph, such an f is unique if it exists;
it is built by BFS from e along labelled edges in both directions and then
every condition is verified explicitly (bijectivity, both directions of the
edge condition, membership of endpoints in the balls).  r* is the largest r
for which the check passes (the property is monotone in r).

Identity-word sets: for each m, |Omega_m|, |Omega'_m| and |Omega_m cap
Omega'_m| are computed exactly by meet in the middle over G x G' (words are
over the common S, evaluated simultaneously in both groups):
   |Omega cap Omega'| = sum_{(g,g')} F_a(g,g') F_b(g^-1, g'^-1),  a+b = m,
where F_j(g,g') counts words of length j with ev = g and ev' = g'.  The sets
are equal iff the three numbers coincide.  For the first m where they differ
an explicit witness word is extracted and re-evaluated directly.

B1 check: for each m, the set of prefix products of identity words of length
m is {g : g in F_i, g^-1 in F_{m-i} for some i}; its maximal distance from e is
compared with floor(m/2).

Products act rightmost first throughout (permutations: (p*q)[x] = p[q[x]]).
Usage: python3 -B e4_locality.py
"""

from collections import deque

from meta import Run


# ---------------------------------------------------------------- groups
class Cyclic:
    def __init__(self, n):
        self.n, self.e, self.name = n, 0, "Z_%d" % n

    def mul(self, a, b):
        return (a + b) % self.n

    def inv(self, a):
        return (-a) % self.n

    def show(self, a):
        return str(a)


class Perm:
    def __init__(self, n):
        self.n, self.e, self.name = n, tuple(range(n)), "S_%d" % n

    def mul(self, p, q):
        return tuple(p[x] for x in q)

    def inv(self, p):
        r = [0] * len(p)
        for i, x in enumerate(p):
            r[x] = i
        return tuple(r)

    def show(self, p):
        # cycle notation on 0..n-1
        seen, cyc = set(), []
        for i in range(len(p)):
            if i in seen or p[i] == i:
                continue
            c, j = [], i
            while j not in seen:
                seen.add(j)
                c.append(j)
                j = p[j]
            cyc.append("(" + " ".join(map(str, c)) + ")")
        return "".join(cyc) or "id"


class Elem2:
    def __init__(self, k):
        self.k, self.e, self.name = k, 0, "(Z_2)^%d" % k

    def mul(self, a, b):
        return a ^ b

    def inv(self, a):
        return a

    def show(self, a):
        return format(a, "0%db" % self.k)


class SL2:
    def __init__(self, p):
        self.p, self.e, self.name = p, (1, 0, 0, 1), "SL_2(F_%d)" % p

    def mul(self, x, y):
        a, b, c, d = x
        e, f, g, h = y
        p = self.p
        return ((a * e + b * g) % p, (a * f + b * h) % p, (c * e + d * g) % p, (c * f + d * h) % p)

    def inv(self, x):
        a, b, c, d = x
        p = self.p
        return (d % p, (-b) % p, (-c) % p, a % p)

    def show(self, x):
        return "[[%d,%d],[%d,%d]]" % x


def dihedral_perm(n, kind):
    # D_n acting on Z_n: reflection s: i -> -i, reflection t: i -> 1-i
    if kind == "s":
        return tuple((-i) % n for i in range(n))
    return tuple((1 - i) % n for i in range(n))


def ncycle(n):
    return tuple((i + 1) % n for i in range(n))


def transp(n, a, b):
    p = list(range(n))
    p[a], p[b] = p[b], p[a]
    return tuple(p)


# ---------------------------------------------------------------- balls
def distances(G, phi, S, rmax):
    dist = {G.e: 0}
    dq = deque([G.e])
    gens = []
    for s in S:
        gens.append(phi[s])
        gens.append(G.inv(phi[s]))
    while dq:
        g = dq.popleft()
        if dist[g] >= rmax:
            continue
        for x in gens:
            h = G.mul(g, x)
            if h not in dist:
                dist[h] = dist[g] + 1
                dq.append(h)
    return dist


def ball_iso(G, phi, H, psi, S, r):
    dG = distances(G, phi, S, r)
    dH = distances(H, psi, S, r)
    B = {g for g, d in dG.items() if d <= r}
    Bp = {g for g, d in dH.items() if d <= r}
    info = {"r": r, "size": len(B), "size_prime": len(Bp)}
    if len(B) != len(Bp):
        info["iso"] = False
        info["reason"] = "ball sizes differ"
        return info
    f = {G.e: H.e}
    used = {H.e}
    dq = deque([G.e])
    while dq:
        g = dq.popleft()
        for s in S:
            for fwd in (True, False):
                x = phi[s] if fwd else G.inv(phi[s])
                y = psi[s] if fwd else H.inv(psi[s])
                h = G.mul(g, x)
                hp = H.mul(f[g], y)
                inB, inBp = h in B, hp in Bp
                if inB != inBp:
                    info["iso"] = False
                    info["reason"] = "edge %s from %s leaves one ball only" % (s if fwd else s + "^-1", G.show(g))
                    return info
                if not inB:
                    continue
                if h in f:
                    if f[h] != hp:
                        info["iso"] = False
                        info["reason"] = "inconsistent image at %s" % G.show(h)
                        return info
                else:
                    if hp in used:
                        info["iso"] = False
                        info["reason"] = "not injective at %s" % G.show(h)
                        return info
                    f[h] = hp
                    used.add(hp)
                    dq.append(h)
    # explicit verification of every condition of B2
    ok = len(f) == len(B) and set(f) == B and set(f.values()) == Bp
    if ok:
        finv = {v: k for k, v in f.items()}
        for g in B:
            for s in S:
                h = G.mul(g, phi[s])
                hp = H.mul(f[g], psi[s])
                if (h in B) != (hp in Bp):
                    ok = False
                elif h in B and f[h] != hp:
                    ok = False
                # reverse direction: f(g) psi(s) = f(h) for h in B  =>  g phi(s) = h
                if hp in Bp and G.mul(g, phi[s]) != finv[hp]:
                    ok = False
    info["iso"] = ok
    if not ok:
        info["reason"] = "verification failed"
    return info


# ---------------------------------------------------------------- identity words
def layers_pair(G, phi, H, psi, S, jmax):
    """F_j as dict (g, g') -> [count, representative word] for j = 0..jmax."""
    F = [{(G.e, H.e): [1, ()]}]
    for _ in range(jmax):
        new = {}
        for (g, gp), (c, w) in F[-1].items():
            for s in S:
                key = (G.mul(g, phi[s]), H.mul(gp, psi[s]))
                ent = new.get(key)
                if ent is None:
                    new[key] = [c, w + (s,)]
                else:
                    ent[0] += c
        F.append(new)
    return F


def compare_sets(G, phi, H, psi, S, mmax):
    F = layers_pair(G, phi, H, psi, S, (mmax + 1) // 2)
    rows = []
    first = None
    witness = None
    for m in range(mmax + 1):
        a, b = (m + 1) // 2, m // 2
        FA, FB = F[a], F[b]
        # projections
        pa, pb, qa, qb = {}, {}, {}, {}
        for (g, gp), (c, _) in FA.items():
            pa[g] = pa.get(g, 0) + c
            qa[gp] = qa.get(gp, 0) + c
        for (g, gp), (c, _) in FB.items():
            pb[g] = pb.get(g, 0) + c
            qb[gp] = qb.get(gp, 0) + c
        om = sum(c * pb.get(G.inv(g), 0) for g, c in pa.items())
        omp = sum(c * qb.get(H.inv(g), 0) for g, c in qa.items())
        both = sum(c * FB.get((G.inv(g), H.inv(gp)), [0])[0] for (g, gp), (c, _) in FA.items())
        equal = om == omp == both
        rows.append({"m": m, "Omega": om, "Omega_prime": omp, "intersection": both, "equal": equal,
                     "Omega_minus_Omega_prime": om - both, "Omega_prime_minus_Omega": omp - both})
        if not equal and first is None:
            first = m
            witness = find_witness(G, phi, H, psi, S, FA, FB)
    return rows, first, witness, F


def find_witness(G, phi, H, psi, S, FA, FB):
    byG, byH = {}, {}
    for (h, hp), (c, w) in FB.items():
        byG.setdefault(h, []).append((hp, w))
        byH.setdefault(hp, []).append((h, w))
    for (g, gp), (c, u) in FA.items():
        for hp, v in byG.get(G.inv(g), []):
            if H.mul(gp, hp) != H.e:
                return u + v
        for h, v in byH.get(H.inv(gp), []):
            if G.mul(g, h) != G.e:
                return u + v
    return None


def evaluate(G, phi, word):
    x = G.e
    for s in word:
        x = G.mul(x, phi[s])
    return x


def b1_check(G, phi, S, mmax):
    # L[i] = set of products of words of length exactly i (all prefix lengths covered)
    L = [{G.e}]
    for _ in range(mmax):
        L.append({G.mul(g, phi[s]) for g in L[-1] for s in S})
    dist = distances(G, phi, S, mmax)
    out = []
    for m in range(mmax + 1):
        pts = set()
        for i in range(m + 1):
            for g in L[i]:
                if G.inv(g) in L[m - i]:
                    pts.add(g)
        md = max((dist[g] for g in pts), default=None)
        out.append({"m": m, "prefix_points": len(pts), "max_distance": md, "bound_floor_m_over_2": m // 2,
                    "ok": md is None or md <= m // 2})
    return out


def run_pair(name, note, S, G, phi, H, psi, mmax, rcap=30, mb1=12):
    rec = {"name": name, "note": note, "symbols": S, "G": G.name, "G_prime": H.name,
           "phi": {s: G.show(phi[s]) for s in S}, "phi_prime": {s: H.show(psi[s]) for s in S}}
    for tag, K, ph in (("G", G, phi), ("G_prime", H, psi)):
        imgs = [ph[s] for s in S]
        rec["%s_phi_injective" % tag] = len(set(imgs)) == len(imgs)
        rec["%s_phiS_closed_under_inverses" % tag] = all(K.inv(x) in imgs for x in imgs)
    isos = []
    rstar = None
    for r in range(0, rcap + 1):
        info = ball_iso(G, phi, H, psi, S, r)
        isos.append(info)
        if not info["iso"]:
            break
        rstar = r
    rec["ball_checks"] = isos
    rec["r_star"] = rstar
    rows, first, witness, F = compare_sets(G, phi, H, psi, S, mmax)
    rec["identity_word_sets"] = rows
    rec["first_m_sets_differ"] = first
    rec["B2_prediction_equal_for_m_le_2r*+1"] = all(r["equal"] for r in rows if rstar is not None and r["m"] <= 2 * rstar + 1)
    rec["B2_bound_2r*+1"] = None if rstar is None else 2 * rstar + 1
    if witness is not None:
        rec["witness_word"] = list(witness)
        rec["witness_eval_G"] = G.show(evaluate(G, phi, witness))
        rec["witness_eval_G_prime"] = H.show(evaluate(H, psi, witness))
    mb1 = min(mmax, mb1)
    rec["B1_check_G"] = b1_check(G, phi, S, mb1)
    rec["B1_check_G_prime"] = b1_check(H, psi, S, mb1)
    rec["B1_all_ok"] = all(x["ok"] for x in rec["B1_check_G"] + rec["B1_check_G_prime"])
    print("%-34s r*=%s  2r*+1=%s  first differing m=%s  witness=%s  B1 ok=%s  inj=%s/%s closed=%s/%s" % (
        name, rstar, rec["B2_bound_2r*+1"], first, "".join(witness) if witness else None, rec["B1_all_ok"],
        rec["G_phi_injective"], rec["G_prime_phi_injective"], rec["G_phiS_closed_under_inverses"],
        rec["G_prime_phiS_closed_under_inverses"]), flush=True)
    return rec


def main():
    run = Run()
    pairs = []
    # P1: cyclic, phi(S) not closed under inverses
    S = ["s"]
    pairs.append(run_pair("P1 Z_6 vs Z_7, s->1", "phi(S)={1} not closed under inverses",
                          S, Cyclic(6), {"s": 1}, Cyclic(7), {"s": 1}, 16))
    # P2: dihedral, non-injective phi
    S = ["a", "b", "c"]
    D3, D4 = Perm(3), Perm(4)
    pairs.append(run_pair("P2 S_3=D_3 vs D_4, a,b->s c->t", "phi non-injective: phi(a)=phi(b) (a reflection)",
                          S, D3, {"a": dihedral_perm(3, "s"), "b": dihedral_perm(3, "s"), "c": dihedral_perm(3, "t")},
                          D4, {"a": dihedral_perm(4, "s"), "b": dihedral_perm(4, "s"), "c": dihedral_perm(4, "t")}, 12))
    # P3: transpositions of S_4 vs basis of (Z_2)^6
    ts = [(a, b) for a in range(4) for b in range(a + 1, 4)]
    S = ["t%d%d" % t for t in ts]
    pairs.append(run_pair("P3 S_4 transpositions vs (Z_2)^6", "transposition model T_4 against a free elementary abelian 2-group",
                          S, Perm(4), {"t%d%d" % t: transp(4, *t) for t in ts},
                          Elem2(6), {"t%d%d" % t: 1 << i for i, t in enumerate(ts)}, 8))
    # P4: S_5 vs S_6, standard generators (n-cycle, transposition), not closed under inverses
    S = ["x", "y"]
    pairs.append(run_pair("P4 S_5 vs S_6, x->n-cycle y->(0 1)", "phi(S) not closed under inverses (x^-1 missing)",
                          S, Perm(5), {"x": ncycle(5), "y": transp(5, 0, 1)},
                          Perm(6), {"x": ncycle(6), "y": transp(6, 0, 1)}, 14))
    # P5: same with a duplicated symbol: non-injective and not closed under inverses
    S = ["x", "x2", "y"]
    pairs.append(run_pair("P5 S_5 vs S_6, x,x2->n-cycle y->(0 1)", "non-injective and not closed under inverses",
                          S, Perm(5), {"x": ncycle(5), "x2": ncycle(5), "y": transp(5, 0, 1)},
                          Perm(6), {"x": ncycle(6), "x2": ncycle(6), "y": transp(6, 0, 1)}, 12))
    # P6/P7: SL_2(F_p) with Sanov generators (free in SL_2(Z)), not closed under inverses
    S = ["a", "b"]
    for p, q, mm in ((11, 13, 22), (101, 103, 34)):
        Gp, Gq = SL2(p), SL2(q)
        pairs.append(run_pair("P%s SL_2(F_%d) vs SL_2(F_%d), Sanov" % ("6" if p == 11 else "7", p, q),
                              "a=[[1,2],[0,1]], b=[[1,0],[2,1]]; phi(S) not closed under inverses",
                              S, Gp, {"a": (1, 2, 0, 1), "b": (1, 0, 2, 1)}, Gq, {"a": (1, 2, 0, 1), "b": (1, 0, 2, 1)}, mm))
    # P8: SL_2 with Sanov generators and their inverses (closed under inverses)
    S = ["a", "A", "b", "B"]
    p, q = 101, 103
    pairs.append(run_pair("P8 SL_2(F_101) vs SL_2(F_103), Sanov+inv", "closed under inverses",
                          S, SL2(p), {"a": (1, 2, 0, 1), "A": (1, p - 2, 0, 1), "b": (1, 0, 2, 1), "B": (1, 0, p - 2, 1)},
                          SL2(q), {"a": (1, 2, 0, 1), "A": (1, q - 2, 0, 1), "b": (1, 0, 2, 1), "B": (1, 0, q - 2, 1)}, 14, mb1=9))
    # Inverse-closed extensions of the non-closed libraries P1, P4, P6: same undirected
    # balls; the first differing m is the length of the shortest distinguishing word over
    # S and S^-1 (a "mixed" relation).
    ext = []
    ext.append(run_pair("P1x Z_6 vs Z_7, s->1, S->-1", "inverse-closed extension of P1",
                        ["s", "S"], Cyclic(6), {"s": 1, "S": 5}, Cyclic(7), {"s": 1, "S": 6}, 10))
    G5, G6 = Perm(5), Perm(6)
    ext.append(run_pair("P4x S_5 vs S_6, x, X=x^-1, y", "inverse-closed extension of P4",
                        ["x", "X", "y"], G5, {"x": ncycle(5), "X": G5.inv(ncycle(5)), "y": transp(5, 0, 1)},
                        G6, {"x": ncycle(6), "X": G6.inv(ncycle(6)), "y": transp(6, 0, 1)}, 10))
    ext.append(run_pair("P6x SL_2(F_11) vs SL_2(F_13), Sanov+inv", "inverse-closed extension of P6",
                        ["a", "A", "b", "B"], SL2(11), {"a": (1, 2, 0, 1), "A": (1, 9, 0, 1), "b": (1, 0, 2, 1), "B": (1, 0, 9, 1)},
                        SL2(13), {"a": (1, 2, 0, 1), "A": (1, 11, 0, 1), "b": (1, 0, 2, 1), "B": (1, 0, 11, 1)}, 10))
    run.write("e4_locality.json", {
        "task": "E4 locality pairs (Statement B)",
        "ball_definition": "undirected distance in Cay(G,S,phi); induced labelled directed edges; rooted at e",
        "pairs": pairs,
        "inverse_closed_extensions": ext,
        "note_P7_P8": "P8 is the inverse-closed extension of P7",
    })


if __name__ == "__main__":
    main()
