# Completed reservations as of 17:45 UTC

One mathematical job is permitted at a time through the pinned helper/run named in evidence/bounded-smoke.json. No bytecode caches. Command limits below are wall seconds and per-process address-space GiB.

| Reservation | Job | Estimate | Observed |
| --- | --- | --- | --- |
| smoke-01 | /usr/bin/true | 8s, 0.125 GiB, inert | exit 0 |
| REF-01 | r3-reference/reference.py | ≤4^6 words per case, every input up to 16, 60s/0.25 GiB | exit 0, r3-reference/ref-01-results.json |
| STAR-01 | r1-star/check_star_v1.py --output .../star-raw-v1.json | group ≤128 states, permutations on ≤16 points, ≤6^5 literal words per case, 60s/1 GiB | exit 0 |
| R2-01 | r2-triangular/check_v1.py --source-commit ce9ddd8843a50d89b562c7d3742af120f74247f4 --out .../results-v1.json | ≤6,561 words in a case, ≤2048 assignments per switch fixture, 90s/1 GiB | exit 0 |

Role reports bind full commands, outputs and source digests. The coordinator will reproduce decisive runs against the committed versions.
