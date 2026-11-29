# Cross-review of obstruction and finite boundary, v1

Reviewer: r2-quantitative. Same-model, shared-lineage review; correlated, not external or statistically independent certification. No mathematical script was launched. Full artifacts read: r3 hyperplane-obstruction-proof-v1.md (SHA d3076913006bd28c9edf69582e952096cd57807a32c3268df780d75f65c06577); r4 check_v1.py, raw-v1.json and review-v1.md. The raw record binds check_v1.py to fd0c7eb07be45234906dd11466b3c407a48709bb2fe809d7eda5b071874151af and exact intake candidates to their original hashes.

## R3 exact obstruction

No invalid implication found. In particular:

- The segment formula after transport-refresh-inverse transport is correct. If the refreshed endpoint images stay in U, the conjugating g=b'b lies in H_U and preserves U, so all interior images remain in U. Rank-two endpoint products force every refreshed image into the original two-dimensional image span. Thus exit requires equal endpoint image or covector labels.
- Transport is a bijection on the cut itself. Under the restricted stationary bridge it permits replacing the selected nonadjacent endpoint pair by an ordinary adjacent pair for counting. This does not assume exchangeability or change the kernel to wrap around.
- The exact restricted iid exceptional fraction is (n³+2nk²)/n⁴. The weaker bound2/n is valid including d2. The adjacent bridge pair mass is exactly its endpoint completion probability divided by n⁴p_m(I).
- Even endpoint probabilities are maximal at identity by the displayed finite Cauchy-Schwarz argument. The even return-moment ratio is oriented correctly: log convexity implies r_j decreases, so r_j^j<=1/a_j<=|H_U|. This remains true if S_U fails to generate all H_U; the eigenvalue-one contribution only becomes larger.
- Cut mass is positive and at most the uniform first-image membership probability<1/2. Therefore the indicator Rayleigh quotient yields the full-chain upper gap bound without presupposing irreducibility. At d32,m128 the strict power-of-two comparison refutes gap>=1/(dm) at admitted parameters. Along m4d the exponentially small upper bound excludes every inverse-polynomial worst-case gap in d,m.

The proof must retain its final scope restriction: a rare stationary cut need not carry appreciable mass under actual F1, and a pointwise start trapped by the cut is not the random F1 initialization. Our own actual-start mass theorem shows this particular union of cuts has exponentially small INITIAL mass at m4d. Neither fact settles the initial spectral overlap.

## R4 finite script and raw record

The script's d3/d4 complete pair-fiber enumeration tests rank-two image closure independently of the succinct fiber description by building all ordered pairs. Its small endpoint DP is confined to GL3 and the hyperplane subgroup. The exact cut-flow formula is consistent with the reviewed transport invariance and both-endpoint criterion. The d32 check is an exact integer inequality, explicitly not a GL32 state enumeration.

For d2,m10, the script identifies the three actual frozen labels with F3 coordinates, verifies all nine pair fibers and conjugations, checks linear transport-refresh on zero plus a basis of the bridge space for all positions and all three increments, and enumerates all3^9 character cosets. Choosing representative last coordinate0 is legitimate because the alternating annihilator's last coordinate is nonzero. Its min unequal-pair count9 gives exact gap1/10. The initial warm density's two cyclic matching dual supports agree with the actual minimum-length F1 law; the computed chi-square40 matches our separate hand collision-probability calculation. The raw initial Dirichlet12 and Rayleigh3/10 are compatible with the reported warm support spectrum.

This is a checked admitted d2 case. It does not establish a d>=3 spectral lower bound, and the initial Rayleigh value alone cannot be iterated.

## R4 prefix-only cut-mass observation

The statement in r4 review-v1 that μ_F1(image span<d)<2^(6-d) at m4d,d>=3 is valid: the iid prefix has2d-6 independently uniform nonzero image vectors; a union over2^d-1 hyperplanes bounds prefix rank deficiency; appending gates cannot decrease image span; invertible conjugation and rotation preserve its dimension. At d3 the prefix is empty and the upper bound is merely vacuous; the displayed strict final comparison still holds. R2's additional use of independent padding strengthens this to2^(4-d-floor(d/2)), as recorded in proof-v1/v2. These are compatible results, not conflicting estimates.

## Disposition

Retain the global gap obstruction as proved within the exact stated model, subject to coordinator reconciliation. Retain the all-even d2 diagonalization and its exact implementation check. Keep actual F1 convergence at frozen T unresolved. Do not present failed universal GAP-F2 as still available, and do not infer a failed actual-start sampler from its failure.
