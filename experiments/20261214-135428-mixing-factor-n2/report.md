# Further factor-N-squared search

**Verdict: inconclusive for the requested threshold improvement; keep the fixed-word coupling lead.** The 40-minute research window began at 13:54 UTC and ended at 14:34 UTC on 2026-12-14. No additional factor-N-squared improvement was proved. The audited dense sufficient scale remains `C N^5 log N`; the previous factor-N improvement is in `../20261214-133155-mixing-frontier-push/`.

The user subsequently authorized a focused continuation on fixed-word coupling. That continuation is recorded separately in `../20261214-143553-fixed-word-coupling/`.

## Checked results

- **Proved finite obstruction:** same-window, one-step coupling in unweighted prefix Hamming distance cannot contract for the original lazy K345 chain in the S8, length-14 example in `check.py`. Its expected drift is at least `45557/7165620 > 0`, under every coupling of the selected conditional window draws. This does not refute fast mixing or other couplings. Exact marginal calculations also cover N=3 through 7 and block lengths 2 through 5.
- **Exact finite verification:** all 450 qualifying minimal triple replacements in S6 preserve product and have fibers of size 6 or 9. These support the worker's prefix-projection argument, but do not alone prove its general statement.
- **Empirical exact-arithmetic lead:** the seven-class distance-two quotient under a fixed reference gate has maximum mean absorption time divided by N^3 about 0.2145 at N=6 and 0.1896 at N=100. Each listed mean solves the finite absorbing-chain system exactly. An asymptotic proof and arbitrary-word extension were not completed in this run.
- **Unresolved:** a nonlocal pair-recoloring chain admits a stationary local implementation; its polynomial gap remains unproved. A Kac-style coordinate-projection induction additionally requires all-endpoint correlation and base-case control.
- **Unresolved:** small bad-set mass, fast projections, or endpoint smoothing alone provide no full-chain Poincare bound. A local escape/mean-lift inequality is still needed.

## Worker findings retained

The new-coupling worker identified a representation-independent two-step limit: for q=(12)(34), any random-map representation of two uniform transpositions satisfies `Pr(F(q)=e | F(e)=e) <= 2/d`, where d=N choose 2. This only bounds a single two-step coalescence event. It is not a lower bound for all possible comparison methods.

The alternative-methods worker supplied analytic prefix and window projection arguments under the existing pointwise heat-kernel input. A window of length ell with a complementary buffer of at least C N log N has a proposed projection gap at least `c/(m N^2 ell^3)`. These arguments are retained as internally audited leads, not promoted manuscript theorems here. Fast projections cannot imply a full gap alone: a Boolean chain that almost always flips pairs and only exponentially rarely flips one bit has fast proper-coordinate projections but a slow full-parity observable.

The block-comparison worker supplied the exact interval recoloring formula `a W a -> b [(ba) W (ab)] b` and a marked-deletion law biased by the number of equal gate pairs. A down-up operator identity and its spectral bound remain missing. The worker's catalyst paths address qualitative connectivity only; no congestion bound follows from a common normal form.

## Scope and reproducibility

Target, convention, kernels, and commands are in `plan.md`. `results.jsonl` and `fixed-gate-results.jsonl` contain deterministic raw results; no random seeds apply. Python 3.14.4, standard library only, starting commit `4e17869e6d1be3dcad2eec4a6f9e53e19f75491b`. No sampler implementation was changed. No claim about asymptotic mixing is inferred from these finite computations.

| candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict |
|---|---|---|---|---|---|
| Original K345, prefix path coupling | global fixed-length uniform | yes, unchanged kernel | existing property | exact conditional marginal obstruction at S8,m14 | reject this metric/method |
| Conditional instruction coupling | auxiliary coupling for a fixed prescribed word | reference path prescribed | not a standalone sampler | exact seven-class absorption system | keep |
| Nonlocal interval recoloring | global fixed-length uniform | algebraic product identity | square recoloring can change support | full finite kernel audit pending | keep as unresolved comparison |

No shared theorem, manuscript, or handoff was changed by this second run. Earlier dirty files belong to the preceding successful run or pre-existing work.
