# Final synthesis consistency review v2

Reviewer r2-quantitative, 2026-11-14 21:06 UTC. This is the complete final review of the corrected synthesis, superseding the verdict in synthesis-review-v1.md while retaining that artifact as history. Same-model shared-lineage review is correlated, not independent external certification. No new proof or experiment was attempted.

Exact full inputs read and bound in synthesis-inputs-v2.sha256:

- `research-campaigns/f2-convergence-20261114/report.md`, SHA256 `434d05667cba85f9beac7daa9b685c17a05b0c59bcf0a045b23dca85b591fc5c`.
- `research-campaigns/f2-convergence-20261114/claim-ledger.md`, SHA256 `595a1a2919162e4389a28533c11d715cf300f352d64e07feb52650b22025ba41`.

**Verdict: retain the requested mathematical synthesis. No remaining repair requested.** Operational bindings, FILES and completion publication remain coordinator tasks outside this review.

R5 correctly identified that the previous report called a squared quantity the normalized indicator coefficient. The corrected version now says **squared normalized indicator coefficient**, matching (mu_F1(A)-pi(A))²/[pi(A)(1-pi(A))]. I reread the corrected full report and confirmed its new hash. My v1 audit overlooked that wording defect; its formula and scope checks remain sound, but its blanket no-repair verdict is superseded by this corrected-version review.

The initialization statement ||g0||²<2^(4d²), g0=f0-1, follows from the stronger proved ||f0||² bound, since centering subtracts1. The claimed uniformity over admitted nontrivial lengths is valid and does not imply F1 initially near uniform. The closed slow interval[1-2/m²,1] correctly includes additional centered eigenvalue-one modes while excluding the global constant by centering.

The fast spectral term is exp(-2·(2/m²)·d²m²)2^(4d²)=exp[-(4-4 ln2)d²]. The TV square-root bound therefore has the correct factor1/2. Under ST-F1, S_F1<=exp(-2d), its displayed corollary has exactly(1/2)exp(-d)+(1/2)exp[-(2-2 ln2)d²]. The report explicitly labels ST-F1 unproved and not assumed true, allows another negligible bound on sqrt(S_F1), and does not identify that sufficient condition with actual convergence. Neither irreducibility nor a global Poincare estimate has been silently restored.

The global obstruction is scoped to the exact uncapped GL kernel and polynomial dependence in d,m. The admitted d32,m128 witness refutes GAP-F2; the m4d upper-bound family excludes inverse-polynomial worst-case gaps. The separate d128,m512 bad-start result is not equated with F1. Other samplers, the historical S_N kernel and polynomial dependence in2^d are expressly excluded. Strict capped stationarity is not claimed.

The actual F1 deficient-span mass bound at m4d is retained only as an initial-law fact. The corrected squared-coefficient formula retains stationary normalization and the text correctly says an indicator need not be an eigenvector. Hence no unsupported inference to small spectral overlap occurs. The all-even d2 gap1/m remains a positive boundary; general d>=3 irreducibility remains unresolved. Terminal-Rayleigh lower bounds remain sufficient and potentially overstrong, consistent with the exact auxiliary fixture.

The report and ledger preserve the failed one-step squaring shortcut, small-slow-mode fixture, CP-1, F1 duplicate attack and prior adverse evidence. Finite checks are not promoted to growing-d convergence; same-model reviews are explicitly correlated. The final decision retires the refuted global-gap route while retaining actual-start convergence as unresolved. That is consistent with all reviewed r2 claims.

This verdict binds only the exact versions above. Later mathematical edits require a new review; routine operational binding completion is outside this mathematical verdict.
