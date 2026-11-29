# Post-blind exposure and differential test, version 2

The statement-only and independent-proof records are immutable. After coordinator permission, first read the coordinator's three frozen files at approximately 11:35 UTC, before the author theorem proof was supplied. The independent raw output was read in the same batch.

| File | SHA-256 |
| --- | --- |
| coordinator/column-freeze-v1.md | cdb64dccf322b3ad274246b63caaffdb4942e82055bb1532858cb30e667987c1 |
| coordinator/column_decision_v1.py | 4b3925e768885040477da4b7c31244e4b7ff7f6cae418139462679ed9da7a2ba |
| coordinator/sampler_v1.py | c3e3dbd155a05d99962e7b36f09a8a8cecd810e7fea4f956f60e653c9c9a5eb2 |
| r3-independent/mixed_reference_v1.py | 5e49c4760b3ae994ed38dd1000883d6f7b501f42b1a4f624a4abb305b423d4f1 |
| r3-independent/mixed-reference-raw-v1.json | 372e3375b778b1a34e4c002bd51a59b8b6b01b9d60f5350a97e0ae6a2e26dc6e |

The blind reference returned 1,0,4,0,34 identity words at lengths 0…4 on each of s=15,16,31, with the other 302 words witnessed nonidentities per parameter. The target conditional on that four-symbol subslice is uniform on the 34 listed literal words at m=4. Raw output covers 3375+343 exhaustive surrogate tuples, all 5 selected faithful tuples at each s and every single-bit maximum-rank corruption. The independent role costs no extra mathematical runs except those reserved by coordinator.

New test plan compares production identity(s,w) with all blind classifications. Exercise the production SAT encoding directly on pinned two-G trajectories at s=15, including a fixed point of XYXY and a moved point, with requested fixed-image results independently established by the 16-point cube. Test direct DP on all two-variable CNFs drawn from the eight nonempty non-tautological clauses and cyclic no-unit cases in higher dimension, independently check by brute truth assignments. Feed the production sampler success, delayed success, and all-out-of-range fallback random tapes. The raw directed tape test does not estimate the probability of that tape.
