# Exact-kernel chosen-pair distinguishing tests

Verdict: **reject T=m as a finite hiding schedule for these starts; retain
residual leakage at T=m^2; inconclusive about polynomial local-description
hiding and about T=4m^2.** This is a finite falsification pass, not an asymptotic
security experiment. The n=3 tests are below H's n>=4 regime; the n=4 pilot is
also far too small to imply growing-parameter conclusions. These elementary
pairs are not asserted to belong to the canonical-compiler image.

## Exact target and implementation

Each case consists of two complete NCT words with exactly the same endpoint
permutation and length. Products act rightmost first. K holds with probability
1/2, otherwise chooses r uniformly from {2,3,4,5}, a uniformly chosen
nonwrapping window and a uniformly chosen exact same-product replacement.
All tested m are >=5. The published object is the complete word after T steps;
no uniform-fiber target, common-component claim or stationarity approximation
is substituted for this finite-time distribution.

At n=3, we enumerate every word of lengths 2..5 and group by exact permutation,
then draw a uniform list entry in the appropriate product bucket. This is
exact K. There are 271,440 enumerated words and 16,750 nonempty product fibers:

| r | Words | Nonempty fibers |
|---|---:|---:|
| 2 | 144 | 103 |
| 3 | 1,728 | 712 |
| 4 | 20,736 | 3,496 |
| 5 | 248,832 | 12,439 |

Every bucket's cardinality agrees with the existing weighted MITM sampler in
`experiments/20261204-rewrite-history-attack/roles/routing/core.py`. Complete
word sets additionally agree in 100 deterministic random fiber checks. At n=4,
updates use that exact weighted MITM sampler directly; no MH/proposal surrogate
is used. Its existing full validation passed 24,735 length<=3 word checks,
exact r<=5 small-fiber counts at n<=2, and endpoint/path checks through n=4.
All 30,720 snapshots in the experiments preserve their specified endpoint.

These full permutation tables are exponential in wire count. They establish
finite diagnostic correctness, not a practical growing-wire implementation.

## Pair selection and adversaries

Let a=NOT_0, b=Toffoli_{1,2->0}, c=CNOT_{0->1}.

* `identity16` / `identity32`: a^m versus b^m, for even m=16 or 32.
* `nonidentity32`: (a,c,a^30) versus (a,c,b^30).

The n=4 pilot uses the analogous gates on four wires. Endpoint sign, cycle
type, fixed points and support are identical within every pair, so these
semantic features cannot distinguish their labels. The actual tests target
syntax: gate counts, counts in each of four position quarters, adjacent and
distance-two repeats, first/last equality, and maximum gate multiplicity.

Two classifiers are specified in advance: a best single-feature threshold
selected only on training examples, and a variance-normalized nearest-centroid
rule. They are trained and evaluated separately. No best classifier is selected
using held-out labels. Each independent seed has 64 training and 64 held-out
trajectories per label. Each trajectory is observed at 0,m,m^2,4m^2, so tests
at different times share randomness; train and test trajectories do not.
Seeds 104729,130363,155921 are expanded with SHA256 of case/label/split/index.
The script records every endpoint word, not just classifier summaries.

All following percentages are held-out accuracy pooled over three seeds;
chance is 50%. Each ordinary row uses 384 held-out examples. Wilson intervals
in JSON are descriptive finite-sample intervals, not a security guarantee or
multiple-testing correction.

| n | Pair, m | T | Stump | Centroid |
|---|---|---:|---:|---:|
| 3 | Identity,16 | 16 | 89.06% | 90.63% |
| 3 | Identity,16 | 256 | 46.35% | 53.91% |
| 3 | Identity,16 | 1024 | 53.39% | 57.81% |
| 3 | Identity,32 | 32 | 93.23% | 97.14% |
| 3 | Identity,32 | 1024 | 48.96% | 51.04% |
| 3 | Identity,32 | 4096 | 52.34% | 51.30% |
| 3 | Nonidentity,32 | 32 | 94.27% | 95.83% |
| 3 | Nonidentity,32 | 1024 | 53.13% | 50.26% |
| 3 | Nonidentity,32 | 4096 | 51.04% | 50.26% |
| 4 | Identity,16 | 16 | 88.54% | 94.79% |
| 4 | Identity,16 | 256 | 57.55% | 55.21% |
| 4 | Identity,16 | 1024 | 50.26% | 53.65% |
| 4 | Nonidentity,32 | 32 | 94.27% | 97.40% |
| 4 | Nonidentity,32 | 1024 | 60.68% | 55.21% |
| 4 | Nonidentity,32 | 4096 | 50.26% | 54.95% |

The nonidentity n=4,m=32,T=m^2 stump is 233/384, descriptive 95% interval
55.71%-65.43%. This is an adverse finite finding for that schedule. It does
not imply a nonnegligible attack as n grows, and the strongest hypothesis did
not fix T=m^2 in advance.

## Independent replication of the surprising tail

The initial n=3,m=16,T=4m^2 centroid accuracy 57.81% was selected for
replication, using new seeds 32452843,32452867,32452889, 128 training and
512 held-out trajectories per label per seed. Each time thus has 3,072
held-out examples. The earlier apparent long-time signal **did not replicate**.
The shorter T=m^2 schedule retained a smaller measurable bias.

| T | Stump | Centroid | Centroid descriptive 95% interval |
|---:|---:|---:|---|
| 16 | 89.88% | 93.52% | 92.60%-94.34% |
| 256 | 52.64% | 54.17% | 52.40%-55.92% |
| 1024 | 49.38% | 49.87% | 48.10%-51.64% |

Both the original and replication data are retained. The successful
replication of a small short-time bias and failure to replicate the tail must
not be replaced by reporting only a favorable chosen seed. No independently
powered replication of the n=4 residuals was performed in this bounded pass.

## Interpretation and first unproved step

**Empirical:** linear time T=m is insufficient for these selected finite pairs;
gate-position and count features retain strong information. T=m^2 leaves
measurable leakage in some cases. T=4m^2 substantially reduces these particular
attacks, but sample size and attack coverage are limited.

**Unresolved:** existence of a polynomial compact schedule for chosen equivalent
canonical compiler outputs, even within a useful restricted class. The first
unproved step is a uniform growing-parameter bound on distinguishing advantage
for every supported pair, with polynomial auxiliary information. Finite n=3/4
syntax statistics and endpoint preservation do not prove that statement.

**Not claimed:** polynomial mixing, negligible distinguishing advantage,
connectivity of a whole product fiber, security of H, quantum security, or
that every canonical lift is covered by these elementary words. The root's
separate canonical-pair test addresses that last distinction at finite size.

## Reproduction and artifacts

Commands, from repository root:

```text
python3 -B experiments/20261204-local-hiding-test/roles/empirical/test_hiding.py
python3 -B experiments/20261204-local-hiding-test/roles/empirical/additional.py confirm
python3 -B experiments/20261204-local-hiding-test/roles/empirical/additional.py n4
python3 -B experiments/20261204-local-hiding-test/roles/empirical/pack_samples.py
```

Python version, starting commit, exact parameters, all seeds, code SHA256 and
raw decoded SHA256 are in `results.json`, `confirm-results.json` and
`n4-results.json`. There are no nonstandard dependencies. The respective
recorded run times were approximately 10,6,96 seconds; no budget truncation
occurred. Raw `*.jsonl.gz` files retain every sample; `raw-manifest.json`
records compressed and decoded hashes. Decode gzip before comparing the
`raw_sha256` stored in result JSON. Compression reduces approximately 4.1 MB
of raw JSONL to 0.46 MB without losing any sample.

Role-owned changed files: `plan.md`, `checkpoint.md`, `report.md`,
`test_hiding.py`, `additional.py`, `pack_samples.py`, `results.json`,
`confirm-results.json`, `n4-results.json`, `raw-manifest.json`,
`samples.jsonl.gz`, `confirm-samples.jsonl.gz`, `n4-samples.jsonl.gz`.
No shared source or sampler file was edited.
