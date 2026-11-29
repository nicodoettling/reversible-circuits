# Final synthesis consistency review v1

Reviewer r2-quantitative, 2026-11-14 21:05 UTC. Same-model shared-lineage review; correlated, not independent external certification. Task was a final consistency audit only. No new proof or experiment was attempted.

Full exact inputs read:

- `research-campaigns/f2-convergence-20261114/report.md`, SHA256 `690cdf356ad90878f5968444b1d6a4d33565fcec1828936706c5437fc502c1d7`.
- `research-campaigns/f2-convergence-20261114/claim-ledger.md`, SHA256 `595a1a2919162e4389a28533c11d715cf300f352d64e07feb52650b22025ba41`.

The input manifest is `synthesis-inputs-v1.sha256`. This review applies only to those versions. Operational bindings, changed-file inventory and completion publication remain coordinator tasks and were explicitly outside this review.

**Verdict: the requested mathematical synthesis is consistent with the frozen reviewed proofs. No repair requested.**

## Initialization and spectral constants

The report uses g0=f0-1 and states ||g0||²<2^(4d²). This is valid because the proved stronger raw bound is ||f0||²<2^(4d²), and the centered squared norm is ||f0||²-1. The ledger's abbreviated initial-norm entry is valid for either explicitly named density. The bound covers every admitted nontrivial length and is independent of m in its exponent; it does not assert initial near-uniformity.

The closed slow interval[1-2/m²,1] matches proof-v2, including all additional centered eigenvalue-one modes. The constant function alone is absent by centering. Fast decay at T=d²m² contributes exp(-4d²) times initial squared norm, giving exactly exp[-(4-4 ln2)d²]. The displayed total-variation square-root bound is correct. Under the explicit sufficient target S_F1<=exp(-2d), the two terms become(1/2)exp(-d) and(1/2)exp[-(2-2 ln2)d²], with a positive coefficient2-2 ln2. No factor of2 is lost between variance and total variation.

## Status and scope

The report explicitly states that ST-F1 is unproved and not assumed true. It permits another negligible bound on sqrt(S_F1), so the sufficient benchmark is not misidentified with necessary actual-start convergence. The ledger's shared unresolved status for ST-F1/actual-start convergence is consistent with this distinction. No uniform global Poincare hypothesis or irreducibility premise has returned through the projection formula.

The hyperplane obstruction is correctly applied to the exact uncapped GL kernel and polynomial dependence in d,m. The admitted d32,m128 counterbound and exponentially small upper-bound family m4d refute the universal GAP-F2 target and inverse-polynomial worst-case gaps. The separate d128,m512 bad-start claim is not equated with F1. The report correctly excludes conclusions about other samplers, the historical S_N chain, or polynomial complexity in2^d.

The actual initial deficient-span probability bound2^(4-d-floor(d/2)) at m4d is correctly retained as an initial-law fact. The normalized indicator coefficient is stated with its necessary stationary denominator, and an indicator is not treated as an eigenvector. Thus no unsupported passage from rare initial cuts to small spectral overlap occurs. The ledger records the same restriction.

The positive all-even d2 gap1/m is compatible with the growing-d obstruction and implies zero centered slow projection on the admitted d2 lengths. General d>=3 irreducibility remains separately unresolved. The terminal-Rayleigh alternative is explicitly sufficient and potentially overstrong, consistent with the exact auxiliary fixture. Strict capped sampling is kept separate from exact stationarity.

## Preserved adverse evidence

The synthesis retains the invalid one-step Rayleigh-squaring failure, the auxiliary small-slow-mode fixture, CP-1, the prior F1 duplicate attack, and other intake negative results. None is converted into a claim of actual F1-initialized F2 failure. Finite d2 and d3 checks are not presented as growing-d convergence evidence. Same-model review is identified as correlated.

No requested mathematical correction remains. Later changes to the reviewed formulas, hypotheses or scopes would require a new exact-version review; routine coordinator operational bindings are outside this mathematical verdict.
