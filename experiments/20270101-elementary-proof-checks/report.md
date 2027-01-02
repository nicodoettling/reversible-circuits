# Finite checks of the elementary arguments

**Keep for review.** These deterministic checks accompany the [editorial revision](../../notes/20270101-manuscript-review/plan.md). The proofs in Sections 4, 10, 32 and 33 carry the mathematical claims. The checks can expose mistakes at the stated sizes.

The [plan](plan.md) records the source revision, parameters, conventions and command. Run `python3 -B check.py > results.jsonl` with Python 3.14.4 in this directory. The [script](check.py) uses the standard library only. There are no seeds. See [raw results](results.jsonl).

| Calculation | Independent check | Outcome |
|---|---|---|
| Tours in (10.1) | Enumerate literal words, trace each paired end, delete the first eligible edge each time and match the deleted ends as parentheses | 4,341 identity words with 4,446 nonempty components and 11,526 deletions passed. The counts include 27, 120 and 3,936 at the three requested small fibers. |
| Cycle recurrence in (32.1) | Multiply the polynomials, divide by partial sums and compare with the sum over actual swaps | All 5,912 permutations through degree seven passed. |
| Pointwise error in (10.7) and the proof of (33.6) | Iterate integer endpoint counts from identity and check both finite upper sums before exponential estimates | All 360 degree and time combinations passed, including both parities. |
| Subset step in (33.7) | Compare each inclusion indicator with direct counting of all swaps | 13,272 tests passed. |
| Centered functions in (33.8) through (33.10) | Compute ranks and slot traces on tuples. Compare sums over arrays with the projection identity. | All 15,939 ordered pairs of specified position and value tuples passed for the chosen coefficient at each size. For six labels and three slots the centered space had dimension 47 and the image had rank 381. |

The tuple test uses alternating differences built from distinct pairs. For each size it checks the dimension by computing ranks of both the centering constraints and a spanning list of differences modulo 1009. These ranks add to the number of tuples. The two lower bounds therefore give equality over the rationals, since the differences satisfy the constraints over the integers. Slot traces are read modulo 1009. An integer trace here has absolute value at most 47. As a cross-check, (33.8) gives the trace of a reordering on all tuples as the sum over invariant subsets of slots of the centered traces. Inclusion and exclusion on the cycles of the reordering gives the formula used in the code.

Averaging simultaneous reorderings is a projection. Its trace, the average of squared slot traces, is the dimension of its range. The rank calculation stops when it attains that upper bound. The separate conditional-sum check fixes one symmetrized product of two differences at each size and evaluates every pair of tuples. It does not enumerate every possible coefficient. The tour test checks a deterministic deletion order. It does not check all possible orders.

A preliminary version of the row reduction used the old list iterator after replacing a row. The identity-trace check detected this at four labels and two slots. The corrected loop reads each pivot from the updated row. All outputs were regenerated. This was an implementation error in the diagnostic.

No asymptotic mixing bound or security claim follows from the numerical tests.

## Additional counts

Run `python3 -B counts.py > counts.jsonl` in the same environment. The [second script](counts.py) compares independent enumeration against the [displayed values](counts.jsonl).

| Calculation | Independent check | Outcome |
|---|---|---|
| Outer gates in (20.5) | Form the allowed pairs from the product and complete squares over exact fractions | All three minimal endpoint types give the displayed rows and all ten positive coefficients. |
| Return probabilities in (26.15) | Reconstruct the weights from the required initial return counts and check the remaining counts through 60 swaps | All weights in degrees 2 to 7 were nonnegative, summed to one and predicted all 124 further even moments. |
| Coefficients in (35.6) | Compare the formula, evaluated by finite differences with rational arithmetic, to the full right-swap recurrence | All 53,217 counts at degrees 1 through 7 and lengths 0 to 8 agreed, including impossible endpoints. |

The first run of the second script caught two miscopied binary rows in the new four-cycle table. Reconstructing the rows directly from the three-gate product agreed with the original archived matrix. Both the manuscript table and the check fixture now use those rows. This affected the new transcription only.

## Normalization and examples

The final nine rows of [counts.jsonl](counts.jsonl) cover the following checks, also produced by `counts.py`.

* We recovered connected counts by subtracting words with a proper component at the first label from the full counts. This check is independent of the recurrence in the main text. All 102 instances of (12.2) for two through seven labels and zero through 16 gates agree. The 119 checks of the colored-word formula in (36.1) include the extra one-label base case. The minimum-length counts agree through seven labels. This checks cardinalities, without verifying either algorithm of the bijection.
* The example in Section 2 has stationary mass 1/9, outgoing flow 1/27 and variance ratio 3/8. This upper bound uses one indicator. The test makes no claim to compute the smallest possible ratio.
* All three six-gate lists in Section 39 evaluate to the identity.

## Star words in Section 4

The [direct star calculation](stars.py) and [raw results](stars.jsonl) cover degrees 1 through 7 with the last label fixed as the center. Run `python3 -B stars.py > stars.jsonl`. A table indexed by the permutation and a bit mask of used leaves counts all prefixes by appending one swap. The full mask tests (4.6) and summing over all masks tests (4.7). All 201,042 comparisons agreed for lengths zero through 16. The test includes a fixed center, omitted leaves and the one-label convention. The algebraic proof in the paper still needs independent review.
