# Revision claim ledger

Date: 2026-12-07. This ledger records editorial integration and scoped internal
checks. It is not external proof certification. Original experiment records
are preserved; their source hashes are in `source-manifest.json`.

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
| --- | --- | --- | --- | --- | --- |
| Existing rank sampler and local slow/fast theorems retain their parameters | proved, inherited at original scope | Explicit transpositions; each theorem's parameter regime | Main Parts I–II; original mapped proofs; all three worker reports | Original labels and equation tags retained; workers compared displays; coordinator reviewed scope repairs | Keep, with shorter exposition |
| Short, sharper dense, sparse and bounded-genus samplers have additional guarantees | proved, inherited at linked source scope | The source-specific regimes and output laws in Section 5 | `additional_sampling_regimes.tex`; mixing role's `additional-source-checks.json` | Eight source pins checked; statements traced to source theorems and later verdicts | Include statements and proof-source links; do not imply a new full proof audit |
| Qualitative pair connectivity is unconditional in the current manuscript | proved, inherited | Feasible endpoint fiber | Existing all-endpoint connectivity lemma | Later constructive lemma reconciled with stale historical Hurwitz-classification dependency | Update summaries; retain classification provenance |
| Intermediate slow mixing and dense fast mixing leave an unresolved interval | unresolved outside proved regimes | Exact parameter and kernel conventions | Rare-cap and refreshed-square sections | No new experiment or inference across regimes | Retain open obligations |
| Fixed-budget public-program recovery is efficient | proved | Polynomial gate alphabet and program; efficient source recognition and witness extraction | `thm:enumeration`; original December 6 proof | Backward enumeration reviewed, including zero and constant budgets | Reject fixed-budget instances as hardness candidates |
| Coordinate-permutation rewrites admit efficient growing-budget recovery | proved | Palindrome source and coordinate-permutation updates | `prop:commuting` | Pair mismatches characterize minimum fault cost | Retain negative benchmark |
| Internal faults can lie beyond the same terminal radius | proved | Explicit two-gate, length-six example; not the fixed NCT ensemble | Transport subsection and elementary affine construction | Eight sources checked separately; no random run needed | Include self-contained proof |
| Growing-budget NCT recovery is hard | conjectured / unresolved | The frozen schedule, public program, source law, and any-witness interface | `ass:recovery` | Restricted finite failures do not test the full budget | State as an assumption, not a result of sanity checks |
| Valid endpoints have negligible density under the uniform-word null | proved | Fixed candidate parameters; endpoint-volume union bound | `thm:volume`, `cor:sparse` | Exact integer bounds retained in supplement; algebra reviewed | Keep; distinguish counting from efficient recognition |
| Recovery hardness implies a one-way function | conditional | Uniform classical PPT recovery assumption | `thm:owf` | Fixed tape, tagged failures, bounded rejection and coupling reviewed | Keep implication; do not upgrade adversary class |
| A Boolean circuit has a faithful reversible lift on all workspace states | proved | Fixed bounded-fan-in basis and common register sizes | `prop:canonical-lift`; original compiler report | Dirty-workspace algebra and borrowed-bit recurrence reviewed | Integrate proof; separate finite compiler checks |
| Equivalent-description computational hiding would yield exact iO | conditional | Additional nonuniform hiding premise for the faithful padded lifts | Hiding subsection | Exact correctness and capped sampler fallback reviewed | Keep separate from recovery hardness |
| Broad valid-history support overlap implies NP=coNP | proved implication | Polynomially bounded local histories for all equivalent compiled circuits | `thm:overlap-barrier` | Polynomial equivalence certificate reconstructed | Retain obstruction; it does not refute computational hiding |
| Independent constant-width local observations have an efficient correlation distinguisher | proved | Independent descriptors conditional on program and source-independent sampling; efficient public noise law | `thm:local-observation` | Covariance test, rank bound and coupling checked | Keep with explicit sampling hypotheses; exclude correlated schedules |
| Terminal-noise odd-multiplicity leakage has an asymptotic criterion | conditional criterion; finite leakage empirical | Nonnegligible clean threshold event; terminal noise only | Terminal-noise proposition and supplement | Bounded differences and exact null expectation checked | Retain negative findings without transferring them to interleaved faults |
| Approximate computational iO follows from recovery hardness | unresolved; no such implication proved | Would need both defined approximate correctness and equivalent-source hiding | Final obfuscation section | Quantifiers and public-view requirements audited | State requirements only |
| Published numerical tables match existing source records | empirical / exact finite as indicated | Original finite models, seeds and kernels | Supplement; style role's final validation | Raw-record checks and exact tiny-space reconstruction | Move results to supplement; preserve raw records |

## Scope repairs accepted by the coordinator

- Rank-one feasibility is exceptional; the one-rank spectral comparison uses
  rank at least five. Lower ranks are handled exactly in the existing algorithm.
- Block-selection probabilities in the stationarity claim are state independent.
  The project kernel chooses uniformly among feasible sizes in `{3,4,5}` after
  a half-hold. Thus the length-four whole-word branch has weight one quarter;
  for length at least five each size has weight one sixth.
- The generic spectral bound assumes uniform stationarity. A singleton fiber
  uses the stated trivial-chain convention.
- The canonical-route congestion observation needs a constant fraction of
  stationary pair demand through the central state, not merely positive demand.
- The expander benchmark makes the underlying base walk lazy without silently
  adding identity symbols to the fixed-length word alphabet.
- Sampling by rejection is capped where strict PPT is required. The OWF proof
  accounts for failure through tags and a coupling. The exact obfuscator returns
  its original valid lift on exhaustion, preserving correctness on every run.
- The fixed-length recovery dynamic program needs efficient source recognition
  and witness extraction. Source samplability alone would not suffice.

No stronger mixing exponent, cryptographic assumption, or empirical security
claim was accepted during this revision. Negative and inconclusive results are
retained in the supplement and the worker reports.
