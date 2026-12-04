# Dedicated attack pass: public noisy NCT codes

**Final verdict: inconclusive about the computational assumption; keep only
for further attack investigation.** The conjecture remains unresolved.
Finite attacks and generic distinguishing bounds are established;
absence of a stronger discovered attack is not security evidence beyond the
explicitly tested families and resource budgets.

## 1. Frozen experiment and interpretation

For n>=4, k=floor(n/4), choose exactly n^3 independent NOT/CNOT/Toffoli
gates, type uniform and valid placement uniform within type. Controls of
Toffoli are unordered. Apply the public list U chronologically. Real samples
are y=U(s,0^(n-k)) XOR e, with fresh uniform k-bit s and independent
Bernoulli(1/16) errors; null samples are independent uniform n-bit vectors.
The entire U is public in both worlds. No secret compiler, gate history or
fault transcript is supplied. Canonical NOT translation T_y is equivalent
to publishing y. No sampler kernel was changed or tested here.

This is the exact ALT-NCT-CODE ensemble. Identity, CNOT-only, shallow and
noiseless cases are controls, not replacements for the target ensemble.
All asymptotic costs use n, not the permutation-domain size N=2^n.
Fresh independently seeded challenge batches distinguish public-circuit
variation from within-circuit sampling; seeded Python RNG provides
reproducibility, not a cryptographic implementation.

The first unproved statement remains the original classical PPT decision
indistinguishability conjecture. No reduction from LPN, random permutations,
transposition mixing, or local-search difficulty is proved. Exact finite
decoding success does not refute an asymptotic assumption when its cost is
exponential. Conversely, failed heuristics do not validate that assumption.

## 2. A proved generic attack and its concrete implications

Let C={U(s,0):s in {0,1}^k}, and V(n,r)=sum_{j=0}^r binom(n,j).
For any public reversible U, enumerate all masks f of weight at most r and
accept y if U^-1(y XOR f) has zero padded suffix. This is precisely membership
in the Hamming-radius-r neighborhood of C. Consequently

    Pr_real[accept] >= Pr[Bin(n,1/16)<=r],
    Pr_uniform[accept] <= min(1, 2^(k-n) V(n,r)).

**Proof.** The real sample is accepted whenever its actual error is among
the enumerated masks. Since U is bijective, |C|=2^k. A union bound over the
2^k balls, each containing V(n,r) vectors, gives the null bound. Their
difference is a distinguishing-advantage lower bound. No randomness or
mixing property of U is required. The algorithm uses V(n,r) inverse circuit
evaluations per challenge, hence O(n^3 V(n,r)) Boolean gate operations.
Bit slicing improves constants for a batch, not this asymptotic statement.

For every fixed r the algorithm is polynomial in n. In fact its entire
acceptance probability, not merely the displayed guarantee, is exponentially
small asymptotically for **every** U at this code rate and noise level.
To see this, condition on a clean c in C. Accepted errors belong to
S=C XOR c XOR B_r, of size at most 2^k V(n,r). Errors of weight below n/20
have total probability at most exp(-n/800), by the elementary binomial
lower-tail bound with mean n/16 and relative deviation 1/5. Every remaining
individual error has probability at most (15/16)^n 15^(-ceil(n/20)). Hence

    Pr_real[accept] <= exp(-n/800) + V(n,r) 2^(-gamma n),
    gamma = log2(16/15) + log2(15)/20 - 1/4 > 0.0384.

The bound is uniform in c and U. For fixed r, V(n,r) is polynomial, so both
real and null acceptance vanish exponentially. This rules out this particular
fixed-radius test as an asymptotic break; it says nothing about other attacks
or error radii growing fast enough with n. At finite parameters it matters:

| n | k | radius r | inverse candidates | guaranteed real acceptance |
|---:|---:|---:|---:|---:|
| 128 | 32 | 0 | 1 | 0.000258418 |
| 128 | 32 | 2 | 8,257 | 0.0117988 |
| 128 | 32 | 3 | 349,633 | 0.0379374 |
| 512 | 128 | 0 | 1 | 2^(-47.6720) |
| 512 | 128 | 2 | 131,329 | 2^(-38.4040) |

The null bounds are negligible relative to these displayed probabilities.
The n=512 entries are analytic calculations, not completed n=512 benchmarks.
They rule out identifying secret length k with a concrete security guarantee;
any such guarantee must account for both advantage and attack cost.

Boundary checks: r=0 is the public-inverse membership test; eta=0 is accepted
always; eta=1/2 makes real and null identical, with the corresponding lower
bound no larger than the null union bound. n=4 and tiny codes can have
overlapping balls; the union bound remains valid and is capped at one.
For constant total error budget, full error enumeration is polynomial and
decisive. The conjecture instead has expected linear error count.

## 3. Finite attack findings

All jobs have finished or have explicitly recorded intentional stops. The raw
files and role reports preserve each circuit seed, data seed, sample count,
cost, selection rule and control. Reported rates must not be extrapolated
from small toy secrets to asymptotic security.

### Exact and bounded decoding

Full codebook nearest decoding enumerates 2^k codewords. At n=80 it recovered
all 768 held-out secrets across three circuits; a threshold chosen using
separate training samples accepted 760/768 real and 0/768 null samples.
The three total runtimes were approximately 97, 121 and 176 seconds under
concurrent load. These are measurements of an exponential attack, not a
polynomial break or a portable speed benchmark.

At n=96, two independently sampled circuits were decoded by streaming all
16,777,216 codewords. Both recovered 32/32 held-out secrets uniquely, for
64/64 in total. Independently trained thresholds accepted 62/64 real and
0/64 null samples. Each full run took about 541--556 seconds and about
174 MiB peak resident memory. Only the implementation constants and memory
changed; this remains a 2^k search.

Root radius-two tests used three circuits at each n=24,32,48,64,96,128,
with 24 real and 24 null challenges per circuit. Every actual error of
weight at most two was accepted, and no null sample was accepted. Such
small query counts do not estimate tiny tail probabilities accurately;
the proved binomial lower bound is the reliable parameter statement.
The radius-three extension completed three n=96 circuits and one n=128
circuit, each with eight challenges per world. It accepted respectively
1/24 and 0/8 real samples, with no null acceptances. The n=128 case took
about 594 seconds. The command was deliberately stopped with exit 130
while processing its second n=128 circuit; that case and the final scheduled
case have no results. It is not a completed three-seed n=128 benchmark.
The decoding worker separately stopped an overlapping radius-two command
after two n=80 cases. Both partial files remain available and clearly labeled.

Repeated-secret close-pair attacks are a different multi-challenge test:
roughly 2^(k/2) received samples can repeat a secret. The difference of two
outputs sharing a secret has iid error rate 2 eta(1-eta)=15/128. Straight
pair enumeration takes quadratic time in the number of samples. A single
challenge compared with Q self-generated codewords hits its planted secret
with probability at most Q/2^k; it does not gain a birthday exponent.

### Quadratic relations and low-degree statistics

The quadratic test fits GF(2) equations in the features 1,x_i,x_i x_j.
Dimension is D=1+n+binom(n,2). Initial training uses D+128 noiseless samples
generated from the public circuit; independent clean/noisy/null batches
test generalization. Every selected equation is checked against the entire
training row space. At n=48 the apparent training relations failed to
generalize; exhaustive enumeration of all 4,096 codewords gives full rank
D=1,177 for all three circuits. At n=64 and n=96 sampled rows already give
full rank 2,081 and 4,657 respectively, for all three circuits. Thus these
specific codes have no nonzero universal Boolean polynomial equation of
degree at most two. This exact finite fact says nothing about high-degree
relations or approximate low-degree correlations.

At n=24 and n=32 the complete codebook has only 64 and 256 points, so
quadratic constraints exist for elementary dimension reasons. CNOT-only
controls have ranks 37 at n=32 and 137 at n=64, consistent with restrictions
of degree-two polynomials to an 8- or 16-dimensional linear subspace.
These controls establish that the algebraic test detects available structure.

The statistical role ran selected degree-one/two/three parities, sparse
weighted Fourier scores, inverse statistics with exact codeword hits removed,
twelve stages of partial inversion, and radius-one minimum inverse-suffix
weights. At n=64, the 4,096-feature score has held-out advantage
0.0441--0.0497 across three circuits: a genuine finite signal. At n=96/128,
none of the tested statistical signals survives conservative simultaneous
bounds. Larger runs use 1,048,576 training samples and 131,072 holdout samples
per world on two new circuits per size. An additional n=96 score using all
147,536 degree-at-most-three features has advantage 0.00478, within its
approximately 0.0093 simultaneous radius.

The analysis contains 400 entries under a reserved 1,024-test family budget
at level 0.05. Features, signs and stage selection use training only;
classification thresholds are fixed before holdout. Hoeffding bounds apply
to decision-rate differences, and DKW bounds to conditional histograms.
Uniform-vs-uniform placebos are retained. Dependence between tests does not
invalidate the union bound. These statements concern the intended independent
sampling model and tested circuits, not an asymptotic guarantee. The random-
code Fourier reference is explicitly a different ensemble.

### Search and calibration

Secret-space local search, inverse-error search and internal gate-constraint
search are separately tested. Held-out secret-search recovery at n=48 was
18/384 versus 25/384 for matched random search; at n=64 it was 5/384 versus
4/384. Error-space returned-candidate recovery was 82 versus 80 and 30
versus 28 respectively. These observations establish no improvement over
the tested baselines. Zero/one-error events account for much of the recovery.

The initial error-search output recorded whether the true error was visited;
later selected-candidate outputs record whether the returned candidate is
correct. Both files are retained and labeled. No visited-state success is
silently treated as recovery. Internal constraint search pins the input
padding, and every returned candidate is independently forward evaluated.
Reducing an inconsistent assignment's energy alone is not successful decoding.

A separate supervised attack generates its own labeled noisy samples, fits
each secret bit with a weighted score of 64 selected degree-one/two output
parities, then predicts fresh secrets and checks their re-encoded distance.
It uses 16,384 training and 4,096 held-out samples per world and three public
circuits at n=64,96,128. Labels are only used for self-generated training
and retrospective assessment, never for predicting a challenge. Identity
controls accept all 36,864 real samples and only 3/36,864 null samples.
The target attack returns no correct secret and accepts neither real nor
null in the 36,864 trials per world. These are counts for this specific
predictor and threshold, not a bound on every learner. Per-bit counts are descriptive
because different secret bits on the same challenge are correlated.

## 4. Attack coverage and open obligations

Sign, cycle type, fixed points and support of the canonical challenge T_y
collapse to a single exceptional event y=0: every nonzero translation on
{0,1}^n has 2^(n-1) two-cycles, no fixed points and full support. Its sign is
positive for n>=2. Thus these semantic tests add only the exact zero-vector
event; they do not recover hidden faults. The public U has the same marginal
in both worlds. Canonical syntax gives exactly the set of one bits of y;
coordinate and parity tests explicitly use that information. Arbitrary
relations between U and y remain potentially attackable.

Low-degree characters, inverse coordinates, partial inverse stages, codebook
search, error-support enumeration and several local-search objectives were
tested. Optimized SAT/SMT, algebraic solvers, information-set methods,
meet-in-the-middle methods and higher-degree attacks were **not eliminated**.
The environment lacks the relevant external solver packages. The implemented
factor-graph search is an explicit heuristic, not a substitute for testing
those solvers. Quantum attacks were outside the declared classical candidate.

The next level should prioritize stronger decoding/constraint attacks and a
scaling comparison against uniform-linear LPN and suitably matched random-code
controls. Existing shallow controls only show that some easy cases are found;
they do not calibrate every heuristic against the best available attack.
No concrete cryptographic parameters or application are recommended.

## 5. Reproduction and review

The dedicated window begins at 10:33:34.418 UTC on December 4, 2026 and ends
with the last analytic falsification check at 10:54:10.288 UTC, about 20 minutes
36 seconds. This is wall time spent implementing, running, adapting and
auditing attacks, not a sum of parallel CPU times. No earlier design or algebra
time, final map maintenance, or unattended idle wait is counted. The final
large decoding output arrived at 10:53:00.924; the root's radius-three run
was stopped at 10:53:29 after its completed n128 result, and the final interval
was substantive bound checking and artifact audit. Job completion states
and commands are in run_manifest.json. Three workers own independent role
directories. The coordinator audits their scripts and final reports and
retains negative and minority findings in claim_ledger.md.

Coordinator scalar validation compares 1,539 bounded-decoder decisions with
explicit codebooks, repeats 516 scalar/batch forward-inverse checks, and
checks 25 GF(2) rank/kernel cases using a separate low-pivot elimination.
The worker's bounded decoder and streaming nearest primitive were independently
rerun for 2,112 and 512 scalar comparisons; weighted Fourier scores were
rerun against 31 scalar scores. All passed. Exact finite validations can catch
implementation errors; they cannot certify a hardness assumption.
