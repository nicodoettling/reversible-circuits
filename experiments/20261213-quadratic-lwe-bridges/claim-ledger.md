# Claim ledger • provisional review boundary

Status describes the mathematical implication at the stated scope. All positive findings here are provisional pending exact rechecks and committed replay. See the [jobs ledger](../../research-campaigns/quadratic-lwe-bridges-20261213/jobs.json) for input bindings. W1–W3 and root are the same model.

| Claim | Status | Assumptions | Evidence or artifact | Independent check | Action |
|---|---|---|---|---|---|
| GQ | unresolved | named exact assumptions below | [plan](plan.md) | reviews in progress | no acceptance |
| C1 G,L, scalar, lengths and Z | proved | integer k≥1, literal fixed C1 | [Core](coordinator/C1-core-v1.md), [W1](w1/proof-law-01.md) | [blind](w3/06-L1-blind.md), J001–J003 | check final evidence |
| Equal tag schedule weights for all r | refuted | actual k=1,r=147 | [4096 ratio](w3/01-endpoints.md) | J001, W1 counts | charge weighted exceptional mass |
| Closing each period suffices | refuted | aligned or rotated | [NEG](coordinator/C1-core-v1.md) | W1 J003, W3 06 | reject even with random offsets |
| C1R replay | conditional | DLWE-S, strict forward coins | [proof](coordinator/C1R-proof-v1.md), [quantifiers](coordinator/batch-v1.md) | [blind](w3/08-C1R-blind.md), [W2](w2/review-c1r-static-01.md), J007 J008 | review and replay |
| C1P v1 uniform worst-case cost | refuted | v1 scheme | [blind objection](w3/03-C1P-v1-blind.md) | J010 | use v2 |
| C1P draft P2 fallback rank | refuted | repeated period | [old value](coordinator/C1P-proof-v2.md) | W3 03, J010 | recheck corrected proof |
| C1P amended | conditional | DLWE-S for word and supplied-view implications, private tapes | [P1–4](coordinator/C1P-proof-v2.1.md), [P5–7](coordinator/probe-bounds-v2.md) | [blind](w3/04-C1P-v2-blind.md), J005 J010 | REPAIRED-PENDING-RECHECK |
| F2Q | conditional | DLWE-B and one-way input | [proof](w2/proof-f2q-01.md) | [blind](w3/07-F2Q-blind.md), J004 J009 | finish exact audit |
| F2Q-S | conditional | DLWE-S, source of C1R | [proof](w2/proof-f2q-s-01.md) | [blind](w3/09-F2Q-S-blind.md), J006 | supporting control only |
| DLWE-S, DLWE-B | conjectured | distinct finite distributions | [S](coordinator/C1R-statement-v1.md), [B](w2/freeze-f2q-01.md) | no imported hardness | retain hypotheses |
| Executions | empirical | stated models, fixed seeds and exact finite loops | J001–J010 | first runs only | replay from committed bytes |


## Second review boundary

The table above records the **first** review. Additional or changed assessments at the second boundary follow. Acceptance of an implication remains internal and conditional where indicated. Consult the current [graph](../../research-campaigns/quadratic-lwe-bridges-20261213/dependencies.md).

| Claim | Status | Assumptions | Evidence or artifact | Independent check | Action |
|---|---|---|---|---|---|
| C1R, C1-small | conditional | DLWE-S, fixed exponent | [S](coordinator/C1-small-proof-v1.md) | [W3](w3/10-C1-small-blind.md), J008 J014 J015 J020 | committed replay pending for S |
| C1P P2 correction | proved | repeated increasing schedule | [v2.1](coordinator/C1P-proof-v2.1.md) | [W2](w2/review-c1p-01.md), [W3](w3/14-informed-core.md), J013 | keep corrected v2.1 only |
| C1P static and supplied-view comparisons | conditional | DLWE-S for word and supplied-view, unconditional P6 | [bounds](coordinator/probe-bounds-v2.md) | W2 W3 J013 | retain private interface |
| C1P-L cost to reproduce each law | proved | private static cells and full header | [proof](w2/proof-c1p-law-01.md) | [root](coordinator/audit-refinements-v1.md), J019 J020 | distinct optional bound |
| O1, V2, G1 | proved | independent fair inputs for O1 and V2 | [O1](w1/proof-stream-01.md), [V2](w1/proof-cut-01.md), [G1](coordinator/gates-proof-v1.md) | J017 J018 J020 J021, coordinator and W3 | preserve failed J016 |
| C1, F2 adaptive-order comparisons | proved | immutable writes, charge past replies | [C1](coordinator/C1-order-proof-v1.md), [F2](w2/proof-f2q-order-01.md) | W3 15,16 and J021 J023 | keep earlier exceptions and failed J022 |
| Supplemental profiles and peak | unresolved | exact author scopes only | [profile](w3/17-C1-order-profile.md), [peak](w2/order-peak-01.md) | final reviews underway | separate from GQ |
| F2Q, F2Q-S | conditional | DLWE-B and DLWE-S respectively | W2 [report](w2/report.md) | W1 signed reviews, W3 14 | preserve calibration caveats |
| Executions | empirical | stated scopes | J001–J023 with J016 J022 incomplete | J012 compared J001–J011 | replay later passed drivers |
