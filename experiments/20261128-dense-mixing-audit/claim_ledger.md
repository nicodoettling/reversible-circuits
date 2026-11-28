# Dense local mixing: claim ledger

All promoted claims are supported by the complete proof in
`papers/transposition_identity_samplers/sections/dense_local_mixing.tex`.
This is single-session proof review with separate exact calculations, not
independent human or formal certification.

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Instruction performs a uniform transposition | proved | Uniform label, position and fallback gate | Source p2; DM.3 | Exactly N^2 compatible instructions per gate; exhaustive through S5 | Promote |
| Every common instruction is nonexpansive | proved | Transposition distance, including decks of different parity | Source p2; DM.4 | Adjacent-deck argument rederived; exhaustive reference-id/deck pairs through S5, extended by left relabeling | Promote |
| A prescribed square gives >=N^-4 progress | proved | Conditional reference instructions; same-parity other input | Source p3; square-progress lemma | Exact two-step probabilities for every reference gate and even relative deck through S5 | Promote |
| K=ceil(C0 N^5 log N) squares synchronize all inputs | proved | Disjoint squares within a specified interval, same entrance parity | Source p3; adaptive thinning and union bound | Chernoff exponent checked against N!; no inference from finite coalescence | Promote |
| Arbitrary inputs admit bounded-density preparation | proved | m>=C N^7 log N; fixed positional schedule with padding | Source p4; DM.5--6 | Multiplicity count; per-input conditioning inequality; extraction bijections on S3,m4,6 and S4,m4,6 | Promote; no initial adjacent-square assumption |
| Encoding density <=16 relative to product instructions | proved | Prepared core density <=8; even root, even halves; both halves synchronizing | Source p5; DM.7 | Unique closed even trajectory and density factor rederived | Promote |
| One-instruction hybrids admit two-gate connectors | proved | Root 0 before split, even root h afterwards | Source pp5--6; DM.8 | 513 deterministic S3 string pairs; 10260 identity splices and 8208 equal-product triple comparisons | Promote |
| Every scheduled splice has density <=512 d^2 pi | proved | Independent uniform endpoints and independent conditioned encodings | Source p6; DM.9 | Fixed-root/exposed-gate counting uses one independent coordinate per original instruction index, including rotation | Promote; central congestion obligation discharged algebraically |
| Triple simulation costs only an absolute factor in length and O(d) in density | proved | Same-product triples, all transpositions; deterministic padded paths | Source pp6--7; existing all-endpoint connectivity lemma | Full triple-fiber graphs through S6; max fiber <=4d; 14-label restriction checked | Promote |
| All-cut conductance >=c/(m^3 d^4), gap >=c/(m^5 d^4) | proved | Full identity fiber, even m>=C N^7 log N, exact half-lazy pair kernel | Source pp1,7; DM.1--2 | Fixed schedule T=O(m^2), stage density O(d^3), p*=1/[2(m-1)d]; directed crossing and variance derivations | Promote |
| Project K345 inherits the dense rate | proved | Same target; project equal mixture of available block lengths; m in dense regime | Added corollary, not a supplied PDF claim | Triple conditional variance dominates each contained pair form; E_K>=E_P/6 | Promote scoped additional consequence |
| Expected adjacent squares are 2+o(1) at quadratic length | proved | Uniform even identity bridge m=N^2+O(1) | Source p7; DM.10 | Exact deletion identity and even spectral moment inequality rederived | Promote diagnostic, not a bottleneck |
| Quadratic / all-endpoint base-scale polynomial mixing | unresolved | Missing stronger argument at smaller lengths or arbitrary endpoints | Scope statements in theorem and report | Long-length positive theorem does not reverse GW.4 or refute the intermediate bottleneck | Keep open |
| Bound is efficient in log N wires or has useful numerical constants | not established | Requires a different input model or quantitative improvement | Theorem scope | N-polynomial is exponential in log N; constants include a coarse triple diameter | Do not claim |
