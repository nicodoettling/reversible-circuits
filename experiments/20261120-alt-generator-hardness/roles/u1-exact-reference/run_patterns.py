"""Run the canonical-pattern enumerator (Method PAT) for even m <= MMAX.

Writes pattern_counts.json: for each m, a list of
[profile, v, d, is_identity, is_T, number_of_canonical_words].
Usage: python3 -B run_patterns.py [MMAX] [WORKERS]
"""

import sys
import time

from meta import Run
from patterns import decode_profile, pattern_counts


def main():
    run = Run()
    MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    W = int(sys.argv[2]) if len(sys.argv) > 2 else 120
    out = {}
    timing = {}
    for m in range(2, MMAX + 1, 2):
        t = time.time()
        if m <= 8:
            pc = pattern_counts(m, 1)
        else:
            pc = pattern_counts(m, W, depth=4 if m == 10 else 6)
        timing[m] = round(time.time() - t, 2)
        rows = []
        for (pcode, v, d, is_id, is_T), c in sorted(pc.items()):
            rows.append([list(decode_profile(pcode, m)), v, d, is_id, is_T, c])
        out[str(m)] = {"n_canonical_words": sum(pc.values()), "rows": rows}
        print("m=%d canonical even words %d keys %d time %.1fs" % (m, sum(pc.values()), len(pc), timing[m]), flush=True)
    run.write("pattern_counts.json", {
        "method": "PAT (patterns.py): canonical even-multiplicity words, weight (N)_v/2^d",
        "row_format": "[profile, v, d, is_identity, is_T, count]",
        "timings_seconds": timing,
        "by_m": out,
    })


if __name__ == "__main__":
    main()
