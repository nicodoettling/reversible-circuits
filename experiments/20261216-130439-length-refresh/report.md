# Fixed and variable lengths, global refresh moves

**Verdict.** Promote a new fixed-length sparse result and a separate
bounded law for every prescribed mean. Retain the failure at the
balanced family and the length bias of the relaxed laws. Exact
fixed-length polynomial sampling throughout the missing interval is
unresolved. All new proofs are single-session arguments awaiting
independent review.

[Manuscript Section 26](../../papers/transposition_identity_samplers/sections/length_refresh.tex)
· [Claim ledger](claim-ledger.md) · [Run manifest](run_manifest.md)
· [Fixed and bounded checks](results.jsonl) · [Additional checks](extra.jsonl)

## Fixed length

**Proved.** For N>=2 and even m, target the uniform ordered word of m
transpositions with product identity acting rightmost first. Hold with
probability 1/2, refresh a uniformly chosen nonwrapping adjacent pair
at fixed product with probability 1/4, and attempt an independent
whole-word replacement with probability 1/4. The local branch holds
for the empty word. Every full word has one valid integer code. Sample
a random binary index, holding on invalid or excess indices. If Z words
have M indices before rounding, the refresh probability on that branch
is p=Z/2^ceil(log2 M). Uniformity follows from equal per-word masses.
The worst-case TV bound after u steps is (1-p/4)^u.

A support component with 2k gates is encoded by its positions, label
set and internal code. Use exact lists through six gates. For larger
components the greedy spanning tree code from Section 25 fills the
unrestricted range. The practical improvements use a small connected
count recursion and a full-support code that rejects disconnected
words. Component switching can be performed directly on the code
descriptions, including invalid indices. This controls the cost of
unusual words without deleting them from the target.

Write f(N)=N^(2/3)(ln N)^(4/3). Theorems 26.1 and 26.2 give

- For every fixed c<c_* about 0.30833, p >= (1-o(1))/2 throughout
  m<=c f(N). Direct repetition gives an exact uniform word in expected
  polynomial bit time. This covers the older sparse ranges asymptotically
  via a distinct sampler. The incomplete October verification remains
  incomplete.
- At m asymptotic to c f(N), c>c_* fixed, and on the balanced sequence
  of Theorem 24.4, this particular proposal still mixes exponentially
  slowly in m/log m. A component with a positive fraction of the gates
  typically has too few valid greedy tree position lists. Early
  positions must mention far more new vertices than the raw code
  usually permits. The strength of this rejection explains why
  increasing the probability of trying the same code cannot fix it.
- At m>=8N ceil(log2(N+1)), use the earlier exact marked sampler as
  an independent refresh, giving TV at most (3/4)^u. The unresolved
  fixed-length range still includes linear m.

The constant follows from the maximum in (LR.1). Two half-words
starting with spanning trees and ending at equal permutations give
a lower count with the same leading exponent as the upper code bound.
The calculation locates the component transition. It does not impose
a universal bound on other nonlocal walks.

### Finite acceptance

The exact integer counts in results.jsonl give these approximate
fractions. The last column includes the power-of-two rounding. A
full step takes this branch with probability 1/4.

N | m | Original Z/M | Improved Z/M | Actual p
---|---|---|---|---
20 | 10 | 0.02545 | 0.9892 | 0.7657
40 | 20 | 0.000246 | 0.9191 | 0.7644
100 | 48 | 4.68e-10 | 0.6298 | 0.3663
60 | 60 | 1.48e-15 | 0.1487 | 0.0822

Use the finite count test at a requested size. The asymptotic
constant alone gives no practical onset. Computation can be substantial,
including the exact tables, even for moderate sizes.

### Measured cost of a jump

**Empirical.** [The benchmark](timing.py) recorded [process CPU times](timing.jsonl)
for 1,500 attempts per case across three seeds. Setup is the median
of three cold builds. Attempts include excess ranks, rejected codes,
successes and any lazy table fills. The last column divides the total
attempt time by the number of successes. It excludes setup and the
local branch. Every successful output was checked.

N | m | Setup (s) | Mean attempt (ms) | Successes | CPU per accepted word (ms)
---|---|---|---|---|---
20 | 10 | 0.018 | 0.0314 | 1117 | 0.0422
40 | 20 | 0.0252 | 0.202 | 1114 | 0.272
100 | 48 | 0.704 | 1.59 | 561 | 4.26
60 | 60 | 4.09 | 27.2 | 131 | 311

At N=100 and m=48 the exact chance of a refresh per full step is
0.366325/4, about once per 10.9 steps. The code never tests whether
the input is trapped. The local branch needs only the two gates at
the chosen bond. Reuse the table across attempts. Timings are for
the Python reference on one machine and are separate from the
asymptotic bounds.

## Mean length

**Proved.** For lengths up to the computed sparse threshold S or
above B=8N ceil(log2(N+1)), an even integer mean can use that exact
length, with adjacent even lengths for other means. For the gap choose
an explicit lower bound a and upper bound b from (LR.10). The target
on that interval assigns each word weight proportional to lambda
raised to its length. This maximizes entropy at the requested mean.
Every admissible length has positive mass. Every word at a given
length has equal probability. At lambda=1 all words in the interval
are equiprobable. The implementation defaults to a>=2 for means
at least two and allows lower=0.

Scalar counts determine the length law. An exact random threshold and
rational bracketing suffice, even for an irrational root. Conditional
on length, invoke the sparse proposal to success, the Section 22
sampler, or a full cycle-type table in between. Log-convexity of return
probabilities bounds the middle mass by exp(-Omega(sqrt(N) log N)),
uniformly in lambda. That pays for the rare expensive table in
expectation. A step using this draw as its quarter refresh has TV
distance at most (3/4)^u after u steps from any initial word in the
chosen support.

**What the mean buys.** The finite cutoff S is the last length up to
a specified ceiling for which all preceding even sizes pass M<=2Z.
Its ratio to f(N) tends to c_*. At the balanced family the default
law has exact mean m and mean absolute deviation o(m). For m of order
N almost all draws land in the sparse interval, with only order
1/log N in the long interval. This cannot supply the difficult fixed
lengths by efficient rejection.

**Unbounded variant.** Without a ceiling the maximum-entropy law has
a length marginal given by a finite mixture of geometric variables
on half lengths. Interpolate the squared eigenvalue weights using exact
return counts. Use a single marked trial after a random prefix for
long draws, restarting the entire prefix on failure. This gives
expected cost linear in the output length times a polynomial in N
for the long part. Proposition 26.4 shows that the probability of
a nonempty word tends to zero at polynomial means. At N=8 and mean
four the computed empty probability already exceeds 95 percent.
This option has no practical bound on an individual output length.

## Work per step

A sparse index attempt has polynomial bit cost. The bounded and
unbounded samplers have polynomial expected bit cost in explicit
degree, length parameters and input precision. Rare calls may be
expensive. A state-independent reduction of the refresh frequency
can give expected O(log(N+R)) work per step on a mutable word with
maximum length R. Mixing time increases by the same polynomial factor.
For sparse lengths a separate two-buffer proof gives worst-case
O(log N) work per microstep with auxiliary memory. Swapping the
display pointer can change the entire output word. The Python
reference uses immutable tuples and full tables and does not implement
the microstep machine. No claim concerns polynomial time in log N wires.

## Use

Run from the experiment directory with the two sibling backends in
place. The argument thin_bits=k keeps one in 2^k selected refreshes.

```python
from random import Random
from refresh import Code, Mean, step
from unbounded import Unbounded

rng = Random(71)
fixed = Code(40, 20)
w = fixed.sample(rng)
w = step(w, fixed, rng, thin_bits=2)
bounded = Mean(4, 10)
v = bounded.sample(rng)
v = step(v, bounded, rng)
small_example_only = Unbounded(3, 6).sample(rng)
```

The integer comparison M<=2Z can be checked with
`fixed.size <= 2*count_table(40,20)[1][40][10]` after importing
`count_table` from refresh. Use a single `fixed.trial(rng)` for a
bounded proposal that can return None. Avoid repeated calls to
`fixed.sample` at unverified sizes with very small acceptance.

## Audit

candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict
---|---|---|---|---|---
Sparse binary rank | global fixed length | yes | yes | every small word once, local reverse transitions, failed ranks | promote sparse, reject all lengths
Bounded mean refresh | bounded Gibbs or bracketing even lengths | yes | yes | exact counts, rational mean roots, detailed balance and prefix tests | promote with length qualification
Uncapped mean refresh | maximum entropy on all finite words | yes | yes | spectral moments and coin equations | keep as separate law, reject as concentrated output

The exact full-word law checks all stationary statistics, including
prefix cycles, edges by position, repeats, multiplicities, weighted
support and window products. Seeded replays are empirical implementation
checks. There is no empirical inference of asymptotic mixing.

The scalar dependency is [Dubrovin, Yang and Zagier](https://people.mpim-bonn.mpg.de/zagier/files/tex/ClassicalHurwitz/HurwitzRevised.pdf),
Proposition 1 (13), (17), (19)-(20) and the Frobenius formula after
(20). The labeled factor and product convention were rechecked.
Other inputs are the manuscript's constructive switching, marked
trial (EX.5), cycle-type recurrence, support inclusion-exclusion and
greedy tree bijection. The historical guide predates these advances.
No orbit classification or speculative connected gap is assumed.

**First open step.** Obtain an efficient connected identity decoder
where a component has a linear fraction of m gates and order m/log m
labels. A bound on the total cost of the other components is needed
as well. The all-length fixed-target problem remains open.
