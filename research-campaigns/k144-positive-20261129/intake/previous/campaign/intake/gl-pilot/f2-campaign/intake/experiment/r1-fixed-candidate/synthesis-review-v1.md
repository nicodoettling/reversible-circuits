# R1 synthesis review v1

Reviewed research-campaigns/computational-candidates-20261114/report.md at SHA256
`d0bf9e62fb82b66df897afa6f4b1c898360cfc39a265df1aee172df44f93148e`.
Scope: F1/F2 statements, schedule, bounds, implementation and limitations.
This is the author's consistency review, not independent proof certification.
I also read r2's completed f2-cross-review-v1.md. No computation was run and
no files outside this role directory were edited.

**Disposition: no blocking mathematical, schedule, resource-bound or scope
discrepancy found.** The synthesis correctly retains F1's rejection throughout
its nontrivial admitted polynomial regime, F2's exact functionality and uniform
stationarity, and unresolved convergence/security. T=d²m², the rank0/1/2
primitive, conditional GAP-F2 bound and strict coupling bound match the frozen
author proof/code. It correctly distinguishes the below-threshold exact tiny
kernels from instances of the admitted growing-length claim. The adverse seed
and subsequent limited replication remain visible without a security inference.

One minor implementation-description correction is recommended. The sentence
"Strict mode caps each rejection at d^2 tries and returns a valid current word
on exhaustion" conflates two cases. During F1 initialization, a cap exhaustion
returns the fixed valid doubled-symbol word; F2 then proceeds with its scheduled
kernel steps. During a later F2 step, a cap exhaustion stops and returns the
previous valid current word. Suggested replacement:

> Strict mode caps each rejection at d² tries. Initialization exhaustion uses
> F1's fixed valid doubled-symbol fallback; exhaustion during a later F2 update
> returns the current valid word. Both preserve identity and length.

This clarification changes neither the published delta2 bound nor any verdict.
The same distinction already appears in the frozen implementations.

Two optional wording refinements avoid overreading but are not substantive
errors in the present surrounding context:

- Replace "T=d²m² independent steps" by "T=d²m² Markov steps using fresh
  independent randomness"; successive states are not independent.
- Qualify "For m0,2 use the exact trivial bridge controls" with "in uncapped
  mode". Strict m2 may take F1's nonuniform fallback, while its approximation
  guarantee is already stated elsewhere. m0 remains exact in both modes.

No additional experiments, new recipe, stronger security wording or changes
to the frozen proofs are needed for this synthesis review. Keep GAP-F2 visibly
unproved and retain the separation of stationarity from convergence.
