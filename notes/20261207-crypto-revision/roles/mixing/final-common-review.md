# Review of shared front matter and normalization

Reviewed main.tex, introduction.tex, problem_formulation.tex, implications.tex,
and next_steps.tex against the sampler, conductance, rare-cap, growing-window,
and dense-mixing statements. No manuscript file was edited.

## Required corrections

1. **Kernel normalization at length four.** The initially proposed fixed
   probability 1/6 for each of lengths 3,4,5, with invalid lengths held, gives
   whole-word refresh weight 1/6 at m=4. The retained refreshed-square section
   instead asserts weight 1/4, gap >=1/4, and TV <=(3/4)^t. The coordinator has
   chosen the consistent correction: half hold, then uniform choice among
   feasible lengths R_m={r in {3,4,5}:r<=m}; use identity kernel when R_m is
   empty. This preserves the m=4 result and every dense comparison.
2. **Direct-sampling frontier.** The sentence in next_steps saying that
   extension beyond schedule 2N^3 is open is too broad. S-DENSE already records
   a density-parameterized extension, and other accepted short/sparse/connected
   samplers also exist. Use the separate additional_sampling_regimes proposal
   and retain only the unresolved arbitrary-accuracy/all-length questions.
3. **Stationarity in the introduction.** Replace `any stationary chain changing
   a bounded number of gates` with `any uniform-stationary chain changing a
   bounded number of gates`. This is the exact quantifier in the bottleneck
   theorem. An arbitrary stationary target need not be uniform.

## Compatible claims

- The direct rank theorem applies to every feasible endpoint at length 2N^3,
  not only identity, so the abstract's exact-endpoint wording is accurate.
- Both pair definitions use half laziness and uniform adjacent-bond scan.
- For m>=5, feasible-length selection gives triple probability 1/6. Since each
  triple conditional variance dominates each contained pair variance, the
  sum of triple variances dominates half the sum of pair variances. Thus
  E_K345 >=(m-1)/(6(m-2)) E_pair >=E_pair/6, exactly as used in the dense proof.
- The rare-cap summary correctly asserts worst-case slowdown and does not
  extend the balanced theorem's almost-every-global-start claim.
- The ideal growing-window theorem counts completed conditionals and does
  not supply a polynomial implementation of those draws.
- The initial word model, rightmost-first convention, feasibility criterion,
  and degree-versus-wire distinction are compatible with all reviewed sections.
- The history/iO separation in implications and next_steps is appropriately
  scoped: no compact security consequence is inferred from explicit sampling.

## Minor precision improvements

- In the spectral explanation `gap=1-lambda_2`, require at least two states;
  singleton spaces have no second eigenvalue. The variational definition alone
  is otherwise usable with an explicit convention for the empty infimum.
- The introduction's `old-label factors` is informal before the formal rank
  definition. `factors avoiding the largest label` is immediately clear.
- A pure Hurwitz walk fails as a universal global sampler when multiple orbits
  are present; trivial singleton cases are exceptions. The nearby context
  largely conveys this, but `need not sample ... from every start` is precise.

All relevant formulas were checked directly. No new experiments or independent
full proof certification were performed.
