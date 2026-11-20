"""Method EVENWORDS runs: seeds for the component recursion = direct counts.

All (v,k) with 2 <= v <= 7 and k in {2,4,...,12}, computed with sym=2.
For v <= 6 and k <= 10 the same counts are recomputed with sym=1 and compared.
Writes evenword_counts.json with rows [profile, is_identity, is_T, count]
(counts over all even-multiplicity words on [v] of length k).
Usage: python3 -B run_seeds.py [WORKERS]
"""

import sys
import time

from evenwords import even_word_counts, rgs_even
from meta import Run


def main():
    run = Run()
    W = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    rgs_cache = {k: rgs_even(k) for k in range(2, 13, 2)}
    out = {}
    timing = {}
    sym_check = {}
    for v in range(2, 8):
        for k in range(2, 13, 2):
            t = time.time()
            big = v * (v - 1) // 2 >= 6 and k >= 8
            res = even_word_counts(v, k, W if big else 1, rgs_cache[k], sym=2)
            timing["%d,%d" % (v, k)] = round(time.time() - t, 2)
            out["%d,%d" % (v, k)] = [[list(p), i, tt, c] for (p, i, tt), c in sorted(res.items())]
            msg = ""
            if v <= 6 and k <= 10:
                res1 = even_word_counts(v, k, W if big else 1, rgs_cache[k], sym=1)
                sym_check["%d,%d" % (v, k)] = res1 == res
                msg = "sym1==sym2: %s" % (res1 == res)
            print(v, k, "words", sum(res.values()), "time %.1fs" % timing["%d,%d" % (v, k)], msg, flush=True)
    run.write("evenword_counts.json", {
        "method": "EVENWORDS (evenwords.py): direct enumeration over letters; T by T_MATCH",
        "row_format": "[profile, is_identity, is_T, count] over all even-multiplicity words on [v] of length k",
        "symmetry": "sym=2 for all cells; sym=1 recomputation compared where listed",
        "sym1_equals_sym2": sym_check,
        "timings_seconds": timing,
        "by_vk": out,
    })
    print("sym checks all equal:", all(sym_check.values()))


if __name__ == "__main__":
    main()
