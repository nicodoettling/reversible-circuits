# Independent exact short reference and F-CP1 comparison, frozen v1

**Verdict.** Promote the s=15 ordered counts for m=0,…,4 and the exact tiny-length one- and two-output laws of the specified F-CP1-K144. The candidate is distinguishable at both positive even lengths even though parity and the three-letter stack are identically neutral in both worlds at those lengths. The growing-regime conclusions require their own proofs.

The independent reference was frozen without consulting r1's implementation or its raw results. I had seen the statement of the author's all-parameter four-letter classification. The calculation below verifies all unequal classes with concrete points and supplies its own positive proofs, so does not depend on that classification. The coordinator's job-completion notice disclosed the finished independent payload's Z4, probe count, and one-output TV before report writing.

## Exact endpoint certification at the smallest valid s

The point evaluator in k144_short_reference.py uses consecutive little-endian block fields, direct column operations for I,A,B, and row inner products for G following a positional base-K digit sum. All witnesses in short-results.json are valid points of the full model.

Every literal word of length ≤2 was assigned a positive equality certificate. Squares reduce to the empty word. Ordered pairs of distinct gates can exchange when they use different axes and constant coefficients, or when the two off-diagonal products on their common axis vanish. An index mismatch implies that cross term is zero. In addition A²=0, allowing A,A exchanges even when a block index matches. For a common axis, coefficient matrices remain fixed along each line, so the same proof applies to the tested index mismatches involving G. Different-axis constants act independently of one another.

The 15,031 resulting representatives were then separated by their actual outputs on 13 valid input points. An unresolved pair is retained until at least one exact tuple differs; the script aborts if a collision survives its limit. Thus the negative certificates are exact despite the seeded choice of probes. There are 9,324 singleton classes, 5,706 size-two classes and one size-145 class containing the empty word plus the 144 doubles. Positive equalities are backed by the preceding global proofs. Agreement on a finite set of points alone was never used to identify group elements.

Matching a literal prefix with the reverse of a suffix at their shared endpoint counts each ordered bridge once. At lengths 0,1,2,3,4 the respective counts are **1, 0, 144, 0, 52,740**. For m=4 the ideal law comprises 144 constant words, 41,184 nonconstant words with a cyclic adjacent repeat, and 11,412 alternating words on two distinct letters. There are no other shapes.

## Candidate diagnostics

F-CP1 draws the first 112 labels at weight 2/256 each and the remaining 32 at 1/256. At m=2 this gives their doubled words. At m=4 the two-letter path has a single swap location. For a permitted pair the parity of its 16 fair swap offers is uniform. The final rotations and reversals were enumerated with their full multiplicities. The F-CP1 commutation test is the model-binding predicate, which omits some true A,A commutations at shared blocks. Every positive-probability word belongs to the certified ideal support.

| m | ideal support | real support | one-output total variation | two independent outputs, total variation |
|---|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 0 |
| 2 | 144 | 144 | 7/72 | 833/5184 |
| 4 | 52,740 | 52,632 | 575935/2700288 | 139906833196657/486103685529600 |

Both product-law distances are exact. To compute the two-call distance, group ideal words by their candidate mass numerator z, counted by H_z. If C is the common real denominator, Z the ideal support size, sum H_z H_y |zy Z²−C²| over ordered mass classes, then divide by 2(CZ)². The implementation does not allocate the square of the word set.

* The one-word test that the first label is among the first 112 has real probability 7/8 and ideal probability 7/9 at both lengths 2 and 4.
* At m=4 the cyclic-repeat probability is 11921/16384 for the candidate and 1148/1465 for the ideal.
* The two-output literal equality probabilities at m=2 are 15/2048 and 1/144 for real and ideal. At m=4 they are 100437/4294967296 and 1/52740.
* At m=2 and 4 the probabilities of a nonzero letter parity or a nonempty three-letter free stack are exactly zero in both laws. Full per-position marginals, word-shape counts, and candidate weight histograms appear in the machine-readable results. Fixed tiny m supports no extrapolation of the observed distances to m=36s.

| candidate | target | identity | component issue | exact diagnostics | verdict |
|---|---|---|---|---|---|
| F-CP1-K144 | global literal counting bridge | every supported short word is certified | Hurwitz components are outside this gate model and candidate | matched probabilities and distances above | reject exact uniformity at m=2,4 |

## Reproduction and provenance

* Model M1, s=15, λ=270, rightmost-first action. No approximation or inaccessible table was used. Seeded probe streams 14428 and 451144 affect certificate selection only.
* Source head 72ff6e626d0b10815459607c0e87a0bd163f15c9. Python 3.14.4, standard library only. Payload command from this role directory is `python3 k144_short_reference.py`. The coordinator ran it once through the sealed 60-second, 400-MiB campaign helper. Recorded payload CPU time 0.423 s.
* A pre-execution draft had child-set resource limits and a standalone timeout in its metadata. These were removed before the only run so the helper owned all limits. The exact executed script SHA-256 is a5fe6f9041a256f2c0451eda6edb483670902e81adfe90b607c5ee35199beb2b. The raw result SHA-256 is 2b2618dc881adeacf4d739fe85c7292643fd9b940fad6e0b4bdad154fcf2054f.
* The frozen plan, exact source, raw output and this report reside in the r3 role directory. Frozen 2026-11-28 16:27 UTC.
