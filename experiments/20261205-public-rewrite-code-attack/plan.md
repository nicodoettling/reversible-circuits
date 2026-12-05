# Hardness audit of the public local-rewrite code

Date: 2026-12-05, Europe/Berlin. Starting commit
`b96b214f636af3e865bf3eb3bbf44859205d1a13`.
User explicitly requests attacking the new computational assumption. Preserve
the 83 existing dirty/untracked files from the preceding research turns.

Freeze the exact candidate of
`experiments/20261204-computational-local-mixing/report.md`: distinct positive
NCT alphabet, rightmost-first semantics, n>=4, h=n^2, m=2h, T=m^2,
t=floor(m/16). Public R has T half-lazy steps, uniform feasible nonwrapping
windows of length {2,3,4,5}, and independent public b-bit cyclic offsets in
lexicographically ordered complete same-product fibers, with
b=n+ceil(log2 T)+ceil(log2(d^5))+40. Source is a uniform literal palindrome;
exactly t marked gate coordinates receive uniform replacement symbols, which
may coincide. Null is an independent iid gate word with the same R law.
Target is this explicit pair of joint laws, not global identity uniformity.

Roles and owned directories:

- theory: asymptotic syntax/semantic attacks, rare short relations and explicit
  unresolved nonstationarity obligations;
- empirical: exact finite public-program instances, independent training and
  heldout data, syntax and semantic distinguishers;
- decoder: any-near-codeword recovery using public inversion and fault repair.

Coordinator independently checks claims and decisive instances, derives exact
null diagnostics, preserves negative results, and integrates a claim ledger.
Workers write a checkpoint and final report, and edit only their role directory.
No package installation, Git mutation, or change to the frozen ensemble.

Main failure modes: sampler bias or alphabet change; thresholds tuned on test
data; finite full-table computations presented as polynomial-wire attacks;
constant-t repair mistaken for growing-t inversion; iid-window rarity applied
without proof to the nonstationary planted chain; stale noise/code source.

Computations use recorded fixed seeds and Python/library versions. Prefer
roughly 15 minutes independent work followed by audit; stop earlier for a
decisive structural attack. This is a bounded research pass, not an instruction
to keep running until the assumption is proved or refuted. No goal token budget
or remote publication is requested.
