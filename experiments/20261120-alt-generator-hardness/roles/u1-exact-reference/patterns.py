"""Method PAT: canonical-pattern enumeration of even-multiplicity words.

A word over T_N is relabelled by order of first appearance of points; when a
letter introduces two new points at once they receive consecutive labels
(k, k+1), the smaller original point getting the smaller label (tie-break).
The resulting canonical word C uses labels 0..v-1.  Every word has exactly
one canonical form, and the words with canonical form C are exactly the
phi(C) for injective phi: [v] -> [N] respecting the tie-break, so

    #words with canonical form C = (N)_v / 2^d(C),

d(C) = number of letters that introduced two new points.  Being an identity
word, being in T (C5(ii)), and the multiplicity profile are invariant under
relabelling, so every count below is  sum over C of (N)_v / 2^d.

Enumeration: depth-first over positions; at each position either repeat an
existing letter, or introduce a new letter (both endpoints old and not yet a
letter / one old endpoint and one new / two new).  Only words in which every
letter has even multiplicity are generated (prune when the number of letters
of odd count exceeds the remaining positions).

Tracked incrementally:
  * prefix product as an array over labels (right multiplication by (a b)
    swaps entries a and b), with the number of moved labels;
  * T_GREEDY stack (see t_membership.py; validated against T_BFS, T_MATCH);
  * profile code sum_j 16^count_j (base 16 > max count and > #letters).

Each leaf is recorded under key (profile code, v, d, is_identity, is_T).
`pattern_counts(m, workers)` returns {key: number of canonical words}.
"""

import sys
from collections import defaultdict

B = 16


def _make_dfs(m, res, split_depth=None, prefixes=None):
    la, lb, cnt = [], [], []
    edges = set()
    perm = list(range(2 * m + 2))
    st = {"moved": 0, "v": 0, "d": 0, "odd": 0, "pcode": 0}
    stack = []
    powB = [B**c for c in range(m + 2)]

    def apply(j):
        a, b = la[j], lb[j]
        pa, pb = perm[a], perm[b]
        before = (pa != a) + (pb != b)
        perm[a], perm[b] = pb, pa
        after = (pb != a) + (pa != b)
        st["moved"] += after - before
        # greedy stack
        hit = -1
        for i in range(len(stack) - 1, -1, -1):
            x = stack[i]
            if x == j:
                hit = i
                break
            xa, xb = la[x], lb[x]
            if xa == a or xa == b or xb == a or xb == b:
                break
        if hit >= 0:
            del stack[hit]
        else:
            stack.append(j)
        c = cnt[j]
        cnt[j] = c + 1
        st["pcode"] += powB[c + 1] - powB[c]
        st["odd"] += -1 if c & 1 else 1
        return hit

    def unapply(j, hit):
        c = cnt[j] - 1
        cnt[j] = c
        st["pcode"] -= powB[c + 1] - powB[c]
        st["odd"] -= -1 if c & 1 else 1
        if hit >= 0:
            stack.insert(hit, j)
        else:
            stack.pop()
        a, b = la[j], lb[j]
        pa, pb = perm[a], perm[b]
        before = (pa != a) + (pb != b)
        perm[a], perm[b] = pb, pa
        after = (pb != a) + (pa != b)
        st["moved"] += after - before

    def new_letter(a, b):
        j = len(la)
        la.append(a)
        lb.append(b)
        cnt.append(0)
        st["pcode"] += 1  # B**0 for the new letter's count 0
        edges.add((a, b))
        v0 = st["v"]
        if a == v0 and b == v0 + 1:
            st["v"] = v0 + 2
            st["d"] += 1
            kind = 2
        elif b == v0:
            st["v"] = v0 + 1
            kind = 1
        else:
            kind = 0
        return j, kind

    def drop_letter(kind):
        a, b = la.pop(), lb.pop()
        cnt.pop()
        st["pcode"] -= 1
        edges.discard((a, b))
        if kind == 2:
            st["v"] -= 2
            st["d"] -= 1
        elif kind == 1:
            st["v"] -= 1

    def dfs(pos, prefix):
        if split_depth is not None and pos == split_depth:
            prefixes.append(tuple(prefix))
            return
        if pos == m:
            key = (st["pcode"], st["v"], st["d"], st["moved"] == 0, not stack)
            res[key] += 1
            return
        rem = m - pos
        odd = st["odd"]
        r = len(la)
        for j in range(r):
            nodd = odd - 1 if cnt[j] & 1 else odd + 1
            if nodd > rem - 1:
                continue
            hit = apply(j)
            prefix.append((la[j], lb[j]))
            dfs(pos + 1, prefix)
            prefix.pop()
            unapply(j, hit)
        if odd + 1 <= rem - 1:
            v = st["v"]
            cands = [(a, b) for a in range(v) for b in range(a + 1, v) if (a, b) not in edges]
            cands += [(a, v) for a in range(v)]
            cands.append((v, v + 1))
            for (a, b) in cands:
                j, kind = new_letter(a, b)
                hit = apply(j)
                prefix.append((a, b))
                dfs(pos + 1, prefix)
                prefix.pop()
                unapply(j, hit)
                drop_letter(kind)

    def replay(prefix):
        for (a, b) in prefix:
            if (a, b) in edges:
                j = next(i for i in range(len(la)) if la[i] == a and lb[i] == b)
            else:
                j, _ = new_letter(a, b)
            apply(j)

    return dfs, replay


def _count_serial(m):
    res = defaultdict(int)
    dfs, _ = _make_dfs(m, res)
    dfs(0, [])
    return dict(res)


def _worker(args):
    m, prefix = args
    res = defaultdict(int)
    dfs, replay = _make_dfs(m, res)
    replay(prefix)
    dfs(len(prefix), list(prefix))
    return dict(res)


def split_prefixes(m, depth):
    pre = []
    dfs, _ = _make_dfs(m, defaultdict(int), split_depth=depth, prefixes=pre)
    dfs(0, [])
    return pre


def pattern_counts(m, workers=1, depth=None):
    if workers <= 1:
        return _count_serial(m)
    import multiprocessing as mp

    if depth is None:
        depth = min(m, 5)
    pre = split_prefixes(m, depth)
    total = defaultdict(int)
    ctx = mp.get_context("fork")
    with ctx.Pool(workers) as pool:
        for part in pool.imap_unordered(_worker, [(m, p) for p in pre], chunksize=1):
            for k, v in part.items():
                total[k] += v
    return dict(total)


def decode_profile(pcode, m):
    prof = []
    c = 0
    x = pcode
    while x:
        x, digit = divmod(x, B)
        prof.extend([c] * digit)
        c += 1
    return tuple(sorted(prof, reverse=True))


if __name__ == "__main__":
    import time

    m = int(sys.argv[1])
    w = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    t = time.time()
    r = pattern_counts(m, w)
    print(m, len(r), sum(r.values()), round(time.time() - t, 2))
