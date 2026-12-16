# Sampling uniform identity subsequences at linear length

**Verdict — promote two scoped methods.** One is exact for each host. The
other uses polynomial overhead given an ordinary short-word sampler and
is faster on the random hosts in question. Including the short-word
generation cost, the best bound here is still subexponential.
The [full proofs](../../papers/transposition_identity_samplers/sections/uniform_positions.tex)
and [claim ledger](claim-ledger.md) give the quantifiers. This is a
single-session author review with exact computational checks.
Independent referee review is pending.

## What is uniform

A host is a fixed list H of M transpositions on N explicit labels,
acting rightmost first. A mask is a set of m positions. A successful
mask spells identity in chronological order. Uniform means one equal
probability per successful set, even if several sets spell the same
short word. At m proportional to N, performance guarantees use a host
drawn uniformly among length-M identities. Appending identities alone
does not achieve that law. No local Markov kernel is assumed here.

For example, write a=(12), b=(23). In the host a a a a b b there are
seven successful four-sets. One spells a a a a. Six spell a a b b.
Thus the two words have probabilities 1/7 and 6/7 on this host.
[example.py](example.py) verifies the complete law in [example.json](example.json).
The other question, how close the word is to global uniform after
averaging over random hosts, has its own bound below.

## Results

Let m be positive, even and between fixed positive multiples of N.

| Method | M=N^2 m | M=N^3 m |
| --- | --- | --- |
| Exact for every host, expected time over hosts and coins | exp(O((N log N)^(2/3))) | exp(O(sqrt(N) log N)) |
| Faster method, successful position TV for a typical host | exp(-Omega(log^2 N)) | zero |
| Faster method, expected time including short-word draws | exp(O(sqrt(N/log N))) | exp(O(sqrt(N/log N))) |
| Uniform position choice, short-word TV averaged over hosts | O(log^4(N)/N^(3/2)) | O(log^4(N)/N^(5/2)) |

The second row holds except for a set of hosts of probability at most
exp(-Omega(log^2 N)), and on those good hosts failure is at most
exp(-Omega(N)). The algorithm does not have a general way to certify a
particular host as good. The last row conditions on witness existence.
For the faster method add its exceptional probability, conditional TV
and failure contributions, all smaller than any inverse polynomial.
No guarantee is polynomial in the number of wires. No conclusion about
running time follows from the sample sizes.

## How to use the code

Run from this directory. Use zero-based ordered pairs (a,b) with a<b
and independent fair random bits for mathematical exactness. The seeded
example below is for testing.

~~~python
import random
from positions import exact, typical

rng = random.Random(71)
a, b = (0, 1), (1, 2)
host = (a, a, a, a, b, b)
mask = exact(3, host, 4, rng)
word = tuple(host[i] for i in mask)
~~~

- **exact(n, host, m, rng)** returns increasing positions or None
  exactly when no such set exists. It uses the small-degree skip/take
  table through N=6. Passing b explicitly exercises the block method.
  Both its certificate and its rare fallback can be impractically large.
- **typical(n, host, m, rng)** is the faster version with the theorem's
  cap and retry budget. None can mean that the attempts ran out.
  It is intended for the two long uniform host schedules.
- **ShortSource(n,m).word(rng)** gives an independent exact short
  identity on every call. It uses the number of active labels before
  choosing the actual word. **light** also accepts a supplied source.
  Changing the cap can change the law. Retrying on one fixed host is
  valid for the per-host results. It differs from resampling a host
  on failure in the earlier prefix extraction theorem.

The reference [positions.py](positions.py) imports the preceding
[cycle table and exact fallback](../20261215-184458-short-identity-extraction/sampler.py).
Python dictionaries are for the reference implementation. The stated
bit bound allows sorted rows or permutation ranks for factorial tables.
Do not infer that the full cost is polynomial from fast small cases.

## Proof audit

1. **Insert in any order.** The product after inserting j is the
   current product times the gate conjugated by the already selected
   suffix to its right. This determines all weights without moving
   output gates. Chronological order is restored at the end.
2. **Control repeated letters.** For the faster method a reverse rule
   puts a distinguished letter back at a chosen anchor. If repeated,
   substitute a fresh equal pair, conjugating the intervening factors.
   It leaves total incoming weight one on every emitted gate and
   residual. The outgoing mass can differ from one. The actual
   normalization must be accumulated at every step.
3. **Weight the position law.** Every complete mask has m! orders.
   Multiplying the proposal by the product of its normalizers cancels
   the path denominators. Each successful set has mass 1/mu, with
   mu=binom(M,m) h_m(id). For M=N^2 m analyze the clipped mass under
   this weighted law. The backward choices depend only on the witness
   letters. Condition on them before applying concentration to the
   complement. At M=N^3 m the union bound covers every possible partial
   set and residual word, so on good hosts no clipping occurs.
4. **Certify each fixed host.** Use exact conditional next-letter
   probabilities from the cycle table. Sorting two positions to the
   front and counting equal pairs bounds the largest probability by
   1/r+1/sqrt(d) at remaining length r, d=binom(N,2). Split selected
   ranks into blocks. Each last position is a delimiter. Maximize the
   sum of the largest permitted frequencies over all interior prefixes
   of a block. A suffix DP sums the resulting envelopes over delimiter
   choices. Divide by the factorial of each number of interior ranks.
   These cancellations give UP.13 for every individual mask.
5. **Account for exceptional costs.** A marked index set with j
   intersecting coordinates has relative density one up to small error
   when all shared edges are disjoint. Expose only edges sharing a
   label and bound their density using the spectral estimate for the
   shorter complement. This improves the overlap variance and makes
   counts concentrate even in groups of N^(15/8) letters. Random
   partitions into such groups prove the exponentially small lower
   tail needed to pay for exact fallback. The interval upper bounds
   use a separate tail integration in UP.15. A high-probability bound
   alone would not prove the expected time result.
6. **Pay for the short-word draws.** For a chosen support size v,
   use inclusion-exclusion over unused fixed labels in each ordinary
   cycle count. Precompute only support sizes whose last-use upper
   bounds exceed an exponentially small fraction of a computable
   denominator. Check the other sizes lazily by rejection. This uses
   the preceding last-use proof and no unproved decoder or connected
   count identity. The worst-case table remains larger than the mean.

The outstanding step for polynomial cost is an efficient ordinary
uniform short-word source at m proportional to N, or a method that
generates the successful sets without such a source or large tables.
A direct source with TV error eta can be substituted at an additional
unconditional error of at most N^2 eta by coupling the independent
draws. This does not imply exactness. The ordinary pair and K345
mixing problem is unchanged.

## Reproducibility

Baseline c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b with the preceding
47 changed files present. Python 3.14.4, standard library only.
From this directory run

~~~sh
python3 -B check.py
python3 -B support.py
python3 -B smoke.py
python3 -B example.py
sha256sum results.jsonl support.json smoke.json example.json
~~~

The [manifest of changed files](changed-files.md) distinguishes this
work from previous work. The machine outputs retain each parameter row.
All stochastic runs are diagnostics with fixed seeds. No independent
human audit or large-N performance claim is implied.

- [check.py](check.py) and [results.jsonl](results.jsonl) cover the
  empty, odd and two-letter cases, N=2, empty fibers and a near-minimal
  full connected length. The tests use seeds 106, 3107 and 77. All
  19361 words in eight small degree and length cases gave the required
  incoming mass by enumerating 250748 weighted branches. Direct literal
  enumeration checked 244 endpoint rows, including S3 m4, S4 m4 and
  S4 m6. All 1982 host and block-size cases matched exact witness
  enumeration, including 47397 successful ordered paths and three
  empty cases. The second method enumerated 2022112 successful paths
  and checked corrected mass for each mask. Clipping at one was biased
  in 28 of 30 tested S3 length-six hosts at m=4. Equality of full mask
  laws checks every induced word statistic, including prefix and window
  types, positions, edge multiplicities, repeats, support and components.
- [support.py](support.py) and [support.json](support.json) compare
  full-support continuation counts at 16869 prefixes and 84899 possible
  children against exhaustive lists for (N,m)=(2,2),(3,4),(4,4),
  (4,6),(5,6). The full typical sampler produced valid positions in
  24 of 24 runs at N=m in 4,6,8,12 for both schedules with seeds
  71, 991 and 1543. These runs check implementation and endpoints only.
- [smoke.py](smoke.py) and [smoke.json](smoke.json) use the same seeds
  and add N=m=16. With the deliberately small diagnostic cap 3 there
  were 66 of 180 successes at M=N^2 m and 72 of 180 at M=N^3 m.
  Some observed weights exceeded 3. This cap is not the theorem schedule.
  The certified method had only 19 hits in 1440 individual proposal
  trials over its smaller host cases. The exact fallback matters in
  practice. Early diagnostics with long cycle tables were interrupted
  for memory use. The final host generator accepts an independent prefix
  with probability N! times its completion probability divided by four
  and samples the last 2N ceil(log2(N+1)) letters conditionally. This is
  exact by EX.1 and simple cancellation. Shorter tests use a full table.
- [example.py](example.py) checks the worked example using seed 71.
  The certified proposal at block size three has unnormalized mass
  1/405 per set. It also checks the biased cap-one shortcut.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
| --- | --- | --- | --- | --- | --- |
| Block envelope | Uniform successful position sets on each fixed host | Yes | All available sets, no walk | Exact path and skip/take comparison | Promote |
| Arbitrary-order conversion | Conditional successful sets on typical hosts | Yes | Independent bridge draws | Weighted path laws, finite cap counterexample | Promote scoped result |
| Cap one without tail control | Exact on every host | Yes | No walk | Unequal masses | Reject |
| ShortSource | Uniform global short identity | Yes | Independent draws | Full-support prefixes and children | Promote expected bound |
