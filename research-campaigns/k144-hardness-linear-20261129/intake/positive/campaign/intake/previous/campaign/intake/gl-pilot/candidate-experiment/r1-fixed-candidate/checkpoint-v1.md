# R1 checkpoint v1 — 2026-11-14 20:10 UTC

F1 is frozen in candidate_v1.py/proof-v1.md and freeze-v1.sha256. It is rejected
as an F sampler in every polynomial even regime m>=max(2d+6,2d²): cyclic adjacent
equality occurs surely, versus at most2m/|S_d| in the uniform bridge. The exact
expected-time recipe and strict capped variant preserve identity. No computation
has yet run; R1-V1 is queued behind coordinator's active reservation.

The coordinator independently developed the same return-moment inequality;
this agreement is correlated reasoning, not independent statistical evidence.

The one follow-up F2 is implemented as candidate_v2.py. New ingredient: an exact
succinct two-factor conditional sampler, then conjugate its adjacent update by
deterministic Hurwitz transport to arbitrary chosen positions. Cases are product
I (uniform equal pair), rank-one product (two equal-size wings totaling2^d-4
pairs), and rank-two product (<=9 explicitly enumerable candidates). Exact
classification and reversibility proof are being written before numerical use.

F2 initializes with F1 and performs T=d²m² steps of a fully lazy specified
kernel. Identity and stationarity are separate from convergence. No grounding
in LPN/sympLPN or established security result is available. A sufficient concrete
gap bound will be isolated without treating a sampler-security restatement as
an assumption-to-security reduction. First small checks: GL2,m4 and GL3,m3
complete transition reversibility/connectivity, all GL3 pair fibers, and modest
three-seed diagnostics against exact GL2/GL3 bridge controls.

No new recipe beyond F2 will be introduced. All author artifacts remain in this
role directory. No shared state edits, commits, packages, or permission requests.
