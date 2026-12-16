# A fixed-length walk with logarithmic work per step

**Keep the construction for independent review.** The proof is
[Section 35, Theorem 35.1 and Proposition 35.3](../../papers/transposition_identity_samplers/sections/logarithmic_walk.tex).
The [PDF](../../papers/transposition_identity_samplers/main.pdf#page=140)
has the proof from page 140. This is a single-session author argument.

## What is uniform

Use ordered transpositions on N explicit labels and rightmost-first products.
For every even m the stationary display is exactly uniform on the full
identity fiber. At long lengths any feasible product works. The augmented
chain is Markov. It retains an active word while constructing a candidate
out of view. A single pointer exchange can change all m letters. This
escapes the hypothesis of the fractional edit obstruction in Section 27.

After polynomial space allocation, each step costs O(log(N+m)) bit
operations in the random-access model, hence O(log N) for polynomial m.
Memory, setup, full proposal time and copying the display are separate costs.
The solution is polynomial in explicit N and m in the fast ranges. A
polynomial in N need not be polynomial in the number of wires.

| Fixed length | Bound on worst-start mixing at fixed accuracy | Mechanism |
| --- | --- | --- |
| Even m up to c N^(2/3)(ln N)^(4/3), fixed c below c_* ≈ 0.30833 | Polynomial | Section 26 sparse width bound and a clock |
| m at least M_N, any feasible endpoint | Polynomial | Sorted transfers including all exceptional histories |
| Remaining even identity lengths | poly(N,m) exp(O(sqrt(m/ln N))) | Padded component cutoff and streaming counts |

The upper threshold is at most (7/2) N ln N + O(N ln ln N). It is
sufficient, with large finite constants. The schedule rounded up to
even lengths gives 82, 118, 272, 606, 1320, 2840 at N equal to
3, 4, 8, 16, 32, 64 respectively. Section 33 has the sharper leading
constant 1 for an expected-time draw. Its rare branches can be expensive.
Section 28 supplies a genuine two-gate polynomial mixing theorem from a
much larger length. The earlier conditional connectivity summary in
AGENTS.md predates these proofs.

## Construction and checks

**Proved by the author.** In [records.py](records.py) a swap across
groups transfers one position and its old label to the larger group.
A tagged hold supplies the missing possible insertion. The public
information and endpoint recover the tape uniquely. The factor
N! divided by the product of group factorials converts the count of
transfer choices to its independent symbol weight. The potential in
(LW.2) upper bounds the required suffix widths. Floors leave rejected
indices without discarding any tape. Each word has exactly
binom(T,m) N^(2(T-m)) valid indices. Invalidity leaves the display alone.

The cutoff in [stream.py](stream.py) is chosen before seeing the state.
Above it use the greedy tree index. Below it compute exact connected
counts by (LW.6–7). The marked series bound has to control the padded
description count, including invalid descriptions. Only then can one
guarantee validity at least 1/4. The determinant and finite differences
can be streamed even when a partition table would exceed polynomial
space. The last-letter recursion only follows selected children.

The half-lazy reversible clock in [walk.py](walk.py) takes one forward
or backward Boolean operation, proposes a rank bit change at the start
or interchanges valid buffers at the end, each with attempted probability
1/8. Excess choices hold. This extends the clock of Section 29 to equal
representation counts and long computations. A directed alternative
starts a trial after a run of heads and erases the unused buffer on a
fixed schedule. Its mixing bound is O(J/p) at fixed accuracy for J
productive steps per attempt and valid fraction p. The Boolean truth
table compiler here is an exponential small-instance test fixture.
The uniform polynomial-space compilation in the theorem is a proof
construction. The Python macro-decoders by themselves use large integers.

[serial.py](serial.py) implements the variable-duration directed version
directly for sorted transfers. Precompute rounded limb coefficients as
in Proposition 35.3, retaining the exact integer widths. One call to
step tosses a holding coin and can advance one small operation. No
full-rank comparison, clearing of a word or inverse circuit runs in one
step. Rejection may finish early. Cleanup takes the same number of
productive steps for all outcomes. The worst-case mixing bound for
this variant is O(J² + J/p) at fixed accuracy, using the maximum J.
The reference illustrates the bit model. It has substantial polynomial
overhead and is not a real-time guarantee for the Python interpreter.

For example, run this code in the experiment directory. The explicit
seed is for reproduction. A successful decision for the first fresh
trial that passes is an exact draw under independent fair bits.
Stopping on a profile change instead would bias the sample.

```python
from random import Random
from records import Records
from serial import Tables, Walk

n, m = 3, 82
table = Tables(Records(n, m))
walk = Walk(table, range(n), [(0, 1)] * m, Random(71))
while walk.step() is not True:
    pass
word = tuple(walk.active)
```

**Exact finite checks and empirical timing.** See the [run manifest](run_manifest.md).
All three logs replay deterministically.

candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict
--- | --- | --- | --- | --- | ---
Sorted transfers | fixed product | yes on identity cases | yes on identity | exhaustive public leaves, endpoint inverses, 7,184 shape and suffix checks, limb widths | keep
Streamed cutoff | fixed identity | yes | yes | all words through S4 length six, all endpoints at those sizes for counts, forced invalid ranks | keep
Reversible and directed clocks | uniform display | yes | yes | exact full balance and uniform projection with one or two ranks per word | keep
Serial early rejection | fixed product | yes on identity cases | yes | decoded a selected rank for each of 3,936 S4 length-six words, finite variable timing test | keep
Cleanup lasting longer for slow accepted words | uniform display | yes | yes | unequal occupation in the four-branch test | reject

The exact S3 length-two clock tests had 216 and 375 states with one rank
per word, and 2,256 and 2,658 with two ranks per word. In the separate
four-branch duration test, three valid preparations took 1,276, 1,502,
2,944 ticks and a rejection took 783. Fixed cleanup of 51 ticks yielded
display weights (6713, 6713, 6713). Adding the preparation duration
again after each decision gave (11324, 12002, 16328). This tests an
abstract variable-duration chain using measured times.

The serial S3 length-82 runs took 19, 38 and 19 trials, or 5.91, 10.88
and 5.49 million lazy ticks to first success. The switches changed 54,
47 and 55 slots. A separate seed in the reversible tiny-circuit test
made zero switches in 200,000 steps. These observations indicate costs
of the prototypes and establish no asymptotic rates.

## Open step

The first missing polynomial estimate in this approach is an efficient
decoder for the connected endpoints encountered below the cutoff
in (LW.5), or another proposal with comparable valid mass. For example
the finite cutoff at N=256,m=60 still takes the maximum possible value
31. A high acceptance probability alone gives no time guarantee.
All-length polynomial mixing and the intermediate behavior of literal
two-gate dynamics remain unresolved.
