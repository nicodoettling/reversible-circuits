# Checkpoint, 2026-12-15 12:32 UTC

The existing capped-component trap cannot be extended to any superlinear sequence with the old cap K≈N/sqrt(m). A stronger theorem now proves polynomial conditional escape whenever m-2K>(4+sqrt(2))N. This excludes every fixed-fraction cap K<=(1/2-epsilon)m at superlinear length. No new slow-mixing band is claimed.

New analytic ingredients: the positive DYZ recurrence gives a bounded-support moment representation for connected counts, hence a safe-square lower bound at four gates per vertex; the t² term gives a weighted fragmenting-square upper bound. Refreshing a safe square from any good donor to an edge crossing any two support components gives a positive weighted drift. Internal flows cancel by reversibility, leaving a polynomial boundary-flow lower bound.

The first direct-donor bound covered K<=m/(2sqrt(N)); a third-donor refinement covered K<=m/16. Combining the two yields the cleaner final theorem. The earlier inequalities are retained as exact diagnostics in check.py, not separate claimed frontier improvements.

Validation completed: independent character-sum counts through v=17 and half-length 24; raw identity and capped counts at S3,m4 and S4,m4,6; twelve exact profile-flow checks for the final method, including isolates, a sparse target, and two-component cases; three complete 66-word fixed-profile fibers at N4/5/6,m12 with all adjacent square refreshes and reverses. The latter checks also validate triple domination by 1/12.

Internal audit: dense_preparation independently checked the full algebra, profile conditioning, reversals, flow cancellation, and constants; its report is in ../dense_alternatives/sparse-cap-audit.md. Coordinator independently read the strongest proof and is checking the DYZ primary source. This remains correlated internal review, not external referee certification.

Remaining mathematical gap: caps with 2K within O(N) of m, other support cuts, and chronological/non-profile traps are not resolved. Finite boundary-layer measurements show saturation in the tested superlinear examples but are not used in the theorem.
