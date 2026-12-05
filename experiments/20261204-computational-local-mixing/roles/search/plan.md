# Search-assumption structural audit

Date: 2026-12-04. Starting commit: b96b214f636af3e865bf3eb3bbf44859205d1a13.

Objective: test whether bounded local-history inversion H is a natural compact
computational assumption and isolate structural inversion algorithms. The target
law is uniform palindrome seeds followed by T=m^2 exact half-lazy heat-bath
steps, m=2n^2, over distinct positive-control NCT gates, rightmost-first
composition. Feasible block lengths are {2,3,4,5}; positions are nonwrapping.
The attacker receives the full gate list and may recover any valid history.

Questions: dependence on the exact certificate budget; polynomial symbolic
normalization routes; what literal point-transposition implementations do and
do not transfer from the S_N setting. No new sampler implementation is planned.
Claims will distinguish semantic recognition, synthesis, and accepted local
history recovery. This user-requested crypto audit overrides the older
mixing-only scope of GOAL_SPEC.md.

Expected failures: false attack from knowledge that a word is identity; treating
exponential truth tables as compact algorithms; mistaking a route longer than T
for a break; conflating finite-support semantic synthesis with a legal NCT
history. Deliverables: checkpoint and report; any finite check will retain its
script and machine-readable output.
