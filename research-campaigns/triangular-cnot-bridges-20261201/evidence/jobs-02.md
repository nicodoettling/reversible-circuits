# Further serial job receipts through 18:00 UTC

Every command used the same verified pinned bounded helper, absolute sealed run, and /usr/bin/python3 -B interpreter as in evidence/bounded-smoke.json. Role-relative paths are under the experiment root. All exited 0; none overlapped. Each raw file records complete exact diagnostics.

| Reservation | Python command after the helper | Limits and pre-run bound | Raw |
| --- | --- | --- | --- |
| REF-02 | r3-reference/check_dense_v1.py | 60s / 0.25 GiB. Three 256-word, 32-target fixtures; every n=3 input at L=6. | r3-reference/ref-02-results.json |
| SPARSE-01 | r1-star/check_sparse_v1.py --output (role)/sparse-raw-v1.json | 90s / 1 GiB. ≤5^6 literal words per case, 36 cases and one ≤7000-output switch. | r1-star/sparse-raw-v1.json |
| R2-02 | r2-triangular/check_reduction_v1.py --source-commit ce9ddd8843a50d89b562c7d3742af120f74247f4 --out (role)/reduction-results-v1.json | 90s / 1 GiB. Six exact-cover fixtures, ≤1024 duals and 84 triples. | r2-triangular/reduction-results-v1.json |
| REF-03 | r3-reference/check_exact_v1.py | 60s / 0.25 GiB. n=3 four/six-slot mixture and all 384 suffix probes, one L=4096 predetermined trace. | r3-reference/ref-03-results.json |
| COORD-01 | coordinator/check_coordinator_v1.py (role)/coordinator-raw-v1.json | 90s / 0.5 GiB. Group size ≤1024, ≤4^6 or 6^4 words per case, ≤32-point actions, three seeds. | coordinator/coordinator-raw-v1.json |

COORD-01 raw SHA-256 28c3532cc06e33c220d3e17624ffd9d75f70af9541331ef4ddedd32b0edf9f25; source af1e1482fd308c1bbd01843609d1c794d96057ad07e0168ee8f41a0efa1b6f8c. The raw stores command line, Python, actual base commit and source digests. For R2-02 the --source-commit is the planned base; source hashes and the next campaign commit fix the actual artifacts.
