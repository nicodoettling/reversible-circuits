# Public-program interleaved-fault recovery audit

Date: 2026-12-06 (Europe/Berlin). Baseline commit:
`4542d14cde85e722e3a1073540fb0a460a1b50f0`.

The user explicitly requests hardness formalization and testing, superseding
the historical mixing-only run scope of GOAL_SPEC.md. Preserve the existing
untracked `20261206-noisy-history-assumptions/` work. No workers or commits.

Target: the sampler-defined joint law (R,Y) of a uniform palindrome source,
the existing public cyclic-rank NCT program, and uniformly selected distinct
space-time replacement slots strictly between updates. Products act rightmost
first. Each instruction is half holding, otherwise a uniform nonwrapping
window of length uniform in {2,3,4,5} restricted to m, with a public dyadic
rank offset. The full fixed program, source grammar and budget are exposed.
Only the source and actual fault slots/symbols are hidden. Faults can change
the circuit's function; no identity-endpoint promise is imposed.

Named obligations:

1. Define average-case any-witness recovery, not original-history recovery.
2. Derive easy regimes, a fault-count-preserving reduction for commuting
   coordinate permutations, and a valid sampler OWF implication.
3. Determine whether interleaved and terminal fault neighborhoods coincide.
4. Derive a space-time neighborhood-volume bound, and distinguish information
   scarcity from computational hardness.

Exact test: n=2,m=4,T=32,b=64, seeds 7601,7602,7603. Enumerate all 256 gate
lists and all 16 palindrome sources. Dynamic programming finds the minimum
interleaved fault count and a replayable witness for every endpoint; compare
with the exact terminal Hamming distance to all clean outputs. Separately
enumerate all one-fault histories to cross-check the DP's radius-one set.

Candidate tests: n=4,m=32,T=1024,t=2, seeds 7641..7646; n=5,m=50,T=2500,t=3,
seeds 7651..7653. Record all witnesses and inverse/noise/syntax diagnostics.
Run the complete zero/one-fault decoder on those targets, with no assertion
that it handles the planted larger budget. Also test new one-fault boundary
cases for n=4,5. Full permutation tables are a finite backend, exponential
in n; asymptotic fixed-budget enumeration is justified separately.

Commuting benchmark: 32 NOT symbols, m=64,T=256,t=16, three fixed seeds;
public adjacent swaps preserve circuit product. Recover any source and
fault pattern by inverse permutation and matching mirrored pairs.

Expected failure modes: tiny-state saturation, accidental shorter witnesses,
failure of the limited decoder outside its scope, easy syntax, and fault
spreading mistaken for hardness. Keep negative outcomes. Existing encoder
logic is imported without edits; scalar semantics and forward replay provide
separate implementation checks. No external dependencies or installation.

Command: `python3 -B experiments/20261206-interleaved-fault-recovery/check.py`.
Artifacts: check.py, results.jsonl, proof.md, claim-ledger.md and report.md.
No growing-parameter security conclusion follows from these finite tests.
