# Randomizing short reversible circuits below truth-table size

**19 December 2026. Project goal and two investigations.** Both teams
launched under subsequent operator approval. See the [launch record and
monitoring commands](RUNBOOK.md). No automatic recovery or security claim.

Given a short reversible circuit R, output a much longer, randomized list of
public gates computing **the same permutation on every input**. For equivalent
descriptions R0 and R1, the list should hide which description was supplied.
The stronger sampler goal is to look like a uniform list of that length
computing the permutation. We randomize a representation, not the permutation.
This is not a pseudorandom permutation (PRP) oracle experiment.

| Team | Primary question | Useful independent outcome |
| --- | --- | --- |
| [A: endpoint bridges](A-bridges.md) | Can a sampler of identity words be turned into a sampler of the whole fiber over R? | Quantitative endpoint transport theorem, including a nonidentity nonlinear test family. |
| [B: direct reversible xiO](B-compiler.md) | Can equivalent inputs be compiled indistinguishably without sampling the whole fiber? | An in-place reversible compiler theorem with a quantified Boolean subproblem and a stated expansion threshold. |

A success for A implies the comparison required by B **on exactly the same
class and parameters**. B need not imply A. No theorem for identity alone
automatically solves either. Both teams work from this file and their own
brief. Neither needs the other team's results.

## Common contract

- Let n be the number of input wires and N = 2^n the number of inputs.
  The truth table has nN bits. The input is any circuit of at most s(n)
  gates for a fixed polynomial s. Compare equal public size bounds; if only
  equal-size security is obtained, say so. No promised decomposition of R.
- The initial common basis is NOT, CNOT and two-control Toffoli (NCT) on
  distinct wires, positive controls, unordered control pairs, distinct symbols,
  unit weights. Product notation acts rightmost first. Primary results use
  the same n wires with no clean ancillas, advice, secret setup or programmable
  gate descriptions. Borrowed wires must be restored on every input. For n>=4
  each NCT gate is even; we ask for endpoints specified by R, not all of S_N.
  State separately any different basis, restricted input or auxiliary model.
- Start at L(n) = 2^floor(9n/10). Seek any **constant** 0 < epsilon < 1
  with fixed public L of order N^(1-epsilon), independent of the description.
  Report the best supported range. Count actual NCT gates, total printed
  bits, description of any evaluator, gates per evaluation, construction time,
  space and random bits. O(L log n) printed bits still save a constant in the
  exponent, with a slightly smaller epsilon. A macro is not a free gate.
  Prove the final length after expansion. A bound on length is not an exact
  length until padding and its effect on the comparison have been justified.
- Correctness is exact, for every random tape and every point, including
  fallbacks. For large n feasibility alone is easy: doubled involutions
  fill length 2 and X_a CX_(a,b) X_a CX_(a,b) X_b fills length 5.
  Thus any surplus >=4 can be filled. This says nothing about security.
  Give a finite-size convention for small n. Test identity and genuinely
  nonidentity endpoints; never use agreement on random inputs as proof.
- Allow construction time poly(N,s), including a table pass if useful. Also
  report whether time is near the output length. Do not require time poly(n)
  to print an exponentially long word. The full truth table may be internal,
  not part of the output.

## What exactly should be indistinguishable?

Write pi = eval(R), Omega(L;pi) = {w in S_n^L : eval(w)=pi} and
U(L;pi) for its uniform law, counting ordered literal words, not
equivalence classes. Let P_R be the randomized output law. Compare full
labels with all public parameters, even given the input pair as side information.
For q independent fresh calls at the same parameters:

1. **A, endpoint sampling:** P_R^q versus U(L;pi)^q, for every R.
2. **B, representation hiding:** P_R0^q versus P_R1^q whenever
   eval(R0) = eval(R1). No comparison for unequal functions. No claim
   that the observer learns nothing about the common function.

For any fixed test, subtract and add its acceptance probability under the
common ideal law: if both A bounds are delta then B costs at most 2 delta.
This argument does not need an efficient ideal sampler. Conversely, for a
publicly canonicalizable class, always publishing the same padded canonical
word achieves B and may put mass one on one of exponentially many words.
For identity inputs alone B is trivial: one can ignore the input.

**Security scale to investigate, not an assumed equivalence with xiO.**
Prefer nonuniform tests of size poly(N) with q = poly(N) and gap negligible
in N, uniformly over legal pairs. This deliberately lets an observer read
all outputs, evaluate them on all points, and use the short descriptions.
At this fixed exponent poly(L) and poly(N) time are polynomially related.
Give a separate bound if only negligible in n, fewer calls, smaller observers
or uniform tests are covered. Always state a finite budget (size, q, loss)
first. A source secure only against poly(n) observers does not deliver this
by renaming its parameter. If an independent security parameter lambda is
used, give lambda(n), the resulting budgets and the actual output exponent,
including every poly(lambda) factor. Distinguish asymptotic statements
on a subsequence from all sufficiently large n.

## Independent five-hour allocations

Each proposed cap is 18,000 seconds **including** synthesis, one coordinator
plus three workers (four total per team), all gpt-6.3-astra with ultra
reasoning and default service tier. A simultaneous allocation would be eight
contexts and up to 40 agent-hours, not a quota estimate. Check actual
capacity and resource availability before any separately authorized launch.
No team changes model, spawns extra coordinators or assumes a second budget.

- 0-30 min: restate the contract, choose the main conjecture, assign one
  owner per proof, and start an append-only research log.
- By 90 min: each owner records a concrete algorithm, invariant or lemma,
  parameters and its first unresolved premise. Save a durable partial report.
- By 150 min: freeze the first independent drafts. Have a nonauthor check
  each core claim against the exact comparison law. Publish a reviewed
  progress note if available.
- 150-245 min: pursue the strongest surviving extension, reconcile losses,
  and give a constructive alternative if the first route stops. Do not end
  merely because a control case works. Do not fill time after the deliverables
  and review are complete.
- 245-270 min: freeze proofs, complete cross-review inside the team, record
  disagreements and unresolved cases. No new major jobs.
- 270-300 min: coordinator writes the final report and checks the ledger.
  The external cap, not the plan, governs termination if launched.

Use distinct output roots `experiments/20261219-xio-A/` and
`experiments/20261219-xio-B/` (reserve fresh suffixes if occupied).
Workers own separate role directories; only their coordinator writes the
team summary. Keep local `plan.md`, `progress.md`, `claims.md` and
`report.md`. Record sources, proofs, costs and the first missing lemma.
Each claim needs status, assumptions, evidence, nonauthor verdict and action.
For any finite verification include reproducible code and machine-readable
outputs per the project experiment standard. No autonomous commits or pushes.

**Exchange.** Each coordinator may read the other team's explicitly released
`public/progress-*.md` and `public/report.md` after the independent draft.
These are reviewed research logs and results only, not live CLI transcripts,
private reasoning, unfinished drafts or task queues. Record provenance and
recheck any imported claim; a borrowed result is not independent confirmation.
No waiting, commands to the other team, takeover, or retries. If a safeguard
stops work, leave the affected work stopped for human review; do not pass it
to the other team. If it concerns the common mission, pause both for review.
Work here concerns constructive mathematical algorithms, exact semantics
and positive security proofs, not cryptanalysis.

## Sources and scope checks

- [Lin, Pass, Seth and Telang, Definitions 7 and 8, pp. 7-8](https://eprint.iacr.org/2016/006.pdf#page=7).
  Compare their efficiency and indistinguishability quantifiers explicitly.
  Their size criterion is not literal uniformity over a reversible gate basis.
- [Asharov, Ephraim, Komargodski and Pass, Sections 1 and 6](https://eprint.iacr.org/2018/552.pdf).
  Check correctness, construction time, class and compression hypotheses
  before importing a statistical limitation. Do not assert a blanket
  impossibility for this model or equate fast construction with small output.
- [Gate-library companion](../../papers/gate_library_samplers/README.md) and
  [prior reversible equivalence question](../research-questions-2026-11-06.md).
  The earlier signed rotations and C1 results concern other groups and
  resource models. The S2/S3 argument concerns a particular identity fiber
  at selected lengths. Generating a large group does not supply a sampler
  for arbitrary endpoints.
- The [project map](../../PROJECT_MAP.md) tracks earlier identity work.
  Neither this design nor a team's eventual report changes any verdict
  without review.
