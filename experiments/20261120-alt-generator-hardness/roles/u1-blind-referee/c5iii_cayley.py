#!/usr/bin/env python3
"""C5(iii) illustration: library {a, a^-1, b, b^-1} -> SL_2(F_p) with
a = [[1,2],[0,1]], b = [[1,0],[2,1]] (Zemor-type generators), T = freely
trivial words.  delta(m) = 1 - |T_m|/|Omega_m| (T is contained in Omega).
|Omega_m| by DP over group elements; |T_m| = closed walks of length m on the
4-regular tree (DP on distance).  Also: a shortest relation and the hash
collision it yields (u != v freely reduced, H(u) = H(v)).
Run: python3 -B c5iii_cayley.py -> c5iii_cayley.json
"""
import json
from collections import deque
from fractions import Fraction


def mat_mul(X, Y, p):
    a, b, c, d = X
    e, f, g, h = Y
    return ((a * e + b * g) % p, (a * f + b * h) % p, (c * e + d * g) % p, (c * f + d * h) % p)


def gens(p):
    a = (1, 2, 0, 1)
    ai = (1, p - 2, 0, 1)
    b = (1, 0, 2, 1)
    bi = (1, 0, p - 2, 1)
    return {"a": a, "A": ai, "b": b, "B": bi}


INV = {"a": "A", "A": "a", "b": "B", "B": "b"}


def tree_closed_walks(mmax, deg=4):
    vec = {0: 1}
    res = [1]
    for _ in range(mmax):
        new = {}
        for d, c in vec.items():
            if d == 0:
                new[1] = new.get(1, 0) + deg * c
            else:
                new[d - 1] = new.get(d - 1, 0) + c
                new[d + 1] = new.get(d + 1, 0) + (deg - 1) * c
        vec = new
        res.append(vec.get(0, 0))
    return res


def free_reduce(w):
    st = []
    for s in w:
        if st and st[-1] == INV[s]:
            st.pop()
        else:
            st.append(s)
    return st


def shortest_relation(p):
    """BFS over freely reduced words by element; first coincidence gives a relation."""
    G = gens(p)
    I = (1, 0, 0, 1)
    seen = {I: ""}
    dq = deque([I])
    while dq:
        g = dq.popleft()
        u = seen[g]
        for s, M in G.items():
            if u and u[-1] == INV[s]:
                continue
            h = mat_mul(g, M, p)
            w = u + s
            if h in seen:
                v = seen[h]
                rel = free_reduce(list(w) + [INV[x] for x in reversed(v)])
                if rel:
                    return w, v, "".join(rel)
            else:
                seen[h] = w
                dq.append(h)
    return None


def main():
    out = {"instances": []}
    mmax = 24
    T = tree_closed_walks(mmax)
    for p in (5, 7, 11, 13):
        G = gens(p)
        I = (1, 0, 0, 1)
        vec = {I: 1}
        om = [1]
        for _ in range(mmax):
            new = {}
            for g, c in vec.items():
                for M in G.values():
                    h = mat_mul(g, M, p)
                    new[h] = new.get(h, 0) + c
            vec = new
            om.append(vec.get(I, 0))
        rows = []
        first_pos = None
        for m in range(0, mmax + 1):
            if om[m] == 0:
                rows.append({"m": m, "Omega": 0})
                continue
            assert T[m] <= om[m]
            d = 1 - Fraction(T[m], om[m])
            if d > 0 and first_pos is None:
                first_pos = m
            rows.append({"m": m, "Omega": om[m], "T": T[m], "delta": float(d)})
        u, v, rel = shortest_relation(p)
        # verify collision
        def H(word):
            X = I
            for s in word:
                X = mat_mul(X, G[s], p)
            return X
        assert H(u) == H(v) and free_reduce(list(u)) == list(u) and free_reduce(list(v)) == list(v) and u != v
        out["instances"].append({"p": p, "order_SL2": p * (p * p - 1), "first_m_with_delta>0": first_pos,
                                 "collision_u": u, "collision_v": v, "relation_u_v^-1_reduced": rel,
                                 "relation_length": len(rel), "rows": rows})
        print(p, "first m with delta>0:", first_pos, "collision", u, v, "relation", rel,
              "delta at m=24:", rows[-1].get("delta"))
    with open("c5iii_cayley.json", "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
