# Bounded rewrite-history formalization and attack pass

Started: 2026-12-04 12:50:32 UTC. The user authorized at least twenty minutes
of resources to formalize and try to break the local-rewrite assumption.
The minimum substantive audit window ends at 13:10:32 UTC; documentation and
map maintenance after that window are separate. No idle time is counted as
attack work. This is not a continuation of the noisy-encoder attack pass.

Starting commit: `374412dfd1ede8920b5275d210316f06997bbc91`. The preceding
local-rewrite scope notes and map changes are already uncommitted; preserve
them. Current user authorization selects this compact-circuit hardness task
over the older mixing-run scope in GOAL_SPEC.md.

## Frozen candidate

For n>=4 use every distinct NOT, CNOT and Toffoli instruction once, with
unordered Toffoli controls, d=(n^3-n^2+2n)/2. Products act rightmost first.
Let m=2n^2, h=m/2 and T=m^2. Choose h iid uniform gates and form the literal
palindrome B=C C^-1. Apply T steps of the exact half-lazy same-product
nonwrapping heat bath with lengths uniformly selected from feasible
{2,3,4,5}. Each chosen block is replaced uniformly over its complete fiber.

Clean target: D_n=Uniform(palindromes)K^T. Given the complete gate list W,
find any palindrome and at most T legal local updates ending at W.

Noisy target: choose exactly t=floor(m/16) positions uniformly, replace those
gates iid uniformly, and publish Y. Find any palindrome and at most T legal
updates ending at W' with gate-Hamming distance d_H(W',Y)<=t. Actual changes
may be fewer than t. The full descriptions are public, not I/O oracles.

These are frozen experimental candidates, not secure parameter recommendations.
Auxiliary parameter sweeps remain labeled as such. The conjectured requirement
would be negligible success for every classical PPT adversary, with runtime
polynomial in n (not in the 2^n permutation domain).

## Work ownership and attacks

* Coordinator: formal sampler-map/one-way-function equivalence, independent
  validation, analytic attacks, synthesis and claim ledger.
* `roles/theory`: quantified formulation, trace/commutation attacks and
  small-parameter boundaries.
* `roles/routing`: exact full-kernel MITM sampler and clean certificate-producing
  cancellation, commutation and local-search attacks.
* `roles/noise`: hard-budget noisy attacks, direct palindrome repair and
  endpoint-assisted correction followed by certificate recovery.

Workers own only their directories and produce plan, halfway checkpoint and
final report. The root audits final artifacts and reruns the smallest decisive
checks. No commits, pushes, package installation or machine changes during
this pass. Deterministic/algebraic claims are kept separate from finite
measurements, conditional deductions, conjectures and unresolved cases.

## Validation and rejection criteria

Check small NCT alphabets, m=0,2,4,6, noncommuting products and exact fibers.
The compact model permits odd identity relations; odd m is excluded here
only by the chosen palindrome source. A break must return a verifier-accepted
certificate within T, not merely recognize identity, recover a function,
reduce gate count, or recover the original random history.

Record exact commands, timings, Python/dependency versions, multiple random
seeds, all attempted cases including failures and stopped jobs, raw records,
and accepted path lengths. Full truth-table diagnostics are exponential in n
and cannot be presented as asymptotic polynomial-wire algorithms. No lack of
success in this bounded pass establishes security.
