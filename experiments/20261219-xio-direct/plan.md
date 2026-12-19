# Direct fork: remove the evasive premise

Started 2026-12-19, base 1172f728be6dc00b0588a6f7540a22a2a9962d60.
The fork's committed November task is historical. The user's December
mandate and exclusions in the original checkout's GOAL_SPEC.md govern
this investigation. No separate campaign or timed restart.

## Question

For N=2^n, any fixed polynomial size bound s(n), any pair of equivalent
lists of up to s(n) positive NOT, CNOT and two-control Toffoli symbols
(distinct wires, unordered controls, rightmost acts first), compile either
description to a word of the same public length Theta(N^(1-epsilon)),
epsilon a positive constant, on the same wires. Count printed labels,
all gates and padding. No external setup. Generation time poly(N,s).
All tapes must yield the correct permutation everywhere. For nonuniform
poly(N) tests given both input descriptions, poly(N) fresh full words
and all public data, require negligible-in-N gap uniformly over pairs.
This is comparison B, NOT uniformity in a fiber. Count only asymptotic
claims; check finite conventions for small n.

Unconditional or established independent falsifiable pairing-free
premises only. No evasive or decomposed LWE, evasive IPFE, close
variants, imported dependencies on them, or iO assumptions. Positive
construction and security proofs only. No analysis of concrete hardness.

## Starting evidence and plan

Prior uncommitted campaign/xio-pairing-free-20261219, same base, at
`/home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-pairing-free-20261219/worktree/experiments/20261219-xio-pairing-free`.
From that directory: `sha256sum -c freeze-v2.sha256` returned 15 OK.
This confirms identity, not validity. The prior theorem's D12 step and
the uniform alternative both use excluded premises. Do not inherit them.

1. Reconstruct the sufficient scalar task from P11, D12, D16 and D17.
   Seek direct issuance with a compact joint law. A failed step is a
   research checkpoint, not a new assumption.
2. Seek an alternative with no noisy joint reader. Preserve local evaluation
   by a small number of lookups and shallow formulas; check the cost after
   expansion, not only raw transcript size.
3. For each proposal track correctness, size, complete joint comparisons
   and lost factors, including other rows and fresh calls. Record the first
   unproved step. Verify critical previous results before composition.
4. Save reproducible finite checks where useful. They do not prove security.
   Use report.md for the current verdict, with supporting notes and scripts.
   No auto-resume, commit, push or edits outside this experiment.
