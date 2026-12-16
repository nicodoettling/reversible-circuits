# What does one modified move cost?

**Empirical.** The sparse check is inexpensive on a cache hit. The
first call and drawing a jump can be much more expensive. For long
words the test and independent pilot have a cost even if they never
request a completion. These measurements are for the existing reference
implementations. They give no estimate of mixing time or of the cost
per independent sample.

## Measurements

Times are pooled medians in **milliseconds per call** on one machine.
Rows overlap. For example, the forward jump already includes the
eligibility check and rebuilding the capped count table. A branch
timing forces the top-level coin and includes any holds after that.

Sparse input uses N=m=L and components consisting of disjoint doubled
edges, K=2 (four gates per component), default support cutoff. The
reverse and scatter branches start at destination index zero. Both
sizes pass the integer test D>=M.

Operation | N=20 | N=40
---|---:|---:
Scan support components | 0.0059 | 0.0110
Eligibility including first destination table construction | 1.675 | 92.265
Eligibility with cached destination table | 0.0158 | 0.0275
Capped-side count table alone | 0.172 | 0.733
Local pair branch on doubled-edge input | 0.0062 | 0.0214
Forward jump with both tables supplied and input already classified | 0.793 | 13.877
Full forward branch with destination table cached | 0.997 | 14.726
Full branch from a destination, including replacements within that set | 0.966 | 14.181
Scatter at a destination | 0.115 | 0.796

Both forward sizes changed on 90 of 90 attempts and preserved identity.
This follows from D>=M and the code, independently of timing.
The destination cache holds four parameter combinations. Freezing
different components can change these parameters. The reference code
rebuilds the capped-side table on a jump attempt from either side.

Long inputs have ell=32 N ceil(log2(N+1)) and m=2 ell. For the ordinary
test input we draw the first ell gates independently, then append them
in reverse. This is an identity with an independent prefix. It is not
a draw from the stationary bridge law. The stress input repeats one
gate throughout. The raw trial targets identity on ell gates.

Operation | N=20, ell=3200 | N=100, ell=22400
---|---:|---:
Local pair branch | 0.023 | 0.234
Current test alone on the independent prefix | 0.111 | 0.857
Current direction, including prefix product | 0.178 | 1.372
Independent pilot direction, including generation | 0.630 | 4.264
Current test alone on the constant word | 0.100 | 0.677
Current direction on constant word, including attempted repair | 0.516 | 6.249
One raw completion trial, including failures | 0.311 | 4.826

At each size, 0 of 120 isolated tests warned on the independent prefixes
and 120 of 120 warned on the constant input. At N=100 only 3 of 90
forced current-direction attempts on the constant input changed the
word, compared with 4 of 90 at N=20. Each size saw just one success
in 90 isolated raw trials. These are counts on fixed workloads, too
small for reliable estimates of small probabilities. The prefix code
deliberately takes one trial only. Repeating to success would change
the kernel.

## Interpreting work and weights

The two rules are alternatives. Both hold with probability 1/2 and
select a uniform nonwrapping adjacent pair for uniform same-product
replacement with probability 1/4. The parent manuscript also allows
the project mixture of feasible widths from {3,4,5}. Timings use pairs.
The sparse rule selects the jump or scatter with probability 1/8 each.
The long rule selects prefix repair with probability 1/4 and then
chooses between the current prefix and pilot with equal probabilities.
There is no global conductance calculation. All products act rightmost
first and the target here is uniform on the full fixed-length identity
fiber.

- The branch draw takes constant work for the default weights. A
  pair can be drawn in constant random-word work with an in-place
  representation. The reference Python code copies length-m tuples
  and lists all N(N-1)/2 edges when refreshing a doubled pair.
- The cap test is a connectivity and component-size computation on a
  graph with N vertices and m edges. A graph traversal takes O(N+m)
  work. The reference also constructs and sorts available labels, and
  checks membership in the reverse and scatter sets. For n available
  labels and r active gates, the capped count recurrence has O(nr)
  entries, with O(K^2) summands per entry. These are large-integer
  operations. The optional destination table separately counts
  permutations by cycle type on logarithmically many labels and
  length up to r. It can dominate the first check. The full-support
  decoder tries literal gates and looks up completion counts. The
  scatter implementation constructs every possible relabeling or
  last-pair replacement before picking one.
- Testing a long prefix costs O(ell) expected word operations with
  hashing. The pilot also generates 4 floor(ell/8) fresh gates.
  A positive test invokes the marked trial in Section 22. Its bit
  cost is polynomial in expectation in explicit N and ell. Rare
  fallback tables may be superpolynomial in an individual call.
  These small benchmarks cannot characterize that tail.
- The existing extra_period=q option uses a state-independent coin
  before either extra branch, leaving an overall check rate 1/(4q).
  It preserves uniformity and can cost a factor q in the proved gap
  or escape bound. The sparse bound of 8q steps needs all capped
  starts eligible with D>=M. No global sparse gap is claimed. The
  long-word worst-case proof needs C N log(N+1)<=ell<=m/2 for
  sufficiently large C. Feasible code parameters alone do not
  verify the unknown asymptotic constant.

candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict
---|---|---|---|---|---
Sparse timing | global fixed-length identity | yes | yes | parent exact matrices, current output product checks | keep for conditional costs
Prefix timing | global fixed-length identity | yes | yes via local moves | parent toy balance and flag checks, current product and suffix checks | keep for conditional costs

## Reproduction

Ran on 2026-12-16 on an Intel Core Ultra 7 265U, Python 3.14.4, standard
library only, HEAD c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b with the
uncommitted parent implementation. The first row of results.jsonl
pins all four imported sources by SHA-256. From the repository root run

```sh
cd experiments/20261216-114740-reversible-cap-jump/timings
python3 -B bench.py > results.jsonl
```

For each operation pool the ns arrays across seeds 71, 991 and 1543,
take the median and divide by 1,000,000. First checks have three samples
per size with application caches explicitly cleared, all other rows
have at least 75 per size. The events field counts warnings for test-only
rows, successful returns for raw trials, and changed words for move
rows. Verification and disposal of the returned object occur outside
the timed interval. No chain trajectory, burn-in or thinning is used.
Replays vary with machine load. See the [parent report](../report.md)
for mathematical scope and separate exact tests. No sampler changes.
