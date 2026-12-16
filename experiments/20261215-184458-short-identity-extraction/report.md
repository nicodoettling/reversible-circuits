# Extracting a short identity from a long uniform word

**Verdict — promote the scoped author proofs.** The strongest computational
result is a direct exact sampler at every sufficiently large multiple of
N log N. The most relevant finding at slow lengths is a statistical one.
A typical long host has enough valid subsequences that uniform choice
among their index sets gives vanishing TV error. Efficient selection of
one with the right distribution remains open in the uncovered range.

The [manuscript](../../papers/transposition_identity_samplers/sections/short_identity_extraction.tex)
contains the complete arguments. See the [claim ledger](claim-ledger.md),
[reference code](sampler.py) and [changed files](changed-files.md).
This was a single-session proof review and implementation check.
Independent referee review is pending.

## Model and scope

The target is the uniform law on all ordered words of length m of
transpositions in S_N with fixed product g, acting rightmost first. For
identity, m is even. A uniform length-M identity word is the host. A
literal extraction returns m strictly increasing indices. There is no
conjugation or relabeling of the output. The probability guarantees
average over the host and the fresh coins. All polynomial time statements
are in the explicit degree N and lengths, with exact fair-bit randomness.
No Markov kernel or start-state assumption enters the direct theorem.

Merely appending known short identities forces identity at every join.
Such an input need not resemble a uniform long host. One can first use
the previous local theorem in its valid range, accounting for its TV
error, or sample the host directly. Repeating on one fixed host can
bias the law. Each retry in these guarantees draws a new independent host.

## Findings in the slow range

- **Proved.** For a predetermined mask of m positions, success has exact
  probability h_m(e) h_(M-m)(e) / h_M(e), where h is the ordinary walk
  product law. A hit is uniform, but with a long complement and growing
  m even polynomially many predetermined masks have negligible chance.
- **Refuted as an exact shortcut.** At N=3, M=6, m=4 all 243 hosts have
  a successful set. Uniformly choosing a successful set per host gives
  TV 17/567. Multiplicities matter. Even a reliably available doubled
  edge construction would miss, for example, (12)(23)(12)(13),
  which has two edges with odd multiplicity.
- **Proved asymptotically.** For even 2<=m<=N and M>=N^2 m, put
  xi = (N^2 m/M) min(sqrt(m)/N, (ln N)^2/m). The number X of successful
  masks has relative variance O(xi^2). Failure is O(xi^2) and the
  conditional TV of uniform witness choice is O(xi). At linear m the
  bound is O(log^2(N)/N) for N^2 appended lengths and O(log^2(N)/N^2)
  for N^3. This is a vanishing error guarantee. It does not imply
  negligible error in the cryptographic sense.
- The second moment uses independent masks. Zero or one shared position
  contributes exactly the independent product under independent gates.
  For j shared positions, condition on the first mask and use a spectral
  power-mean bound on the remaining m-j gates. For a uniform bridge apply
  the parity-aware estimate (CB.7) to the complement of the union.
  Weighting a host by X gives the exact law conditioned on a single
  random mask succeeding. Concentration controls this change of law.
  This agrees with the [earlier planting identity](../20261110-planted-subsequence/report.md).
  The earlier leakage findings at different schedules remain intact.
- **Proved geometric limitation.** For N^(2/3+alpha)<=m=o(N log N),
  fixed 0<alpha<1/3, the short bridge touches order m/log N labels.
  At each last use a partner is forced by the deck. Counting these
  restrictions and using an elementary denominator yields both tails.
  With M polynomial and M-m>=B, even adaptive selection with inverse-polynomial
  success and o(1) output TV typically retains no run longer than
  O_alpha(m/log N). At m proportional to N it needs at least order
  N log log N / log N separate runs. At m proportional to N^rho with
  2/3<rho<1 it needs order m runs. This permits highly scattered selection.
- **Unresolved.** Given a uniform host of length N^2 m in the uncovered
  range, sample a successful mask efficiently with o(1) error relative
  to the uniform successful-mask law, in expectation over hosts. This
  would suffice for vanishing TV by Theorem 22.3. The exact skip/take
  reference routine uniform_witness can have N! states per layer.
  Exact global sampling at linear lengths remains open.

## Computational results and audit

Let L=ceil(log2(N+1)), d=binom(N,2), B=8NL.

**Theorem 22.1, proved.** For every N>=2, m>=B and g of the reachable
parity, bridge generates an exact uniform word in expected polynomial bit
time. This improves the sufficient order N^2 log N for fixed accuracy
in the earlier rank recursion by a factor of order N, while giving
exactness. It covers the conditional draws for the growing-window
kernel at m>=B. The local pair and K345 thresholds are unchanged.

The code uses t=NL first-stage draws with K=max(1,floor(sqrt(N)/2))
groups and K hold tags, followed by 5t draws with one retained group
and one hold tag. Earlier conservative constants were superseded during
the cost audit. Check these features in any revision.

1. An insertion can transfer a position from a donor. Its incoming
   label is exposed, the partner is hidden, and the matching tagged
   hold represents the extra possible partner. Reverse by locating
   that label in the receiving deck. The record leaves k! assignments
   of equal weight. The implementation retains the sampled deck in
   memory but ignores all entries on free positions.
2. Given the public record, solve only the outside image constraints
   on Q. The endpoint probability is q/k!. The acceptance multiplier
   N!/4 is safe by (CB.7) because at least 2NL independent gates remain.
   Invert the record at the new endpoint before testing the number
   of real swaps. Testing the original tape would change the law.
   Among successful outputs every word has mass beta N!/(4 d^m).
   The factor beta depends only on N and is at least (5t+1)^(-2).
3. First-group and second-stage hitting times have reciprocal rate sums
   at most N(ln N+O(1)) and N((ln N)/2+O(1)). The exponential moment
   at K/(80N) makes missing either test exponentially rare on the
   sqrt(N) log N scale. If 90 percent are grouped at the midpoint,
   factorial moments give a final outside tail at most N^(-2.2j)
   at j. Enforce the midpoint test even on histories that catch up
   later. Otherwise the proof would charge a potentially huge tuple
   table to a probability estimated for a different event.
4. Use the cycle recurrence on every fallback, including rare large
   residuals. The partition bound pays exp(O(sqrt N)) there. On the
   other histories even N^(2r) table overhead has bounded mean up to
   polynomial factors. This is expected cost. Rare executions can
   require superpolynomial time and memory. Small samples say little
   about practical performance at scale.

**Theorem 22.2, proved.** At even m>=B and M>=m+2dB, extract keeps
the first m-B gates intact and selects the last B in a reservoir of
2dB gates. The likelihood ratio (EX.8) makes the prefix correct and
the reservoir independent. The ratio coin uses two trial probabilities
with the same beta. Bounded harmonic values, positive drift and a
geometric continuation bound certify the infinite-level algorithm.
For N<=8 the code substitutes exact small cycle counts. Greedy matching
has equal success for each prescribed word. A fresh uniform host succeeds
with probability at least 1/24 and the successful law is exact. For TV
delta<1/24 on the host the success bound loses delta and the output
TV is at most 24 delta. At m=B there is no prefix left to reuse.

**Proved reduction.** For every positive even m, extract_with_sampler
takes an independent sampler and M>=2dm+B, corrects the reservoir law
and transfers the sampler's original TV error unchanged. In particular
this applies to the inherited sparse regime m<=N^(2/3) ln N /4, with
its original error and onset. Conversely an efficient exact extractor
with inverse-polynomial success at a selectable polynomial M>=B would
supply an efficient direct sampler via Theorem 22.1. The availability
of a polynomially long uniform host alone therefore does not remove
the missing short-sampling step.

## Reproduction and limits

Baseline c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b with the prior
34-file local-mixing work preserved. Python 3.14.4, standard library
only. From this directory run

~~~sh
python3 -B check.py
python3 -B smoke.py
python3 -B overlap.py
sha256sum results.jsonl smoke.json overlap.json
~~~

Python's seeded generator is for diagnostics. The proof uses independent
unbiased draws. The exact checks use integer or rational arithmetic.
The JSON files contain the full parameter rows. All three scripts
were run twice with byte-identical machine outputs.

- [check.py](check.py) and [results.jsonl](results.jsonl) enumerate
  254056 tagged prefixes. The four schedules (N,groups,size,t,u) are
  (2,2,2,1,1), (3,2,2,2,2), (4,2,2,2,2), (3,2,2,3,2). Tiny schedules
  use a direct check of each acceptance cap. They are algebra tests.
  Every output has equal mass on the tested fibers, including all 27
  S3 m4, 120 S4 m4 and 3936 S4 m6 identities and odd nonidentity
  endpoints. Full word equality implies equality of every deterministic
  statistic including all prefix and window products, multiplicities,
  repeats, support and component data. Seeds 42 and 451 cover boundary
  calls and compatible tails. Seeds 71, 991 and 1543 give 2250 assignment
  inversions on N=6,9,12. Seed 3107 covers a nine-free-position example
  with one nontrivial image and all 400 two-image pairs in S5. Last uses
  are checked on all identities through the listed S5 m6 case.
- Seed 901 exercises the skip/take sampler on all 243 S3 m6 hosts.
  Separately, summing over 140160 S4 m8 hosts with a two-letter prefix,
  a three-letter reservoir and a two-letter completion gives all 120
  outputs equally with success 3/146. Omitting the correction gives
  TV 2/15. The scaled test is outside the constant-success theorem.
- [smoke.py](smoke.py) and [smoke.json](smoke.json) use seeds
  71, 991, 1543 for standard schedules at N=3,4,8,16 and for exact
  bridge hosts. At N=3, m=58, M=346 the three extractions kept ten
  prefix positions after 4, 1, 2 hosts. At m=4, M=72 the independent
  sampler version took 2, 11, 3 hosts. The large-degree race is also
  exercised separately on rational coins. These runs check execution
  and endpoints only.
- [overlap.py](overlap.py) and [overlap.json](overlap.json) sum the
  products of the two masks and their union over all possible orders.
  They check the first two intersection classes and power bound exactly
  for (N,m)=(2,2),(3,2),(4,2),(4,4). The coefficient of variation at
  (4,4) falls from 0.05155 at M=64 to 0.01252 at M=256.
- Odd identity lengths fail feasibility, m=0 is empty, m=2 doubles a
  uniform transposition, and N=2 is deterministic. The near-minimal
  full connected length 2(N-1) has no new general global sampler here.
  The fallback in bridge below B is exact but potentially expensive.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
| --- | --- | --- | --- | --- | --- |
| Fixed mask on a hit | Global short identity | Yes | Global support on fresh hosts | All S3 m4 masks | Reject search cost |
| Uniform witness per host | Global approximate at long M | Yes | Independent hosts | Finite bias and second moment | Keep statistical result |
| Direct marked sampler | Exact global fixed product | Yes for g=e | Independent draws, no walk | Full tiny masses and inversion | Promote at m>=B |
| Corrected literal extraction | Exact global short identity | Yes | Independent hosts | Exact scaled law and seeded indices | Promote in stated range |
| Extraction with supplied sampler | Supplied short law | Yes | Inherits support | Scaled runs and proof | Keep reduction |
