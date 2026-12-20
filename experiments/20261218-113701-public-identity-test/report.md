# Does one random rewrite stay hidden?

**Verdict — inconclusive for the proposed cubic walk. Reject every schedule
through M²/32.** The [proof and experiments](proof.pdf) concern the specific
[public eight-gate game](../20261218-110716-four-gate-hybrids/proof.pdf).
There is a computer-assisted asymptotic obstruction for short schedules and
a reproducible finite signal for a selected edit. Neither refutes the proposed
full cubic schedule at κ = n⁴. Independent proof review is pending.

## What was tested

All ordinary Toffolis with distinct target and unordered positive controls are
allowed on n wires. Products act rightmost first. The public context P,Q has
combined length κ−8. H is uniform on the J ordered eight-gate identities.
H′ results from one uniform four-letter conditional update of H, with a
uniform start among its five windows, including all ways of retaining the
old product. The output is the ordered executable word of length M = 2κ.
The tests distinguish (H,Scr(P H Q)) from (H,Scr(P H′ Q)), with P,Q known.
Scr appends κ copies of T(0,1→2). Each attempt holds with probability 1/2,
else uniformly chooses a nonwrapping window among M−3 and resamples four
gates uniformly at the old product, including the old block. No gate noise,
burn-in, thinning or release of the trajectory. The intended length is n⁴
for even n ≥ 26 and the duration is M³. The desired bound for every
nonuniform polynomial-size test and every context is 2^(−κ^α) for some
fixed α > 0 and all sufficiently large n.

We simulated uncapped unbiased integer sampling under the usual independent
random-bit model using seeded mt19937_64. The capped integer implementation
of the proposal differs by at most (2t+O(1))2^(−κ²) in TV per world.
Template draws implement the same conditional law. The empirical runs do
not establish security of any generator or indistinguishability.

## The asymptotic test

**Proved by the author argument with a finite enumeration dependency.**
For any t ≤ M²/32, there exist public contexts and polynomial-size nonuniform
tests with inverse-polynomial advantage at the intended length κ = n⁴.

Track a single gate a. For each of the first d = n(n−1)(n−2)/2 prefix cuts
take the sign (−1) raised to the count of a. Average these d signs. Under
a uniform independent word this statistic has variance approaching 0.38075.
Its one-step energy is O(1/(M n⁵)). The key finite input is that a uniform
four-letter word can change its vector of gate-count parities only on
a set of probability O(n⁻⁵). The census exhausts the equality patterns
of twelve wire indices and certifies all ambient wire counts at once.

Begin instead with U U⁻¹ followed by eight equal gates and the prescribed
padding, where U consists of (κ−8)/2 independent gates. A coupling from
the left agrees with the independent word until differences propagate
from the right. At t ≤ M²/32 the failure probability is exp(−Ω(M)).
The resulting covariance gives a constant-range test for two fixed U's.
Both starts are identity words. They are connected in polynomially many
literal four-gate edits by sliding out the middle equal pairs. The
eight-slot conversion and the public H threshold argument turn this gap
into an inverse-polynomial distinguishing advantage. This is an existence
argument with nonuniform advice, as permitted by the assumption.

**Where the proof stops.** At M³ the boundary propagation estimate is
vacuous. The energy bound also loses its useful scale. In particular,
substituting M³ into the quadratic proof does not give a security result
in either direction. The finite bound records in [results.jsonl](results.jsonl)
are numerical evaluations of the analytic expressions, not simulations.

## Actual uniform public identities

The cycle context at zero-based slot j outside H starts with the gate
T(0, 1+j mod (n−1) → 1+(j+1) mod (n−1)), with residues taken before
adding one. H begins at slot zero except in the middle rows, where it
begins at κ/2−4. The table shows signed acceptance differences.

| Wires n | κ | Attempts | Trials | First letter matches | Uniform aligned position matches |
|---:|---:|---:|---:|---:|---:|
| 26 | 456,976 | M | 4,096 | +0.09814 | +0.09821 |
| 26 | 456,976 | 8M | 4,096 | +0.00830 | +0.00354 |
| 26 | 26 | M³ | 4,096 | 0.00000 | −0.00003 |
| 12 | 26 middle | M³ | 2,048 | 0.00000 | −0.00031 |
| 4 | 256 | M³ | 192 | +0.00521 | −0.00781 |
| 4 | 32 | M³ | 16,384 | +0.00006 | +0.00006 |
| 5 | 24 middle | M³ | 8,192 | −0.00134 | −0.00082 |
| 3 | 82 | M³ | 512 | +0.00586 | +0.01147 |

At n=26 and κ=456,976, the first-letter paired standard errors are
0.00507 and 0.00195. At n=κ=26 only two of 4,096 outputs matched the first
letter in each world. A zero observed difference gives no useful assurance
against rare challenges. None of the four simple features gave convincing
evidence of leakage at the reduced cubic settings. The 4-wire row with
κ=256 follows the n⁴ rule outside the assumed wire range. The 3-wire row
rounds κ up to an even value. The actual minimum cubic schedule is
763,431,653,293,457,408 attempts per trajectory. It was not run.

**Pairing.** Generate a uniform H and its update V. Generate Y from P H Q
once. For a test f, record f(H,Y)−f(V,Y). Since the joint distribution of
(H,V) is symmetric, (V,Y) has exactly the second challenge law. This uses
both potential public labels only in the estimator. The distinguisher sees
a single public label. No independent-arm standard error is used here.

**Actual length at early checkpoints.** The prefix implementation generates
every attempt location in reverse chronological order. Retain active windows
which meet the current required prefix, initially eight slots, enlarging it
to include all four gates. Resample these windows chronologically. This gives
the exact marginal for the tests without generating irrelevant output slots.
No deterministic cutoff is used. It still costs O(t) location draws.

## Selected edit with a surviving signal

With zero-based wire labels let

    A = T(3,4→5)      C = T(6,5→7)
    E = T(3,4→8)      D = T(6,8→7).

ACAC and EDED both toggle wire 7 by x₃ x₄ x₆. For the selected test place
one of these words at the left end, then four copies of T(0,1→2), then
the cycle gates at slots 8 through κ−9, then eight copies of T(0,1→2).
Finally apply Scr including its full additional padding. Accept when A or C
appears anywhere in the output. This is an efficient syntax test under
identical all-state functionality.

The exploratory cycle test produced 45 versus 7 hits in 256 per arm.
We froze the test and used disjoint seeds for the following checks, with
n=26 and t=M³ in every row. The first is the primary replication.

| κ | Trials per arm | ACAC hits | EDED hits | Gap | One-sided Fisher p |
|---:|---:|---:|---:|---:|---:|
| 26 | 2,048 | 379 | 53 | +0.15918 | 2.15 × 10⁻⁶⁸ |
| 40 | 256 | 31 | 8 | +0.08984 | 0.000085 |
| 52 | 512 | 21 | 17 | +0.00781 | 0.31 |

The primary result is 57.96% balanced classification accuracy. The conservative
two-sided 95% Hoeffding interval for the gap is [0.11674, 0.20162] under
independent trials. The 52-gate result is inconclusive. The lengths and the
contexts change together. No decay law is inferred.

**Limits of the transfer.** The selected comparison has a nonidentity
endpoint. At κ=26 the proof converts an advantage δ to at least
δ / (66 × 110 × d³ × J) for some public-game test. The primary lower
confidence endpoint would give only about 1.17 × 10⁻³⁴ at those reduced
dimensions. The 15.92-point gap is a selected-edit observation. Experiments
with the two alternative words explicitly completed to eight-letter
identities also had little signal at cubic time. All six exploratory tests,
including these controls, remain in [selected.jsonl](selected.jsonl).

Sign, cycle type, fixed points, support and endpoint characters agree by
construction in both challenge worlds. Exhaustive meet-in-the-middle search
on histories has exponential naive cost at the proposed times. The chosen
test reads only the resulting gate list. The next unresolved question is
whether any such statistic retains inverse-polynomial signal past both
the onset of padding influence and the time scale of parity changes.

## Exact sampler and validation

The dense implementation groups all four-letter words by truth table.
For larger n, [pattern.hpp](pattern.hpp) groups templates by canonical
algebraic normal forms. For a product with a active wires and h
automorphisms, a template using r wires and b double introductions contributes

    h (n−a)_(r−a) / 2^b

to the fixed labeled product's number of implementations, where (n)_r is
the falling factorial. Choose a template proportionally, a uniform alignment
of active wires and uniform distinct inactive wires. The order of introducing
two fresh controls has weight 1/2 per introduction. The completeness
argument is in §2 of the proof. To draw H, weight each product by the
square of its number of implementations. Then draw two independent halves
with this common product and reverse the second. Choosing the first half
uniformly would bias H.

| n | Four-letter words directly checked | Number of eight-gate identities |
|---:|---:|---:|
| 3 | 81 | 675 |
| 4 | 20,736 | 451,128 |
| 5 | 810,000 | 23,091,420 |
| 26 | 94,249 wire patterns | 288,836,104,166,235,600 |

The [audit](audit.jsonl) checked direct fiber sizes for all small words,
207,937 local comparisons at n=26 and active supports on 12,401,896
truth-table assignments. Whole-word checks covered all states at n ≤ 10
and 16 deterministic states above that threshold. All-state preservation
at large n rests on the local rule. A second build with undefined-behavior
checks and library assertions reproduced the census and audit byte for byte.
No transposition sampler or manuscript was changed. The historical project
guide predates the focused [project map](../../PROJECT_MAP.md) updates.
The argument uses no mixing claim for the transposition model.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Separate check | Action |
|---|---|---|---|---|---|
| Parity changes are rare on independent blocks | Proved by finite reduction | Exhaustive template computation | Lemma 2 and census | Local truth tables and second build | Keep for review |
| Hiding at t ≤ M²/32 for κ=n⁴ | Refuted | Nonuniform game, Lemma 2 | Theorem 1 | Energy and coupling scales in results | Reject |
| Chosen edit at n=κ=26 and t=M³ leaks | Empirical | Independent seeded runs | 379 vs 53 | Four fresh seeds, separate sensitivity rows | Keep scoped |
| Public challenge at t=M³ and κ=n⁴ | Unresolved | All sufficiently large even n | Full-duration tests outside the regime | Shorter duration at true length | Inconclusive |

## Reproduction

Run in this directory at starting commit f6918c46e048339aa330fb67e978da69df5bcb6e
with g++ 15.2.0, C++20, Python 3.14.4 and no external libraries. TeX Live
2025 builds the PDF. Shell scripts list every seed and invocation. The
independent repetitions run in four or six local processes.

```sh
bash verify.sh
bash trials.sh
bash pattern_trials.sh
bash prefix.sh
bash explore.sh
bash repeat.sh
bash longer.sh
python3 -B summarize.py > results.jsonl
bash build.sh
```

For the additional verification build use each of census and audit as f.

```sh
for f in census audit; do
  g++ -std=c++20 -O2 -D_GLIBCXX_ASSERTIONS -fsanitize=undefined -fno-sanitize-recover=all "$f.cpp" -o "/tmp/san-$f-1218"
  "/tmp/san-$f-1218" > "/tmp/san-$f-1218.jsonl"
  cmp "$f.jsonl" "/tmp/san-$f-1218.jsonl"
done
```

Raw walk arrays give t then (sum of paired differences, sum of squares,
sum of first-world values) for each of first, aligned, all position pairs,
and adjacent pairs, then the number of nontrivial initial edits. The four
normalizations are 1, 8, 64 and 7. Summary feature arrays give the two
rates, signed gap and paired standard error. Selected arrays give t and
both hit counts. Seeds, trials, dimensions and source hashes are in the
raw and summary files. Snapshots within a row share a trajectory.
[File inventory including pre-existing changes](changed-files.md).
