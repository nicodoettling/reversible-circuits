# Reproduction manifest

- Start commit `c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b`, clean worktree.
- Goal start 2026-12-15 13:19:36 UTC. Experiment created at 13:20:54 UTC.
- One-hour ceiling. Single Codex session with no external reviewers.
- Python 3.14.4, standard library only. Fixed seeds 71, 991 and 1543 in
  the seeded checks. The interpolation generator adds the degree and
  the length parity to each seed. Exact enumerations are deterministic.
- Target and kernels are fixed in plan.md. No convergence estimates,
  burn-in, thinning or new sampler implementation.

From the repository root run

```sh
cd experiments/20261215-132054-lazy-bridge-mixing
python3 -B check_supply.py
python3 -B check_carry.py
python3 -B check_clock.py
python3 -B check_interpolation.py
```

Each script overwrites only its own compact JSON. Run them with
assertions enabled. The last two import local functions from the preceding
scripts.

| File | Tested parameters | Recorded evidence |
| --- | --- | --- |
| supply.json | Every ordered simple four-cycle at N=4 through 7, all length-four fibers at N=3 through 5, all simple graphs on five vertices with three-edge degree weights, insertion ranks for N=3,4, three seeds | 225,280 graph tests, 33,291 reverse-rank cases, a small conditional matrix with diagonal completion and 10,500 seeded supply paths. The matrix uses a toy two-slot donor and holds when unavailable. It checks the symmetrization algebra. |
| carry.json | Every output list, final gate and reverse coin vector at (N,k)=(3,5),(4,4),(5,3), quadratic forms through N=9, additional seeded passages at N=4,8,12 | 227,744 exact reversals. Good lists include 0/1,000 for (5,3). The proof requires large k. The seeded lists use a half-uniform branch and are illustrative. |
| clock.json | All instruction and deck pairs through N=5, free sets through N=6, all six S3 products with 59,049 joint instruction tuples each, seeded N=3 through 7 | 121,176 exact comparisons including 14,256 double edits. Also 4,754 seeded links with all connector lengths 0 to 4, including a nine-index shift. Initial and final point-probability bounds use the two fixed square slots. |
| interpolation.json | S3 and S4, identity, other even and odd products, three seeds, anchor lengths 3N and physical lengths 6N+6 or 6N+7 | 18 complete interpolations from accepted core encodings to one another, 1,018 comparisons, 554,022 nontrivial physical changes, 38,825 local pair steps inside splices. The independent square preparation is checked separately. Short anchor lengths exercise the algebra without imposing the asymptotic threshold. |

The full proof is in the new manuscript section. Build the tracked PDFs
from the repository root with

```sh
make -C papers/transposition_identity_samplers identity_transposition_samplers.pdf
```

The [integration receipt](../../notes/project-map/integration-2026-12-15-lazy-clock.md)
records the documentary checks and retained drift. [Changed files](changed-files.md)
lists the full worktree delta. No packages, commits or pushes.
