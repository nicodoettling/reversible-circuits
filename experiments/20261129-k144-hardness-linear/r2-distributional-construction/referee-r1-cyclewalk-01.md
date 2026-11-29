# Nonauthor check of cyclewalk correction 002

2026-11-29 14:08 UTC. R2, nonblind, same model. The coordinator supplied the old two-state regression and requested only the corrected stopping formula and its applicability to the implemented fallback. I read these exact R1 files:

| File | SHA-256 |
| --- | --- |
| cyclewalk-erratum-002.md | 2c4a7ee591522464bef093c9b6466f88d1cfac5cb6c2a0179bad9491fd6db0e0 |
| cyclewalk-proof-001.md | 6bff1a73cb01be08c14efb374eea066df71e2d7754fe015fe404406a55b2709e |
| cyclewalk_001.py | 938e977ee0892592b9c7b70a9942058ddf840598782eceb4f6f0a8dc4c98d109 |

**Accept at the corrected scope.** For a uniform permutation of D ranks, x_0=0 in A, a surviving length-j history x_1,...,x_j consists of distinct unmarked ranks. At j=0 there is no assigned edge. Inductively a repeat of an earlier positive-indexed output conflicts with injectivity unless the preceding inputs already repeated; a first repeat of x_0 would be a hit. On any specified surviving history the outgoing edge from x_j is fresh and each of the D−j unused outputs has probability 1/(D−j). This includes all |A| marked ranks. The product of conditional failure probabilities gives (D−|A|)_T/(D)_T for 0≤T≤D−|A| and zero thereafter. The first marked value is uniform on A given a hit whenever that event has positive probability. At T=0 the mixture expression still gives the deterministic fallback without conditioning on a null event.

In the counterexample with A={1}, x_0=0, T=2, the identity permutation fails twice and the transposition hits at once; no-hit probability 1/2. For a fresh boundary test with D=3, A={0,2}, T=2, failure on the first query has probability 1/3 and forces x_1=1. Either available second output is marked, giving no-hit probability zero and equal overall first-hit probabilities 1/2 for 0 and 2. This tests the correction when the start is marked and is an eligible first-return output.

In the concrete implementation the index zero decodes to 36s copies of symbol zero. It has even length and free_identity pops all squares. Thus certified accepts it, independently of the constant-coefficient check. Rank zero belongs to the actual partial accepted set as required. Output zero^m can arise either from the explicit fallback or an accepted hit at zero; the exact mass is tau+(1−tau)/|A|. Any lower bound by tau alone still applies to the actual zero-word test. Soundness of both free cancellation and the constant-only block-basis test follows from the fixed involutions and linear action. The falling-factorial expression is exact for a truly uniform permutation, while the bounded modulo lazy simulator carries the stated TV correction. I did not re-audit DENS, specific cryptographic primitives or the remainder of the R1 campaign. No mathematical command was run.
