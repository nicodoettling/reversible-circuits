# Claim ledger • integrated conditional results

Earlier provisional ledgers remain in 51c77ea and e7a9c43 on campaign/quadratic-lwe-bridges-20261213. “Proved” denotes a local argument at the stated scope. All nonauthor reviews used the same model. See the [proof graph](../../research-campaigns/quadratic-lwe-bridges-20261213/dependencies.md) and [reconciliation](../../research-campaigns/quadratic-lwe-bridges-20261213/reconciliation.md).

| Claim | Status | Assumptions | Evidence or artifact | Independent check | Action |
|---|---|---|---|---|---|
| GQ on unchanged C1 | conditional | DLWE-S for computational hiding | [report](report.md), [R](coordinator/C1R-proof-v1.md), [S](coordinator/C1-small-proof-v1.md), [batch](coordinator/batch-v1.md) | W2 R, W3 08,10,14,18 | submit |
| GQ on unchanged signed F2 | conditional | DLWE-B or separate DLWE-S control | [F2Q](w2/proof-f2q-01.md), [F2Q-S](w2/proof-f2q-s-01.md) | W1 signed audits, W3 07,09,14 | submit separately |
| DLWE-S and DLWE-B | conjectured | exact finite distributions in [S](coordinator/C1R-statement-v1.md), [B](w2/freeze-f2q-01.md) | no imported hardness | reviewed as hypotheses only | do not upgrade |
| C1 G,L, all-turn coefficient count, ring pairing and tilt | proved | fixed literal model | [Core](coordinator/C1-core-v1.md), [W1](w1/proof-law-01.md) | [blind](w3/06-L1-blind.md), J001–003 | keep |
| Equal schedule weights at every length | refuted | actual k=1, r=147 | [ratio 4096](w3/01-endpoints.md) | J001, W1 | use ζ |
| Individually closed blocks suffice even after rotation | refuted | C1, quadratic lengths | [NEG](coordinator/C1-core-v1.md) | J003, J011 | reject |
| All-block exponent applies to one window | refuted | growing r | [W1 R](w1/proof-law-01.md) | Core NEG and W3 06 | distinguish alignments |
| C1 strict and expected statistical references | proved | expected-time exception for E1 | [L1 S,E](w1/proof-law-01.md) | W3 14 J002–003 J020 | keep separate |
| C1 chronological statistical order Θ(n) | proved | one-way coins, no readback | [O1](w1/proof-stream-01.md), [R5](coordinator/C1R-proof-v1.md), [V2](w1/proof-cut-01.md) | W3 11,18, [root](coordinator/audit-refinements-v1.md), J018 J020–021 | keep |
| C1-small and C1R bit space, support gap, length and all-tape closure | proved | fixed exponent choice for S | [R1–R5](coordinator/C1R-proof-v1.md), [S1–S3](coordinator/C1-small-proof-v1.md) | W2 [static](w2/review-c1r-static-01.md) and [code](w2/review-c1r-01.md), W3 18 J007–008 J014–015 J020 | retain finite k caveat |
| C1P v1 uniform worst-case read extrapolation | refuted | v1 scheme | [blind](w3/03-C1P-v1-blind.md) | W2 J013 W3 J020 | adopt explicit upper cap and fallback exclusion |
| C1P v2 draft P2 fallback rank | refuted | increasing period | [old proof](coordinator/C1P-proof-v2.md) | W3 03 J010 | preserve rejected draft |
| Corrected P2 rank a(2r−1) and P1–P3 | proved | amended Good | [v2.1](coordinator/C1P-proof-v2.1.md) | [W2](w2/review-c1p-01.md), [W3](w3/14-informed-core.md) | keep |
| C1P word hybrid and supplied noisy input | conditional | DLWE-S, latter requires efficient input game | [P4](coordinator/C1P-proof-v2.1.md), [P7](coordinator/probe-bounds-v2.md) | W3 04,14, W2 | keep distinct |
| Statistical lower bounds for U and reproducing C1P | proved | static polynomial cells, exact free header and independent tapes | [P5–6](coordinator/probe-bounds-v2.md), [C1P-L](w2/proof-c1p-law-01.md) | W3 12,18, root, J005 J013 J019–020 | charge all reads |
| Signed counts, carries, all-tape closure, support and chronological space | proved | production k≥2 | [F2Q G,C,S,P,T,R](w2/proof-f2q-01.md) | [W1](w1/review-f2q-01.md), W3 07,14, J001 J004 J009 J020 | keep |
| F2Q-S reproducible cursors and batch reduction | conditional | DLWE-S for word comparison | [proof](w2/proof-f2q-s-01.md) | [audit](w1/review-f2q-s-01.md), [clarification](w1/review-f2q-s-clarification-01.md), W3 09, J006 | one logical expansion |
| Literal implementation and inverse | proved | compact point encoding, clean bits | [G1](coordinator/gates-proof-v1.md) | [W3](w3/18-informed-supplements.md), J017 J020 | distinguish literal and primitive lengths |
| C1 adaptive order, interior Ω(n) | proved | write once, count past replies | [O2](coordinator/C1-order-proof-v1.md) | [W1](w1/review-order-informed-01.md) and [W3](w3/15-C1-order-statement-review.md), J021 | keep |
| Same C1 adaptive Ω(n) at every cut starting at p | refuted | state at one prescribed cut | [early example](w1/review-order-statement-01.md) | W3 17, [root](coordinator/audit-endcuts-v1.md) | reject extrapolation |
| Adaptive C1 end-cut profile | proved | p≤h=o(n), single-cut upper | [sharper proof](w3/17-C1-order-profile.md), [alternate late](w1/proof-order-late-01.md) | [W2](w2/review-c1-order-profile-01.md), W1 and root, J025 components | analytic supplement only |
| Signed adaptive-order n−o(n) peak at quadratic length | proved | complete symbols, charged past replies | [order](w2/proof-f2q-order-01.md), [parity](w2/order-parity-01.md), [peak](w2/order-peak-01.md) | [W3](w3/19-informed-order.md), [root](coordinator/audit-endcuts-v1.md), J023 J025 | keep |
| Same adaptive peak bound at every shorter signed length | refuted | r=o(n) | [column sampler](w2/stream_f2q_order_v1.py) | J023 J025 and W3 | restrict regime |
| Free rewind or hidden common X preserves the respective lower bounds | refuted | modified access models | R5, P6, F2Q R | W3 03,07,08 | keep explicit controls |
| Literal and replay checks | empirical | stated finite models only | [jobs](../../research-campaigns/quadratic-lwe-bridges-20261213/jobs.json) | committed-byte replay and cross-code tests | J016 J022 incomplete, corrections preserved |
| Unrestricted time advantage, every wire count, Gaussian or worst-case hardness | unresolved | no such premises imported | [scope](report.md) | none claimed | do not infer |

The first integrated summary draft was superseded. Use [the corrected report](report.md), as rechecked by [W1](w1/integration-review-addendum-01.md) and [W2](w2/integration-review-01.md). In W3 15 and 17 the displacement is L1's A vector u. The signed bijection includes the sign transcript.
