# Theory attack report

Date: 2026-12-04. **Verdict: refute the pair-only variant at the stated large
history budgets; leave the full `{2,3,4,5}` candidate unresolved.** The frozen
research candidate uses `n>=4`, uniform individual NCT instructions,
`m=2n^2`, `T=m^2`, and noisy budget `t=floor(m/16)`. Neither absence of a
general attack in this role nor finite failures support its security.

The complete formal statements and proofs are in [proof.md](proof.md).
The role began at about 12:51 UTC; root's pass began at 12:50:32 UTC. This
role contributes analytic work and short exact checks; it does not claim
that its script ran for twenty minutes. Root coordinates the overall
minimum duration and reports the main generator attack outcomes.

## Strongest result: pair-only rewrites admit efficient certificates

Every length-two NCT same-product fiber is one of: all doubled instructions;
the two orders of distinct commuting instructions; or a singleton ordered
pair of noncommuting instructions. The proof uses the changed output
coordinates and uniqueness of Boolean algebraic normal form. In particular,
substituting a gate into another gate's cross-control changes one positive
monomial into the XOR of two distinct nonzero monomials, excluding another
single NCT instruction with reversed target order.

Words modulo commuting adjacent swaps admit a terminating confluent
cancellation rule: delete equal gates whose intervening gates commute with
them. The self-contained proof checks disjoint deletion pairs and the only
shared-occurrence case `a U a V a`, whose two residual words commute to the
same trace. Hence greedy cancellation completely recognizes the identity
trace. Palindromes begin in this class, and all pair-only heat-bath updates
preserve it.

Every such word has a polynomial-time **fixed-length** route to a palindrome
in at most `h^2` moves, `h=m/2`. The final proof uses only two-gate moves:
after bringing a cancellable pair together, `(b,a,a)` becomes `(b,b,b)` by
refreshing its last pair. Designate the first two b's as the extracted pair
and the final b as the original residual gate. This moves a doubled pair
left, permitting its label to change. Extraction costs at most `h(h-1)`;
refreshing the resulting adjacent pairs to one common gate costs at most h.
The original seed and history are unnecessary.

Thus a clean any-witness hardness claim for the **pair-only** source is
refuted whenever `T>=h^2`. This applies at growing n and is not an empirical
extrapolation. It does not refute the frozen larger-window source.

The last pair-only routing correction was supplied by the coordinator and
independently checked symbolically here. The exact route checks below cover
the previous, also valid, length-two/three implementation; they are not
represented as computer validation of the stronger pair-only implementation.

## Why the full kernel remains different

Opposed CNOTs a,b satisfy `aba=bab` but do not commute. The palindrome
`abaaba` can become `bababa` in one legal length-three update. The result
computes identity yet has no trace-cancellable pair. This exact obstruction
embeds in every n>=2. A larger library of identity templates could repair
this example, so the example defeats an invariant argument, not all routing.

For iid uniform NCT gates, the exact noncommutation probability is
`rho=(1-1/n)(2p-p^2)`, where `p=(n-1)/(1+(n-1)+binom(n-1,2))`; asymptotically
it is `4/n`. Pairwise commutation of an entire random half-word is guaranteed
with probability at least `1-binom(h,2)rho`, useful only when
`h=o(sqrt(n))`. For the frozen h=n^2, the expected number of noncommuting
unordered pairs is asymptotic to `2n^3`. Neither pairwise sparsity nor a
local iid calculation controls the actual conditioned output after
`T=4n^4` updates.

## Noisy search and sampler-map formulation

Independently derived the exact `O(m^3)` noncrossing-matching dynamic program
for minimum Hamming distance to a freely cancellable identity word. Matching
unequal observed symbols costs one edit; equal symbols cost zero. A returned
word within t plus the bounded route is a valid **any-witness** answer.
Optimality is restricted to that language, not all identity words.

A uniform iid word lies within t of this language with probability at most
`Catalan(h) d^{-h} sum_{j<=t} binom(2h,j)(d-1)^j`. For the frozen schedules
this is `exp(-Omega(n^2 log n))`. This is a null-control bound, not a
hardness result for the planted source. The noise worker's stronger
near-half-corruption birthday exclusion was independently checked: its
hypergeometric bound, cross-parity collision second moment, parity completion,
and final Chernoff constants are consistent. It does not cover t=m/16.

The clean and noisy any-witness relations are polynomial-time equivalent on
valid outputs to inversion of a suitably encoded deterministic sampler map.
Each accepted local history can be encoded by fiber ranks and padded by
holds. When fewer than t coordinates differ, mark additional agreeing
coordinates and replace them by their observed values. Fixed rejection
slots must represent every supported choice; cap rejections with negligible
failure and distinctly tag aborts. These are formal equivalences and model
requirements, not a proof of one-wayness.

## Exact checks and reproducibility

Command:

    python3 -B experiments/20261204-rewrite-history-attack/roles/theory/check.py --output experiments/20261204-rewrite-history-attack/roles/theory/results.jsonl

Python 3.12.3, HEAD `374412dfd1ede8920b5275d210316f06997bbc91`, fixed seed
20261204. Final run completed in 4.71 seconds. Raw output and script hash
are in [results.jsonl](results.jsonl).

* Exhaustively verified the commutation criterion and exact probability for
  every ordered gate pair at n=2,3,4,5,6.
* Verified the opposed-CNOT trace obstruction exactly.
* Replayed 1080 complete length-two/three certificates on palindromes altered
  by commuting swaps, for n=2,3,4 and h=0,...,8; all lengths were at most h^2.
  These are controls, not exact-K samples.
* Checked exact nearest freely cancellable repair against brute force on all
  1365 binary-alphabet words of even length at most ten, replaying each
  resulting local certificate.
* Enumerated all local fibers for (n,r)=(2,2),(2,3),(2,4),(3,2),(3,3),(3,4),
  (4,2),(4,3). For n=4,r=3, the trace test fails with exact probability
  69/1568 when the old block is iid uniform and its new block is exactly
  uniform in its fiber. This is a declared local diagnostic law, not the
  marginal law of a window in the actual evolving planted chain.

Independent confluence check command:

    python3 -B experiments/20261204-rewrite-history-attack/roles/theory/confluence.py

[confluence-results.json](confluence-results.json) records 87,381 words over
the n=2 NCT alphabet at lengths 0,...,8. All deletion orders reach the same
reduced trace and greedy cancellation agrees. Runtime was 0.95 seconds;
the file records Python, commit and script hash. The abstract proof, not
this finite check, establishes completeness in general.

An initial route implementation used arbitrary greedy extraction when
reversing a palindrome; repeated labels exposed that ordering mismatch.
The preliminary output is retained as `startup-failed-results.jsonl`.
It was fixed before successful results were used. A subsequent simpler
common-gate endpoint replaced that reverse-extraction method.

## Claim ledger and limitations

| Claim | Status | Assumptions/evidence | Action |
|---|---|---|---|
| Pair-only NCT fibers have only cancellation refreshes and commuting swaps | Proved | ANF argument; exact small fibers | Use for the pair-only variant |
| Greedy trace cancellation is complete | Proved | Termination and local diamonds; exhaustive finite check | Use with explicit commutation alphabet |
| Trace words have a pair-only palindrome certificate of length <=h^2 | Proved | Corrected pair-label-changing refresh argument | Break pair-only search when T>=h^2 |
| Full bath preserves trace identities | Refuted | Explicit CNOT braid update | Reject universal trace attack |
| Random NCT near-commutation proves main-source tractability | Unsupported | Only iid seed-pair calculation is established | Do not infer after T=4n^4 |
| Noncrossing DP computes exact nearest free identity | Proved | Recurrence; brute-force checks | Count only actual bounded witnesses |
| The exact frozen full-kernel clean/noisy assumptions are secure | Unresolved | No security reduction; these analytic attacks do not settle it | No security recommendation |

Only files in this owned role directory were written. No external sources,
packages, shared files, commits, pushes or permissions were involved.
