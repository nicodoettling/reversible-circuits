# Decoding attack report

Status: final analytical and empirical report. Both finite n=96 exhaustive
jobs exited successfully; no worker process remains running. The dedicated
combined pass began at 10:33:34 UTC. The final job exit was observed at
10:53:01 UTC, followed by final analytical and artifact checks through the
20-minute minimum end at 10:53:34 UTC. An additional rounding falsification
check completed after 10:53:50 UTC, so the active audit exceeded 20 minutes.

## Decision

**Reject these toy dimensions as cryptographic parameters. Do not claim an
asymptotic break.** Full public-codebook decoding is already practical through
96 wires in the tested implementation. It recovers the small k=n/4-bit secret
by exponential enumeration. Fixed-radius inverse attacks give substantial
finite-n distinguishing advantages, but their advantage becomes negligible
as n grows with a constant error rate. No polynomial-time attack with
nonnegligible asymptotic advantage was found by this worker.

The target is exactly the frozen public n^3-gate NCT encoder, k=floor(n/4),
uniform secret, and iid Bernoulli(1/16) output noise. All attacks receive the
entire public gate list U and the received vector y. The optional canonical
NOT circuit for y reveals exactly the same information. No hidden compilation
information or secret fault record was supplied.

## Exact decoding: finite success and exponential cost

The first decoder explicitly generates all 2^k codewords and finds the nearest
one for every challenge. Its distance threshold is selected on independent
real and uniform training samples, then frozen before held-out evaluation.
Circuit seeds are 613, 941 and 1249. Each of the following rows aggregates
three independent public circuits, with 128 training and 256 held-out samples
of each class per circuit.

| wires n | codewords 2^k | real accepted / 768 | null accepted / 768 | planted secret recovered / 768 | per-circuit wall seconds |
| --- | ---: | ---: | ---: | ---: | --- |
| 16 | 16 | 721 | 16 | 757 | 0.03 |
| 24 | 64 | 741 | 16 | 763 | 0.06–0.07 |
| 32 | 256 | 762 | 7 | 768 | 0.15–0.16 |
| 48 | 4,096 | 762 | 6 | 767 | 0.65–0.81 |
| 64 | 65,536 | 763 | 0 | 768 | 5.77–5.97 |
| 80 | 1,048,576 | 760 | 0 | 768 | 97.10–175.76 |

Outputs are in exact.jsonl and exact80.jsonl. Times include circuit generation,
codebook construction and training/testing. Larger timing variation reflects
simultaneous jobs and is not an algorithmic scaling measurement.

For n=96, the streaming version enumerates all 16,777,216 secrets in chunks
of 1,048,576. It computes distances in bit slices rather than storing every
output as a Python object. Seed613 completed in 556.10 seconds with peak RSS
178,308 KiB. Of 32 held-out real queries it recovered all 32 planted secrets;
its separately trained threshold accepted 31/32 real and 0/32 uniform queries.
Seed941 also completed the full search. The final n=96 results are:

| circuit seed | real accepted / 32 | uniform accepted / 32 | uniquely recovered secrets / 32 | wall seconds | peak RSS KiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| 613 | 31 | 0 | 32 | 556.10 | 178,308 |
| 941 | 31 | 0 | 32 | 540.56 | 177,848 |

Both jobs used 16 independent training samples of each class and 32 held-out
samples of each class. Chunk progress and final records are in exact96.jsonl
and exact96-second.jsonl. In aggregate, exact recovery succeeded on 64/64
held-out noisy instances; threshold acceptance was 62/64 real versus 0/64 null.

These are complete searches, not truncated searches or heuristic recoveries.
Streaming and big-integer bit slicing lower memory/constants; big-integer
operations act on exponentially many bits over the full search. The total
secret space remains 2^(floor(n/4)). This is not a polynomial algorithm in n.

## Fixed-radius inverse search

For each trial error of weight at most b, invert y+e' and check whether its
last n-k coordinates are zero. With fixed b this uses polynomial time, but
it mainly captures the unusually low-noise instances.

The radius-2 small grid used the same three circuit seeds and 128 real plus
128 uniform fresh challenges per circuit. Aggregated results:

| n | real accepted / 384 | uniform accepted / 384 | exact probability wt(e)<=2 |
| --- | ---: | ---: | ---: |
| 16 | 349 | 17 | 0.925793 |
| 24 | 310 | 0 | 0.813076 |
| 32 | 255 | 0 | 0.676770 |
| 48 | 156 | 0 | 0.415947 |
| 64 | 76 | 0 | 0.228699 |

Raw output bounded2.jsonl also records actual noise weights and candidate
counts. The n=16 case includes one extra acceptance through a different nearby
codeword; it is retained rather than treated as planted-secret recovery.

The worker's separate larger-radius-2 command overlapped the coordinator's
work. It was interrupted deliberately with exit status 130 after completing
the two n=80 cases, each with 128 real and uniform queries. The partial file
bounded-large.jsonl is preserved. It contains no result for n=96 or n=128 and
must not be described as a completed larger-grid experiment. The coordinator
has separately assigned larger-n radius searches.

## Sampled dictionaries and many-challenge birthdays

The sampled-codebook attack chooses a public subset of Q secrets independently
of the fresh challenge, computes their codewords, and tests distance at most
floor(n/8). This threshold is fixed in advance. The grid used n=64,80,96,
seeds613/941, Q in {256,4096,65536,262144,1048576} capped at 2^k, and 512 fresh
real and uniform queries per case (26 cases total). All uniform accept counts
were zero. Secret recovery exactly matched whether the true secret was in
the dictionary; no extra recovery mechanism appeared.

For n=96 and Q=2^20, the two runs accepted 37/512 and 31/512 real challenges,
with no uniform acceptances. Exactly 37 and 31 of their planted secrets were
in the dictionary. This agrees with the generic Q/2^k=1/16 coverage scale.
It does not improve the exponential secret-search dependence.

The birthday test uses a **different, multiple-challenge game**: receive M
independent challenged outputs, all real or all uniform, under one U. Test
whether any pair has distance at most floor(.18n). Equal hidden secrets cancel
their codeword; their difference has iid Ber(15/128) coordinates. With
M approximately 2^(k/2), there is constant probability of a repeated secret.

Each size has three circuit seeds and 24 independent datasets per seed:

| n | challenged outputs M per dataset | real datasets accepted / 72 | uniform datasets accepted / 72 | datasets with a repeated secret / 72 |
| --- | ---: | ---: | ---: | ---: |
| 64 | 256 | 29 | 0 | 31 |
| 80 | 1,024 | 37 | 0 | 38 |
| 96 | 4,096 | 34 | 0 | 34 |

Every accepted real dataset also contained a repeated secret; per-trial
counts are in birthday.jsonl. The saved results establish that co-occurrence,
not a pair-by-pair attribution of every short distance. Small-sample collision frequencies were above
the exact asymptotic probability near0.393 in some rows. A separate 3,000
secret-only datasets per size calibrates this sampling variability in
collision-calibration.jsonl. It is not evidence of an encoder weakness.

The implementation does O(M^2) pair tests; the displayed sample-count birthday
reduction is not a proved corresponding time improvement. In the original
single-challenge game, generating one's own known real samples only hits the
challenge secret with probability about Q/2^k. Collisions among one's own
generated samples do not reveal the class of the unknown challenge. No
single-challenge 2^(k/2)-time break is claimed.

## Analytic concrete-security limitation

For every public reversible U, independently of its gate distribution,
the radius-b predicate has advantage at least

    Pr[Bin(n,1/16)<=b] - 2^(k-n) sum_{j=0}^b binom(n,j).

The proof, sampled-dictionary analogue and birthday bounds are given in
analysis.md. In particular b=0 takes one public inversion and already gives
advantage at least (15/16)^n-2^(k-n). This demonstrates why k is not itself
a concrete security-bit estimate. At n=512,k=128:

| radius b | trial error patterns | generic advantage lower bound, approximately |
| --- | ---: | ---: |
| 0 | 1 | 2^-47.67 |
| 1 | 513 | 2^-42.54 |
| 2 | 131,329 | 2^-38.40 |
| 3 | 22,370,049 | 2^-34.86 |

These values are analytic probabilities, not timed attacks at n=512; one
inversion there already processes n^3 instructions. Concrete security must
account for both work and advantage. For fixed b the bound is an exponential
factor (15/16)^n times a degree-b polynomial, hence still negligible in n.
The asymptotic conjecture is not refuted by these attacks.

The coordinator also supplied a stronger bound, independently checked here:
for every U the radius-b test's real acceptance is at most

    exp(-n/800) + (sum_{j=0}^b binom(n,j)) 2^(-gamma n),
    gamma=log2(16/15)+log2(15)/20-1/4 > .03845.

For fixed b, and even b=o(n), this is exponentially small. The proof splits
noise weights below n/20 from the rest and bounds the largest probability
of any remaining error vector. This rigorously excludes this exact
small-radius predicate as an asymptotic break, uniformly over U. It does not
exclude other attacks or establish the proposed encoder's security.
The strict-weight threshold and numerical Chernoff inequality were checked
for every n=1,...,1024 in upper-bound-validation.json; the general claim
rests on the analytic proof, not this finite check.

## Validation, controls and reproducibility

validate.py compares inverse-radius predicates with independently enumerated
forward codebooks on 2,112 queries, and bit-sliced nearest results with scalar
nearest searches on 512 queries; every comparison passed. The streaming
script performs another 36 small scalar comparisons on startup. These checks
test predicate semantics, ties, recovered secrets and packed input patterns,
not just U^(-1)U round trips. Identity encoder controls at n=16,32,64 with two
seeds also gave the expected readily distinguishable distributions.

Only Python3.12.3 standard-library code and the coordinator's frozen core.py
were used. Noise is generated as the AND of four independent fair bit masks,
giving exact Bernoulli(1/16) noise coordinatewise. No solver or external
package was installed. Every stochastic run uses fixed explicit seeds;
separate training and test seeds are in its raw output. No stochastic claim
rests only on one circuit seed.

All successful run commands, recorded start timestamps, final-output
timestamps, exit statuses, source hashes and raw-output hashes are
captured by run_manifest.json. Metadata's
source hash comes from the shared decode.py helper; the manifest separately
hashes each actual entry script. Initial script development had two parser
errors caused by extra closing parentheses; both occurred before any data
were produced and were fixed before the successful runs. No runtime assertion
or validation failure occurred.

## Limits and next research obligation

The experiments establish practical attacks on explicitly small dimensions
and calibrate generic attacks. They do not prove security at larger dimensions,
establish a worst-case reduction, or derive cryptographic hardness from local
mixing. No exploit of the random NCT circuit's internal structure beyond
public evaluation/inversion was found in the assigned decoding families.
The remaining substantive question is whether public circuit structure yields
a polynomial-time decoder with nonnegligible advantage beyond the enumerated
low-noise tail. That remains unresolved.

Only this worker's assigned roles/decoding directory was modified. No shared
files, commits, pushes or environment configuration changes were made.
