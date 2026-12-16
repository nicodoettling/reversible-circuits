# length-refresh

- Created UTC: 2026-12-16T13:04:39.096993+00:00
- Objective: Prove and check sparse fixed-length and bounded mean-length refresh moves, their costs, and the obstruction at balance.
- Target distribution: Uniform on ordered transposition identity words conditional on length. Also maximum entropy at prescribed mean on a bounded interval of even lengths. Products act rightmost first.

Use the parent reversible jump's tree decoder with exact tables through
six gates per component. Test that the entire word has a short padded
description with multiplicity one, including exceptional words, and
that a global random index gives a constant refresh probability in the
sparse regime. Preserve failures beyond it. Derive a two-sided estimate
for the transition between small components and a large component.

For a prescribed mean, sample a bounded maximum-entropy length law using
exact scalar counts and bisection with an independent random threshold.
Check the full finite bridge distribution and quantify possible
concentration near both ends. Test the cost of the missing middle after
averaging over lengths. Never infer mixing merely from small examples.
Kernels use half holds, uniform nonwrapping adjacent pair proposals and
a quarter refresh, including failed sparse proposals as holds. Exact
input model, parameters, commands and seeds in run_manifest.md.

Reference checks include S3 and S4 at length four, S4 at length six,
boundaries, nontrivial padding and the first missing sparse sizes. Risks
include code collisions, poor large-support bounds, large intermediate
length masses and numerical bias when selecting a length.

Extension from observed small acceptance rates. Compare with the
original six-gate policy, now also using exact connected codes through
L=ceil(log2(N+1)) labels and exact full-support codes through L^2.
Test rejected disconnected full-support words explicitly. Use minimum
length at least two whenever the requested mean is at least two.

Also check the uncapped Gibbs law with a finite mixture of geometric
distributions. Verify moment extrapolation and the algebraic coin
equation. Watch for very long outputs that carry the mean. These
tests use small degrees only.

Measure the cost of a single fixed-length jump attempt separately from
table construction, including rejected indices. Use fresh processes
for each (N,m,seed), 500 attempts and the three replay seeds for
(20,10), (40,20), (100,48) and (60,60). Test the unbounded branch's
dispatch at short lengths 0, 2 and 4 explicitly. No inference about
asymptotic complexity from timings.
