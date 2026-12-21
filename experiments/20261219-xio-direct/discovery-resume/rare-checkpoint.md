# Rare-row checkpoint

21 December 2026 at 146675c. [Q145 audit](q145-audit.md)
complete. [Q146](../rare-rows.md) changes the goal: each row
needs correlation over the whole bank, but it can be inverse
polynomial and all questions can be enumerated. The previous
codebook argument charges one index per bin. Instead store
one majority per group, with signs shared across all groups
and selected by conditional expectations at each question.
The unused high bits of good row names can include the
designated output bit so there is no need to assume an
initialized output. Target scale L log(n)/rho^2 rows.

For comparison a uniform convergence calculation should
permit reducing a hypothetical successful bank to O(J/rho^2)
sampled questions for a counting argument, **without** asking
for pairwise correlations to accuracy rho^2 on that sample.
The resulting limit would be for arbitrary independent rows,
not the short-source class. Need an additional signal before
claiming a fixed exponent gain under the promise.

**Closeout.** [Construction](rare-bank.md) and [count](rare-scale.md)
both give the stated order for arbitrary rows; [finite checks](
rare-bank-results.json) passed. This is a deterministic actual
bank per frame, but its guaranteed density is only of order
log(n)/(J rho^2). The missing factor to (146.1) is of order
J^lambda rho^2/log(n) for fixed lambda. Neither the construction
nor the count resolves the polynomial-source case.
