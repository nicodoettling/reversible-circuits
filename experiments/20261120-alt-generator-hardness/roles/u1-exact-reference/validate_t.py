"""Cross-validate the three decision procedures for T (C5(ii)) on all words.

For each (N,m) every word of T_N^m is tested with T_GREEDY and T_MATCH; T_BFS
(literal definition) is run on every word when bfs_all, otherwise on every
word with all multiplicities even (a word with an odd multiplicity cannot be
reduced to the empty word since both moves preserve each letter's
multiplicity mod 2).  Also checks that every T word is an identity word.
Writes t_validation.json.
"""

import itertools
import time

from meta import Run
from t_membership import t_bfs, t_greedy, t_match

CASES = [(3, 2, True), (3, 4, True), (3, 6, True), (4, 2, True), (4, 4, True), (4, 6, True),
         (5, 2, True), (5, 4, True), (6, 4, True), (5, 6, False), (3, 8, False), (4, 8, False),
         (3, 10, False)]


def run_case(n, m, bfs_all):
    ts = [(a, b) for a in range(n) for b in range(a + 1, n)]
    out = {"N": n, "m": m, "bfs_on_all_words": bfs_all, "words": 0, "T": 0, "identity": 0,
           "disagreements": 0, "T_not_identity": 0, "bfs_runs": 0}
    ident = list(range(n))
    for w in itertools.product(ts, repeat=m):
        out["words"] += 1
        g = t_greedy(w)
        mt = t_match(w)
        mult = {}
        for x in w:
            mult[x] = mult.get(x, 0) + 1
        even = all(c % 2 == 0 for c in mult.values())
        if bfs_all or even:
            b = t_bfs(w)
            out["bfs_runs"] += 1
        else:
            b = False
        perm = list(ident)
        for (a, c) in w:
            perm[a], perm[c] = perm[c], perm[a]
        is_id = perm == ident
        out["identity"] += is_id
        if not (g == mt == b):
            out["disagreements"] += 1
        if g:
            out["T"] += 1
            if not is_id:
                out["T_not_identity"] += 1
    return out


def main():
    run = Run()
    res = []
    for n, m, ba in CASES:
        t = time.time()
        r = run_case(n, m, ba)
        r["seconds"] = round(time.time() - t, 2)
        res.append(r)
        print(r, flush=True)
    ok = all(r["disagreements"] == 0 and r["T_not_identity"] == 0 for r in res)
    run.write("t_validation.json", {"task": "validate T_GREEDY, T_MATCH, T_BFS", "all_ok": ok, "cases": res})
    print("all_ok", ok)


if __name__ == "__main__":
    main()
