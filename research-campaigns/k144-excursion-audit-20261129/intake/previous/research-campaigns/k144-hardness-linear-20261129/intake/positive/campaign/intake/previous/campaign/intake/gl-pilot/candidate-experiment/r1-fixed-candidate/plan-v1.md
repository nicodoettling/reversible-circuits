# R1 plan v1

UTC start: 2026-11-14 19:58; campaign cap checked, hard deadline 21:26:34.
Owner: r1-fixed-candidate. Target is F on the fixed all-transvection library
S_d of GL_d(F_2), products rightmost-first, classical uniform PPT distinguishers
with public d,m and q independent samples, no trapdoor or auxiliary ideal sampler.

Candidate F1: iid prefix plus a rank-lowering inverse completion, doubled-gate
padding to reserve r=2d+6, independent uniform global GL conjugation and uniform
cyclic rotation. Admit m=0,2 and even m>=r. d=2 odd m is infeasible; d>=3 odd
m>=3 is feasible but unsupported by F1. m=1 is always infeasible.

Freeze an executable rejected candidate and full proof. The adjacent-repeat
attack will be bounded against the exact bridge by even-return log-convexity,
without endpoint mixing. Exact tiny references will use group DP only in the
checker; never insert that primitive into Sample. Statistical experiments
cannot establish computational security.

One possible follow-up F2, after F1 rejection: conjugated nonlocal exact
pair-conditional resampling, including identity-pair refresh. The new ingredient
is an explicit succinct exact conditional sampler with at most nine cases at
rank two, not additional iterations of the F1 postprocessing. State a full
kernel, preserve stationarity separately from forgetting, and isolate any
remaining mixing/security assumption. Do not claim a reduction to LPN.

Outputs: immutable candidate/proof/report versions, implementation, exact and
seeded raw output, checkpoint versions, complete final report. All publications
use temp+rename. No edits outside this role directory. No math job before a
named coordinator reservation. Proposed first job will enumerate GL2/GL3 only,
<=168 group states, <1GiB, <=60 seconds, detailed output in a unique JSON file.

Applicable workflows read: project sampler skill and experiment reference;
mathematical-proof-audit skill, audit protocol and probability regressions.
Common model and audit reconciliation/regression registry read. Coordinator
alone integrates/commits, and holds candidate proofs from r3 until blind freeze.
