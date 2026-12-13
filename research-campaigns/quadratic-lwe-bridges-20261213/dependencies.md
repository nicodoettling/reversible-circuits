# Dependency graph for GQ

The nodes below use the paths in the [experiment](../../experiments/20261213-quadratic-lwe-bridges). Arrows point from premises to conclusions. The base is finite arithmetic, bit algorithms, group actions, and the definitions of uniform classical strict probabilistic polynomial time, total variation and independent fresh tapes. Proof steps are local. No literature theorem, empirical indistinguishability claim or previous campaign result is assumed. The prior candidate designs and exact evidence inspected at the pinned unmerged commit are recorded in [inputs](inputs.sha256). The reviews are same-model, with initial blind intake for W3. This graph records logical dependencies, not votes.

## Only unproved premises for the principal word comparisons

For each index j and each specified modulus Q and error count h, let A be a uniform \(j^2\times j\) matrix over \(\mathbb Z/Q\). Independently take s uniform in that ring to the power j, e of length \(j^2\) with independent entries each a sum of h differences of independent fair bits, and v a uniform vector of that length. Each hypothesis is negligible absolute acceptance difference for **every** uniform strict classical PPT given the index and one challenge, \((A,As+e)\) versus \((A,v)\). All primitive draws are independent.

* [DLWE-S](../../experiments/20261213-quadratic-lwe-bridges/coordinator/C1R-statement-v1.md) uses \(f_j=\lceil\log_2(j+1)\rceil,\ Q=2^{4f_j},\ h=f_j^2\).
* [DLWE-B](../../experiments/20261213-quadratic-lwe-bridges/w2/freeze-f2q-01.md) uses \(j\ge2,\ w=\lceil\log_2(4j)\rceil,\ Q=2^{6w},\ h=j^2\).

Treat these as **conjectured**, separate distributional assumptions. Neither is attributed to a Gaussian theorem or to a worst-case reduction. The controls about a generic pseudorandom tape use their own stated tape hypothesis only. No sampler uses a persistent setup, external witness, advice, or a call to an ideal oracle.

## Unchanged C1

| From | To | Exact location |
|---|---|---|
| Fixed alphabet, rightmost-first action | G, lengths, group, encodings | w1/freeze-law-01.md, coordinator/C1-core-v1.md G,L |
| G | Literal implementation and inverse | coordinator/gates-proof-v1.md, gates_v1.py |
| Clock equations, linear pivots and ordered scalar | F, W, free coordinates of dimension ρ, normalization, ζ and completion law | coordinator/C1-core-v1.md L and w1/proof-law-01.md C,W,Z |
| Counts, commuting A translations | NEG, failure even after rotation | Core NEG and w1/proof-law-01.md R |
| Counts | V1 scattered marginal, E1 exact expected control, strict reference | w1/proof-law-01.md V,E,S |
| Counts, column-residual summary, rank DP | O1 linear-space statistical control | w1/proof-stream-01.md |
| G,L and independent future at a chronological cut | Ω(n) statistical lower bound, even with identity errors | coordinator/C1R-proof-v1.md R5 |
| Pointwise endpoint counts plus clipped diagonal overlap | Stronger chronological threshold | w1/proof-cut-01.md, proof-state-01.md |
| A sums, F and one fixed word-event union | Adaptive write-order lower bound with metered replies | coordinator/C1-order-proof-v1.md, w1/review-order-statement-01.md |
| R1 finite noise ranking, Core L and consistent regeneration | C1R all-tape closure, control error, storage, support gap | coordinator/C1R-proof-v1.md R1–3,R5, c1_replay_v1.py |
| DLWE-S at k plus R1–3 | C1R multiword decision reduction | coordinator/C1R-proof-v1.md R4 and batch-v1.md Q |
| C1R decoder, CRT and grouping | Exact prescribed length from k, sublinear space with any fixed positive exponent, support gap | coordinator/C1-small-proof-v1.md S1,S2 and conclusion, c1_small_v1.py |
| DLWE-S at the reindexed j plus R4 and independent grid calibration | C1-small multiword decision reduction | coordinator/C1-small-proof-v1.md S3 and batch-v1.md Q |

The strict, polynomial-time C1-small sampler together with R5 and S3 suffices for **GQ conditional on DLWE-S**. O1 confirms the statistical order is attainable. The sharper state and adaptive-order results strengthen the comparison. None of O1, E1, adaptive order or the probe proof is needed for the principal reduction.

## Unchanged C1, private static cells

1. The authoritative interface is coordinator/C1P-statement-v1.md **as amended** by C1P-statement-v2.md. Use only C1P-proof-v2.1.md and probe-bounds-v2.md. The earlier proof's P2 arithmetic is refuted. Good includes the upper rank cap and excludes the fallback tags.
2. Core L → P1,P2 → P3 establishes abundant unit coordinates after the linear constraints, a free visible A, the calibrated failure laws, all-tape closure, table capacity and reads. Implemented in c1_probe_v2.py. P3 and the support test in P4 give the unconditional TV gap.
3. P3 plus single-column DLWE-S at k → P4 and batch Q for whole words. Output positions uniquely specify the split and the free header. Traces are private. This proof uses neither the compressed source R1 nor rounded noise.
4. Core L, P1 and P3's **ideal projection** plus the static independent-tape interface → P5,P6 for every approximate statistical competitor. The majority-margin argument in w2/proof-c1p-law-01.md gives another proof, also bounding the reads for reproducing the noisy law itself at its smaller order.
5. The separately specified input experiment uses a uniformly efficiently chosen good schedule, external A,B,X and no witness. P7 first takes independent uniform inputs, then uses DLWE-S plus efficient trace simulation for the noisy view. This conditional result does not imply the unconditional sampling lower bound. Free shared private randomness, readback and query-dependent preprocessing invalidate the latter comparison.

## Unchanged signed rotations

1. The gate and model definitions are in w2/freeze-f2q-01.md. In w2/proof-f2q-01.md G → C gives exact endpoint counts and the sign and cumulative-vector bijection, with a matching exact statistical generator. G and coordinator/gates-proof-v1.md give a physical inverse and forward circuit.
2. C plus the finite capped description → S, T for the all-tape resource bound and support gap. P uses a fixed column and a prechosen row subset. P plus **DLWE-B** at k → H for the uncapped-column hybrid and total statistical loss. S,C,P,H and R prove **GQ conditional on DLWE-B**. Code in w2/stream_f2q_v1.py.
3. C and independent future bits → R for the chronological lower bound. The additional w2/proof-f2q-order-01.md uses relative signs and a union of replacement events to cover adaptive writing with metered replies. See also w2/order-parity-01.md and stream_f2q_order_v1.py. The early-turn column sampler demonstrates why length matters in that model.
4. C plus R1 from C1R, the same expansion on both passes and fresh signs → F2Q-S storage and support. Add **DLWE-S** at k for its batch hybrid. See w2/proof-f2q-s-01.md, stream_f2q_s_v1.py and w1/review-f2q-s-clarification-01.md. For the larger count and length quantifiers use batch-v1.md Q with the exact F2Q control, grid slots given by F2Q-S transition counts, discrepancy at most \(Q T2^{-k}\) per grid point before division by the common slot envelope. Both calibrating distributions are efficient. No carry argument or DLWE-B assumption is used.

## Reopening rules

A new alphabet, weight, position promise, noise family or observation interface requires a new comparison. Changes to the coefficient bijection reopen C1 decoder, tilt and probe dependents. Changes to source ranking or retained state reopen C1R, C1-small and F2Q-S. Changes to sign ordering reopen all signed claims. Changes to coin access, readable output, write order, message framing or private transcripts require checking the exact affected resource lemma. All tape controls test efficient unchanged programs with sufficiently long joint replacement tapes. The full word games disclose neither machine state nor randomness. Counterexamples in [decisions](decisions.md) stay in force. Raw deterministic checks establish their stated finite equalities only.


## Cut refinements from the second review

* C1-order O2b plus free pivots on the larger side → [occupancy refinement and upper constructions](../../experiments/20261213-quadratic-lwe-bridges/w3/17-C1-order-profile.md). With \(p\le h=o(n)\), the optimal state plus past replies at a prescribed cut whose smaller side is h has value \(h\log_2(n/h)+O(h)\) in the stated two-sided threshold sense. Read the A displacement there as u of L1, not its scalar v. W1 gives a different late repair and W3 uses reserved anchors. Both are analytic algorithms. [Root audit](../../experiments/20261213-quadratic-lwe-bridges/coordinator/audit-endcuts-v1.md) checks both proofs.
* F2Q-O plus parity and the last untouched column → [near-full statistical peak](../../experiments/20261213-quadratic-lwe-bridges/w2/order-peak-01.md). This uses a union over all fixed cuts in a common run. Exact column-first generation for r=o(n) rules out extending that peak conclusion to all lengths.
* These order results use a common output rule. Each indexed literal is written once. The adaptive writing sequence is private, any readback or feedback is charged, and a helper can return at most the counted bits under unambiguous framing. In the baseline streaming interface this budget is zero. Only the chronological comparisons are used as premises of the original GQ results.
