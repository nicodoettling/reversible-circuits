"""Method EVENWORDS: direct enumeration of even-multiplicity words over T_v.

Independent of the canonical-pattern enumerator (patterns.py): no relabelling
of points, no (N)_v weights.  A word with every letter of even multiplicity
is a restricted growth string (RGS) b_1..b_k whose blocks all have even size
(block = set of positions carrying the same letter, blocks numbered by first
appearance), together with an injective assignment of transpositions to
blocks.

Symmetry used: S_v acts on words by relabelling points, preserving "product is
the identity", membership in T and the multiplicity profile.
  sym=1: S_v is transitive on transpositions, so the count of words in any
         class is M times the count of those whose block-0 letter is (0,1).
  sym=2: additionally, Stab((0,1)) = S_{0,1} x S_{2..v-1} has two orbits on
         the other transpositions: those sharing one point with (0,1)
         (2(v-2) of them, representative (0,2)) and those disjoint from it
         (C(v-2,2), representative (2,3)).  For RGS with >= 2 blocks the
         block-1 letter is fixed to a representative and weighted by the
         orbit size.  RGS with one block are handled directly.
The two modes are compared in run_seeds.py on every (v,k) where both run.

Tests: identity by composing the letters (array swaps); membership in T by
T_MATCH (t_membership.py), applied to identity words only (T is contained in
Omega because both moves preserve the product in S_N).

Output: dict (profile, is_identity, is_T) -> number of words on [v] (points
may be unused) of length k.
"""

import itertools
from collections import defaultdict

from t_membership import t_match


def rgs_even(k):
    out = []
    sizes = []
    seq = []

    def rec(i):
        rem = k - i
        odd = sum(1 for s in sizes if s % 2)
        if odd > rem:
            return
        if i == k:
            out.append(tuple(seq))
            return
        for b in range(len(sizes) + 1):
            if b == len(sizes):
                sizes.append(1)
                seq.append(b)
                rec(i + 1)
                seq.pop()
                sizes.pop()
            else:
                sizes[b] += 1
                seq.append(b)
                rec(i + 1)
                seq.pop()
                sizes[b] -= 1

    rec(0)
    return out


def _classify(v, rgs, letters, ident):
    perm = list(ident)
    for x in rgs:
        a, b = letters[x]
        perm[a], perm[b] = perm[b], perm[a]
    if perm == ident:
        return True, t_match([letters[x] for x in rgs])
    return False, False


def _chunk(args):
    v, rgs_list, sym = args
    ts = [(a, b) for a in range(v) for b in range(a + 1, v)]
    t0 = (0, 1)
    res = defaultdict(int)
    ident = list(range(v))
    if sym == 2:
        reps = []
        if v >= 3:
            reps.append(((0, 2), 2 * (v - 2)))
        if v >= 4:
            reps.append(((2, 3), (v - 2) * (v - 3) // 2))
    for rgs in rgs_list:
        r = max(rgs) + 1
        sizes = [0] * r
        for x in rgs:
            sizes[x] += 1
        prof = tuple(sorted(sizes, reverse=True))
        if sym == 1 or r == 1:
            rest = [t for t in ts if t != t0]
            for tail in itertools.permutations(rest, r - 1):
                letters = (t0,) + tail
                key = (prof,) + _classify(v, rgs, letters, ident)
                res[key] += 1
        else:
            for t1, wgt in reps:
                rest = [t for t in ts if t != t0 and t != t1]
                for tail in itertools.permutations(rest, r - 2):
                    letters = (t0, t1) + tail
                    key = (prof,) + _classify(v, rgs, letters, ident)
                    res[key] += wgt
    return dict(res)


def even_word_counts(v, k, workers=1, rgs=None, sym=1):
    """Counts over all even-multiplicity words of length k over T_v."""
    if k == 0:
        return {((), True, True): 1}
    M = v * (v - 1) // 2
    if M == 0:
        return {}
    if rgs is None:
        rgs = rgs_even(k)
    rgs = [x for x in rgs if max(x) + 1 <= M]
    total = defaultdict(int)
    if workers <= 1:
        parts = [_chunk((v, rgs, sym))]
    else:
        import multiprocessing as mp

        nchunks = min(len(rgs), workers * 8)
        chunks = [rgs[i::nchunks] for i in range(nchunks)]
        ctx = mp.get_context("fork")
        with ctx.Pool(workers) as pool:
            parts = pool.map(_chunk, [(v, c, sym) for c in chunks], chunksize=1)
    for part in parts:
        for key, c in part.items():
            total[key] += c * M
    return dict(total)
