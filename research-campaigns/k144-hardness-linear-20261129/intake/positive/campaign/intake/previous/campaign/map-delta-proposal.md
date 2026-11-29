# Proposed project-map additions for human integration

Source branch campaign/alt-hardness-5h-20261128, checkpoint 27b4265 and the subsequent final delivery commit. Bind to the final evidence manifest in this directory. The branch has not been merged. All reviews in this allocation are correlated same-model reviews.

| Proposed record | Scope and status | Primary evidence |
| --- | --- | --- |
| K144-MODEL | Internally proved. Uniform succinct 144-symbol fixed Kassabov realization generating Alt((2^(3s)−1)^6), s≥15. λ=18s. | r1-model/proof-v1.md and r2-construction/r1-model-referee-v1.md |
| K144-BALANCED | Internally proved. Along m=36s all 143 free parity coordinates converge jointly to uniform on the even hyperplane. Balanced-compilation outputs have zero vector and are efficiently distinguished. | r2-construction/concrete-proof-v1.md and r1-model/parity-referee-v1.md |
| K144-SHORT-RELATORS | Internally proved. All true ≤4 relators are squares or consequences of true two-letter commutations. A three-letter free-product stack gives exponential decay for the uniform bridge mass in their normal closure. Five-letter relators already realize individual parity changes. | coordinator/four-letter-relations-v1.md, coordinator/free-projection-v1.md, r3-reference-and-redteam/free-referee-v1.md |
| K144-ERASURE | Internally proved. For any possibly output-dependent dispensable symbol, a uniform PPT test distinguishes the union of the corresponding classes from the actual bridge with advantage tending to one. | coordinator/erasure-theorem-v1.md and r1-model/erasure-referee-v1.md |
| K144-ESCAPE | Explicit control. A sampler escapes parity, deletion and free-product restrictions in the quantified senses, yet its literal prefix leaks with advantage ≥143/144. | coordinator/escape-law-v2.md and both v2 nonauthor reviews |
| K144-REF | Exact finite reference for s=15 and lengths through four; Z4=52,740. Full one/two-output law of F-CP1 at m=2,4. | r1-model/report-v1.md and r3-reference-and-redteam/reference-report-v1.md |

All paths in the evidence column are relative to experiments/20261128-alternative-generator-hardness. The first open mathematical test is a B2 mixed-axis witness returning in the full model while moving a displayed point after retaining one axis. The unrestricted secure sampler, positive reductions and transposition/heat-bath questions remain open. No map, manuscript, skill or governance file was integrated by this campaign.
