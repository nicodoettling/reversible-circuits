"""Coordinator audit of U1-B and U1-C: smallest decisive checks, independent of all worker code.

(1) delta(N,m) for transpositions with T = words reducible to the empty word by
    "t t -> empty" and swapping adjacent disjoint transpositions.  Membership by exhaustive
    closure (BFS over all words reachable by swaps and cancellations), no shortcut criterion.
(2) Locality witnesses: Z/(2r+2) vs Z with S={+1,-1} (undirected balls of radius r isomorphic,
    identity words agree up to length 2r+1, differ at 2r+2); directed counterexample S={+1}, Z/3 vs Z.
Usage: python3 -B u1bc_audit.py OUT.json
"""
from fractions import Fraction as F
from itertools import product, combinations
import json, sys, time

def transpositions(N): return list(combinations(range(N), 2))
def apply_word(word, N):
    p = list(range(N))            # rightmost letter acts first
    for (a, b) in reversed(word):
        p[a], p[b] = p[b], p[a]   # exact for the identity test: reversal maps identity words to identity words
    return p
def reducible(word):
    """True iff the empty word is reachable by adjacent cancellations and swaps of adjacent disjoint letters."""
    start = tuple(word); seen = {start}; stack = [start]
    while stack:
        w = stack.pop()
        if not w: return True
        for i in range(len(w) - 1):
            x, y = w[i], w[i + 1]
            if x == y:
                nxt = w[:i] + w[i + 2:]
            elif not (set(x) & set(y)):
                nxt = w[:i] + (y, x) + w[i + 2:]
            else:
                continue
            if nxt not in seen:
                seen.add(nxt); stack.append(nxt)
    return False

t0 = time.time(); out = {"python": sys.version, "delta": {}, "locality": {}}
ident = lambda N: list(range(N))
for (N, m) in [(3, 2), (3, 4), (4, 4), (5, 4), (6, 4), (3, 6), (4, 6), (5, 6)]:
    T = transpositions(N); omega = 0; outside = 0; even_outside = 0
    for w in product(T, repeat=m):
        if apply_word(w, N) != ident(N): continue
        omega += 1
        if not reducible(w):
            outside += 1
            if all(w.count(t) % 2 == 0 for t in set(w)): even_outside += 1
    d = F(outside, omega)
    out["delta"]["%d,%d" % (N, m)] = {"omega": omega, "outside_T": outside, "delta": str(d), "even_multiplicity_outside_T": even_outside}
    print("N=%d m=%d |Omega|=%d outside T=%d delta=%s even-multiplicity words outside T=%d" % (N, m, omega, outside, d, even_outside))
D = out["delta"]
assert D["3,4"]["omega"] == 27 and D["4,4"]["omega"] == 120 and D["4,6"]["omega"] == 3936
assert D["3,4"]["delta"] == "4/9", "author value delta(3,4)=4/9"
assert D["4,6"]["delta"] == "30/41", "author value delta(4,6)=30/41"
for N in (3, 4, 5, 6):   # coordinator prediction: at m=4 the words outside T are the 12*C(N,3) three-letter words
    assert D["%d,4" % N]["outside_T"] == 2 * N * (N - 1) * (N - 2), N
    assert D["%d,4" % N]["even_multiplicity_outside_T"] == 0
for N in (3, 4, 5):      # exact-reference claim: 6*C(N,3) even-multiplicity identity words outside T at m=6
    assert D["%d,6" % N]["even_multiplicity_outside_T"] == N * (N - 1) * (N - 2), N
# (2) locality witnesses
def id_words_cyclic(n, gens, m):   # n=0 means Z
    res = set()
    for w in product(range(len(gens)), repeat=m):
        s = sum(gens[i] for i in w)
        if (s % n == 0) if n else (s == 0): res.add(w)
    return res
for r in (1, 2, 3):
    n = 2 * r + 2
    first_diff = next(m for m in range(0, 2 * r + 4) if id_words_cyclic(n, (1, -1), m) != id_words_cyclic(0, (1, -1), m))
    out["locality"]["Z/%d vs Z, S={+1,-1}, r=%d" % (n, r)] = {"first_differing_length": first_diff}
    assert first_diff == 2 * r + 2, (r, first_diff)
    print("Z/%d vs Z, S={+1,-1}: undirected balls of radius %d are paths on %d points in both; first differing length %d" % (n, r, 2 * r + 1, first_diff))
fd = next(m for m in range(0, 6) if id_words_cyclic(3, (1,), m) != id_words_cyclic(0, (1,), m))
out["locality"]["directed: Z/3 vs Z, S={+1}, out-ball radius 1"] = {"first_differing_length": fd}
assert fd == 3   # > r+1 = 2: the out-ball {0,1} with one edge is the same in both, yet length 3 differs
print("directed counterexample: Z/3 vs Z with S={+1}: out-balls of radius 1 agree, identity words first differ at length", fd)
out["runtime_s"] = round(time.time() - t0, 1)
json.dump(out, open(sys.argv[1], "w"), indent=1); print("all assertions passed; runtime %.1fs" % (time.time() - t0))
