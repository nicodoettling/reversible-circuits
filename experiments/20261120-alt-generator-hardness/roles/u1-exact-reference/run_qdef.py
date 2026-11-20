"""Definitional Q-process checks (Method QDEF) for small (N,m), in parallel.

|Omega(N,m)| supplied by CHAR (validated in E1).  Writes qdef_checks.json.
Usage: python3 -B run_qdef.py [WORKERS]
"""

import multiprocessing as mp
import sys
import time

from meta import Run
from omega_char import omega_char_table
from qprocess import q_definitional

CASES = [(2, 2), (2, 4), (2, 6), (3, 2), (3, 4), (3, 6), (3, 8), (3, 10), (3, 12),
         (4, 2), (4, 4), (4, 6), (4, 8), (4, 10), (5, 2), (5, 4), (5, 6), (5, 8),
         (6, 4), (6, 6), (6, 8), (7, 4), (7, 6), (8, 4), (8, 6), (9, 4), (10, 4), (12, 4)]


def job(nm):
    n, m = nm
    t = time.time()
    om = omega_char_table(n, [m])[m]
    r = q_definitional(n, m, om)
    r["seconds"] = round(time.time() - t, 2)
    return r


def main():
    run = Run()
    W = int(sys.argv[1]) if len(sys.argv) > 1 else len(CASES)
    ctx = mp.get_context("fork")
    with ctx.Pool(W) as pool:
        res = pool.map(job, CASES, chunksize=1)
    for r in res:
        print(r["N"], r["m"], "Q(Omega^c)=%s TV=%s formula_ok=%s %.1fs" % (
            r["Q_Omega_complement"], float(r["TV_U_Q"]), r["c_formula_matches_definition"], r["seconds"]), flush=True)
    run.write("qdef_checks.json", {
        "method": "QDEF (qprocess.py): Q built from (matching, tuple) outcomes; |Omega| from CHAR",
        "cases": res,
    })


if __name__ == "__main__":
    main()
