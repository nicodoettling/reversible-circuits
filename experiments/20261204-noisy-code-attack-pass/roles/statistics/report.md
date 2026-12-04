# Statistical attack report

Status: **empirical negative result for the specified tests**, with strong
finite-size attacks retained. No general efficient refutation was found.
This does not validate the proposed assumption or establish security.

The role started work at 2026-12-04 10:33:49 UTC during the parent's dedicated
pass beginning 10:33:34 UTC. The final audit completed at 10:53:59 UTC, after the minimum
window. `run_manifest.json` records every command and exit state. There are
98 experiment records and 400 simultaneous analysis entries; all experiment
commands exited successfully, and no jobs remain active or stopped.

## Exact experiment and adversarial interface

The public encoder has n wires and exactly n^3 gates. Each gate type is chosen
uniformly from NOT, CNOT, Toffoli, then its valid placement is uniform within
type, as implemented in the coordinator's `core.py`. This is not uniform over
the union of all individual NCT gates. The secret consists of
k=floor(n/4) uniform bits, padded with n-k zeros. The real challenge is

`y=U(s,0) XOR e`, with independent `e_i~Bernoulli(1/16)`;

the null challenge is uniform n bits. The entire U is available. Training
samples are generated publicly from U and independently drawn secrets/errors;
no challenge secret is exposed. Holdout seeds differ from training seeds.
The code uses Python 3.12.3 and the standard library only, with deterministic
recorded PRNG seeds. This is finite empirical testing, not a proof about true
random sampling or an asymptotic security theorem.

## Attacks implemented

1. **Selected Fourier parity.** Search coordinate, pair, and sampled triple
   parity coefficients in training data, orient the best coefficient using
   training only, then evaluate its real-minus-null decision-rate difference
   on independent holdout. Repeat in inverse-U coordinates. Full per-position
   and degree-family results are in `target_results.jsonl` and the controls.
2. **Weighted Fourier classifier.** Estimate all degree-at-most-three
   coefficients; retain the 64, 256, 1024, or 4096 largest training weights;
   classify with the fixed rule `score>0`. The score is a weighted sum of
   parity signs. We also tested every one of the 147,536 degree-at-most-three
   features at n=96. AUC and normal z-scores are descriptive diagnostics;
   neither is used to infer significance after feature selection.
3. **Inverse statistics excluding exact membership.** Remove samples whose
   inverse has zero frozen suffix, in both training and holdout, and repeat
   the weighted classifier. Separately compare the conditional suffix-weight
   histogram with a binomial distribution conditioned to be nonzero. This
   tests for additional signal beyond the known zero-error spike.
4. **Intermediate circuit bases.** Partially invert U at twelve fixed
   remaining-prefix lengths, ranging from zero to n^3 gates. Search one
   parity over all those stages using training only, then evaluate that
   selected test on holdout. The report does not select a stage by its
   holdout result.
5. **Radius-one neighborhood statistic.** Evaluate U^-1 on y and all its
   single-bit neighbors; measure the minimum frozen-suffix Hamming weight.
   The exact-zero event includes the known success at noise weight at most
   one. Exclude that event and compare the remaining minimum-weight
   distributions in the real and null worlds.

## Coverage and findings

The baseline contains three circuits each at n=24,32,48,64,96,128, with 8192
training and 8192 holdout observations in each world. The weighted classifier
uses three circuits each at n=48,64,96,128 and 32768 observations per world
and split. Higher-sample runs use two new circuits each at n=96,128, with
1,048,576 training observations per world and 131,072 holdout observations
per world. The all-feature n=96 run uses another new circuit and the same
larger counts. Every circuit/sample seed and circuit SHA-256 fingerprint is
in its result record.

| Attack | Observed result | Interpretation |
| --- | --- | --- |
| Raw degree 1--3 parity, n24/32 | Strong repeatable heldout bias | Finite small secret spaces are distinguishable |
| Weighted raw classifier, n64 | The 4096-feature versions give about .04 heldout advantage | Retain as a finite-size attack; k=16 is small |
| Raw/inverse weighted classifiers, n96/128 | No decision-rate difference survives simultaneous bounds | Limited negative evidence for these tests |
| All 147,536 low-degree features, n96 | Holdout advantage .0047836 | Below the simultaneous radius, about .0093 |
| Exact inverse membership | Positive counts tracking `(15/16)^n` | Known exponentially small asymptotic advantage |
| Inverse weight, conditioned nonzero | No simultaneous binomial rejection | No additional histogram signal detected |
| Partially inverted parity search | No n96/128 signal survives bounds | No advantageous intermediate basis found |
| Radius-one minimum weight, conditioned nonzero | No simultaneous distribution rejection | No graded signal beyond exact local hits detected |

The high-sample circuit-level values are reported in
`highsample_classifier_results.jsonl`; no result is pooled across circuits
to hide a negative circuit. `simultaneous_analysis.jsonl` contains the exact
interval for every reported decision-rate difference and every conditional
distribution comparison.

Identity encoders, 4n-gate shallow encoders, and noiseless encoders were tested
at n=32,64,96 with two circuit seeds each. They produce the expected strong
signals; noiseless inverse membership succeeds on all holdout observations.
Uniform-vs-uniform placebos were tested for parity selection, weighted
classifiers, and intermediate-basis selection. These provide a check against
mistaking training maxima for holdout evidence.

## Uncertainty and multiple comparisons

We reserved a conservative budget of 1024 tests before the final runs
completed; the final analysis remains below that budget. If p_R and p_U are
the true success probabilities of a fixed, training-selected binary test and
the independent holdout counts are N_R,N_U, Hoeffding gives the simultaneous
radius

`sqrt((1/N_R+1/N_U)*log(2*1024/.05)/2)`

for the empirical difference. A union bound covers the whole reported family
without assuming independence between tests. In particular dependence caused
by reusing the same circuit or the same holdout set across feature counts
does not invalidate the bound. Approximately, the radius is .0186 at
32768 observations per world, and .0093 at 131072 observations per world.
Conditional inverse tests use their actual retained sample counts.

For conditional histogram checks, DKW bounds the empirical CDF uniformly.
The two-sample neighborhood comparison adds one DKW radius for each world,
splitting the error allowance between them. The 1024-test budget covers
these checks too. These bounds are deliberately conservative. Failure to
reject is not evidence that the underlying distributions are equal.

## Finite-size signals and the asymptotic limitation

The zero-error event has probability `(15/16)^n`; inversion then detects the
padded codeword. This gives a genuine polynomial-time test at every n, whose
guaranteed advantage contribution, after subtracting the uniform false-positive
probability, is exponentially small in n. Radius-one neighborhoods similarly
include all errors of weight at most one, of mass
`(15/16)^n*(1+n/15)`. These lower bounds alone do not supply nonnegligible
asymptotic advantage or upper-bound every possible source of signal. At the
tested small n these probabilities can be large;
they must not be presented as evidence that a finite implementation is safe.

Small-code Fourier fluctuations also have a useful separate reference model.
For a uniformly selected subset C of size M=2^k in a space of size N=2^n,
the second moment of any nontrivial clean Fourier coefficient is
`(N-M)/(M*(N-1))`, by sampling without replacement from equal numbers of
plus/minus character values. Output noise multiplies a weight-j coefficient
by `(7/8)^j`. Thus the expected total squared noisy Fourier coefficient over
degrees one through three is

`(N-M)/(M*(N-1))*sum_{j=1}^3 binom(n,j)*(7/8)^(2j)`.

`random_code_reference.json` evaluates this benchmark. It is **not** a proved
description of our random NCT ensemble. It explains why low-degree finite
signals deserve caution without establishing how their size scales for NCT
circuits. We do not extrapolate empirical disappearance at n96/128 into a
security claim.

## Correctness, reproducibility and boundaries

The coordinator supplied and independently checked scalar versus bit-sliced
core evaluation. This role separately checked its weighted score against a
direct scalar weighted parity sum on 31 vectors, and its neighborhood lifting
and Hamming weights against scalar inversion on 57 vectors. The coordinator
independently reran the score validation. An initial weighted-accumulator
indexing bug was caught before any classifier result was emitted, corrected,
and then checked before all subsequent classifier runs. The run manifest
retains that startup failure as well as successful command exit states.

Exact commands, completed output counts, source hashes and timings appear in
`run_manifest.json`. No installs, commits, pushes, sampler changes, or shared
research-file edits were made by this role. The tested domains are all
compact NCT code distributions; the transposition sampler's odd/even word
boundaries do not apply to these observations.

Untested attacks include unrestricted circuit learning, high-degree Fourier
search beyond the specified feature sets, circuit-specific tensor contraction,
SAT/SMT solving, and sophisticated code decoding. Other workers' decoding and
search results require coordinator synthesis and are not assumed here.

Verdict: **inconclusive about the computational assumption**. Keep the finite
attacks, calibrated controls and precise negative results. Do not promote the
absence of a found n96/128 statistical attack into security.
