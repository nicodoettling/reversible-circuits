# Current checkpoint: direct pairing-free comparison B

**Unresolved.** No general sampler is claimed. [Plan and provenance](plan.md).
The prior conditional proof depends on excluded assumptions.

**Direct constructions, 20 December.** We have new unconditional
results tied to gate structure. None requires a short-predictor
assumption. None proves the goal for every polynomial-size
circuit. All output comparisons in these results are for **every
spelling of a passing endpoint**, including unequal lengths;
the whole words are identical. These are internal proofs only.

* **Recovering hidden coordinate systems**, [Q132](
  translation-rank.md) and [Q133](projected-translation-rank.md).
  From a Boolean table alone, find a shorter formula when it is
  a sum modulo two of functions of separated linear projections.
  Q132 uses a top-degree condition. Q133 removes one recovered
  family at a time and allows unequal translation ranks without
  that degree condition, at a higher separation cost. With the
  specified hypotheses on every restricted table in both
  orientations, Q32 gives a restricted compiler. They are
  **not** known to hold for arbitrary polynomial-size words.
  The new finite rank check brings the total below to 104.
* **No shared middle register required**, [Q131](
  cut-free-lists.md). It now suffices to have bounded-degree
  graph equations, ordered rules for a quarter of the output
  labels from the input, and rules for half of the input labels
  from the output. Each rule may depend on all preceding labels
  on its own list. The algorithm finds both lists from the table;
  they need not represent the same stage of any computation.
  This covers two full passes when they give triangular,
  low-degree descriptions of the same intermediate register
  from opposite ends. It does **not** cover two arbitrary passes.
  Sections 3-6 treat some growing degrees and remove the cut
  condition of Q128 Section 5 with the original numerical
  allowance on charged steps.
* **Printing a calculation without clean wires**, [Q129](
  path-products.md). In a fixed number of local bits with
  arbitrary starting values, propagate path weights by
  reversible additions. Cancel all but the requested entry
  of the resulting linear transformation. For m sequential
  quadratic rules and a quadratic readout the literal cost is
  at most poly(n) 1.63^m. There is a strict exponential saving
  against 2^m for every fixed degree. The constants for the
  temporary register can be very large; they do not depend on n.
* **Formula conversion**, [Q130](formula-products.md).
  For any fixed eta>0 a supplied Boolean formula of size S,
  regardless of depth, has a reversible conditional reader
  costing poly(n) S^(1+eta) on the existing local slot bits.
  Multiplexers use their selector once. This resolves the
  conversion gap in [the earlier route](binary-route/all-sweeps.md).
  A formula is not a general circuit with reusable outputs.
* **All bounded-degree sweeps in hidden affine bases**,
  [Q125](batch-or-branch.md). Each bit is updated once by adding
  any bounded-degree polynomial of the other current bits, in
  arbitrary order. This even allows disjoint target blocks of
  arbitrary width, with bounded-degree updates in both directions.
  No basis, order or coefficient restrictions beyond the degree
  bound are needed. This supersedes the sweep restrictions in
  Q123 and the earlier leading-term argument below.
* **Scattered repeated writes**, [Q127](timed-sweeps.md).
  In a quadratic sweep, allow up to floor(n/2^22)-2 extra
  target updates in any positions. The new argument keeps
  track of when a hidden value is produced, so that using it
  repeatedly does not incur the same degree charge each time.
  The bound counts update steps, not literal Toffolis: a dense
  quadratic step can itself contain quadratically many gates.
* **Arbitrary affine interleaving**, [Q128](direction-sweeps.md).
  Pull the affine changes through to measure all directions
  together. For m nonlinear quadratic updates in directions
  of rank r, the same result holds if m-r<=floor(n/2^22)-2.
  The difference counts linear dependencies, not just repeated
  vectors. Sections 5-6 give separate sufficient conditions
  allowing many more dependent updates. Neither low rank alone
  nor the number of literal gates by itself guarantees success.
* The compiler works on the table and so does not reveal the
  source spelling. Its eventual length in Q125-Q128 is
  2^floor((1-2^(-26))n) on the original n wires. Running time
  is polynomial in N=2^n and the source bound, with very large
  constants. These are existence proofs, not practical printers.
* **Method.** [Q124](one-sided-sweep.md) joins two lists of
  labels. It suffices to predict a few labels on one side
  and check proposed values on the other. Q125 builds a tree:
  when few independent choices are available it tries all
  extensions modulo the current span. When many are available
  it takes a batch and charges the cost of recomputing that
  batch to the coordinates saved by omitting it. In either
  case the total printed cost is sublinear by a fixed power.
  [Q126](weighted-sweeps.md) proves the variable-degree version
  and explains how to pass a cut with missing labels. Q127
  removes its degree-sum condition for the stated gate family.
* [Hidden directions, Q122](fresh-controls.md). In three
  successive blocks an output parity can reveal exactly
  which input shifts pass unchanged through the first block
  up to an affine change. Read in reverse to get the analogous
  information at the other end. This supplies a table-only
  selection rule for [Q26](two-charts.md) under fresh-control
  and observation conditions. For any fixed 0<lambda<1 the
  compiler succeeds with probability 1-2^(-Omega(n)) for
  three blocks of up to floor((n-floor(lambda n))/2) Toffolis
  each with independent uniform affine changes. The compiler
  is deterministic; the probability is over the family of
  input circuits, not a bound on the gap for worst-case inputs.
  The earlier unrestricted *existence* count is now attained
  algorithmically in this model, not for adversarial bases.
* Q122 Sections 5 and 7 give polynomial-size examples. One
  family allows arbitrary reversible circuits on about 90
  percent of the wires in each of two exterior blocks, plus
  a specified cubic update and changes of basis. The proof
  is uniform over the two fixed cores. Inserting such updates
  changes the permutation; this is not a reduction from the
  unmodified endpoint.
* [Quadratic sweeps](review-q9-q11/from-source.md). Update each
  target once by an arbitrary quadratic on the other current
  bits. Degree spaces computed from the endpoint recover
  intermediate registers for a deterministic chain family
  and for all but an exponentially small fraction of choices
  of designated coefficients in a dense sweep. This permits
  hidden affine bases at both ends and O(n^3) gates before
  padding. It does not cover every setting of the coefficients.
* [Omitting coordinates, Q123](omit-coordinates.md) refines
  [Q23](parallel-graph.md). If both ends of a sweep compute a
  fixed fraction of their updates in sufficiently few layers,
  the middle can be fully sequential. A small linear number
  of repeated target updates is allowed. Section 6 handles
  **all quadratic sweeps in ordinary wire coordinates** by a
  path search, including unknown ordering and separate input
  and output wire permutations. More generally, each hidden
  basis may come from a known O(n)-mask dictionary. The path
  count does not extend to unrestricted affine bases.
* [Sparse rectangle recovery](binary-route/from-source.md)
  constructs a small representation of the graph from the
  endpoint when the two sides of a partition have sufficiently
  small communication supports and bounded ambiguity on one
  or both sides. One gate-level example allows 1.015 n+O(1)
  crossing gates plus local computations with the indicated
  restrictions. The sparse witness need not be provided.

**General direction, 20 December.** Unconditional synthesis is the current
focus. We can make equivalent spellings give **identical**
complete words for restricted classes. We have not proved this,
or general comparison B, for arbitrary polynomial size. The
underlying general reduction is [one finite law, Q121](
universal-graph.md). There is no cryptographic premise in the
deterministic table-only version. By [Q130 Section 6](
formula-products.md) one can now seek ordinary Boolean formulas
for its average prediction task. Any fixed exponent margin in
formula size can absorb the reversible conversion. The missing
step is finding the predictors with the required comparison
guarantee, not converting the supplied formula.

* We no longer ask for good predictions at each routing
  position. One public distribution of questions per source
  suffices, applied also to the reversed word. The question
  groups records into H=2^floor(n/3) rows and asks for a bit
  of a weighted sum per row. We need inverse-polynomial-in-n
  average absolute correlation on a uniform input at price
  H^(1-alpha), for some fixed 0<alpha<=1/8, with floors as
  in Q121. Printing the table directly misses this target.
* Only O(n) bits specify a question. The compiler can examine
  all the answers and then choose two changes of coordinates
  at which both prediction and routing work. A common block
  on the longer side of every address allows us to reuse one
  of those two choices. Sections 1-4 passed two internal
  checks. The [layout-free alternative](
  review-q9-q11/general-hash.md) uses larger questions, about
  sqrt(N) rows and a different grouping and selection rule.
* Q121 Section 5 gives another law using just one nonzero
  field multiplier as a chart. Count the blocks with collisions
  and charge their entire size to the final exact correction.
  Section 6 constructs a predictor by tabulating a most frequent
  answer given several references. These are author refinements
  from reviewer suggestions. **Missing:** a general coverage
  guarantee. The automatic frequency lower bound is too small.
* [Adaptive rows, Q120](adaptive-rows.md) instead lets each
  grouping cover just some addresses and permits unknown sign
  reversals on those rows. This gives another deterministic
  unconditional compiler with a weighted approximation
  condition, internally checked. [Proper faces and shifts](
  binary-route/shift-bank.md) give other concrete predictors,
  including some for scalar tables with little projection
  energy. It is not proved that the aggregated questions for
  every short source have any of these properties.

**Preceding reductions.** A sufficient task asks
for a small predictor for one bit on a **uniform input**, averaged
over explicit public questions. It never has to see the addresses
the compiler is struggling with. [Graph queries, Q118](graph-parity.md)
and [finite version, Q119](finite-questions.md) use the following
strategy:

* Group the N records (x,P(x)) into about sqrt(N) rows. Assign
  random weights to the bits of each record, multiply within a
  record and sum in each row. This gives a table of H=2^floor(n/2)
  bits after taking one binary coordinate. We need some fixed
  exponent saving in its predictor price relative to H and
  inverse-polynomial-in-n average absolute correlation. See
  Q118 Section 1 for the exact random law and position requirement.
* Interpolate along a line from the question we need to a
  random question. Even with many wrong answers, a polynomial
  equation can capture the true answer curve. One accurate
  reference point helps to select it. The compiler stores those
  references once across the many addresses sharing a row.
  Reweight, repeat and correct the final exceptions exactly.
* Q119 uses only O(n) random bits for a trial with deterministic
  table-based responses. Search all trials and select by the
  actual table. On passing permutations this gives identical
  complete words for all equivalent inputs, including unequal
  lengths. Section 3 gives an **unconditional restricted
  construction** if a small subspace captures enough of the
  squared magnitudes of the sign tables at enough questions.
  The compiler finds useful columns without knowing the subspace.
* **Missing:** a proof of adequate average prediction for every
  polynomial-size source. No such general guarantee follows from
  the ability to enumerate the questions or evaluate their tables.
  The reductions and projection argument passed internal review
  only. The final tightening of the clipping estimate is an
  author refinement.

[Random parities, Q116](random-parity.md) and [compact queries,
Q117](compact-parity.md) instead operate directly on bits of P and
its inverse. Those proofs show how to avoid printing a large
reference table when the predictor itself needs to cost less
than sqrt(N). Their reviews give [product masks](
review-q9-q11/random-parity.md), [linear-size questions and a
parallel interpolation rule](binary-route/compact.md). These
are also reductions, not implementations of the weak predictor.

**Other constructive results.** [Partial-address routing](
binary-route/ports.md) avoids multiplying the expensive full
reader by sqrt(N) when the supplementary partial lists satisfy
its cheaper price bounds. [Forest decoder and completion](
review-q9-q11/fold-forest.md) permit folded lists of small
fixed power size in N, plus a table-only proposal rule under
a stated grid condition. Neither result establishes the required
lists for general short sources.

**Earlier unconditional progress, 20 December.** [Row profiles,
Q114](profile-folds.md) and [implicit folds, Q115](implicit-folds.md)
give **identical words** for equivalent descriptions of a
restricted class. No secret parameters, new hardness hypothesis,
or access to a list generator in these two results. These are
internal arguments, not externally certified.

* Pair up rows of the permutation table. Replace two answers by
  one weighted sum and repeat, until the remaining table is small
  enough to print. Choose each weight after seeing the candidate
  lists, so almost all distinct candidate pairs have different
  sums. A correct sum then determines the two answers. A balanced
  product of small Boolean matrices reads just the requested
  path back to a leaf. Duplicate answers do not change the result.
* Q114 constructs those lists directly for tables where the rows
  at every relevant split follow one of polynomially many
  low-degree rules, allowing unknown exceptions. The algorithm
  finds neither the rules nor a hidden partition. Q115 allows
  equations with multiple roots instead of explicit functions:
  the compiler solves linear equations on the known table, and
  the printed circuit can list possible roots without enumerating
  the whole field. Both criteria use the forward and inverse
  tables. Both check coverage and repair final errors exactly.
* **Missing:** a proof that general short circuits admit short
  lists at these successive folds, or another construction
  achieving comparison B without that restriction. The fact
  that the original spelling is short does not certify the
  intermediate tables. No general unconditional or eligible
  conditional construction is claimed.

**New general reductions.** [Q113](folded-lists.md) permits even
some superpolynomial list sizes, or inverse-polynomial-in-n
pointwise success without any margin over a wrong answer. It
requires comparable menus for the original permutation and
specified parity queries. [Internal review and unweighted
version](binary-route/fold.md) reduce the extra query to one fixed
subcube XOR on other polynomial-size input permutations; it is
still an aggregate query. [Union ports](review-q9-q11/union-ports.md)
construct literal permutation menus on a restricted class,
without selecting the winner.

The separate [trajectory transfer](binary-route/trajectory.md)
uses only ordinary permutation queries. Its lists for prefixes
and suffixes let a final guess specify a whole path. A wrong
plurality guess at a step discards at least half the remaining
paths. Conditional on the specified comparable menus, polynomial
path lengths suffice for exact words of size N/n^a for any fixed
a with the corresponding enlarged source guarantee. This falls
short of a fixed exponent saving. The latter follows with
power-of-N path lengths under a stronger menu guarantee, or on
a [restricted line-polynomial class](review-q9-q11/trajectory.md)
at linear path length with the requisite menus. No menu generation
for general short words is proved.

**Previous progress, 20 December.** [Two answers, Q111](
two-list.md) and [list reduction, Q112](list-reduction.md) remove
the need to prefer the correct image over the alternatives. For
any **fixed** q it suffices to generate q short candidate
permutations whose answers include the truth at each input
except for a power-saving number of misses. None needs to be
correct globally. The whole list still needs a comparison proof
given both input spellings, and the same algorithm must work
on the polynomially larger sources in Section 1 or 7.

* Ask also for lists for P tau P with carefully chosen affine
  permutations tau. Discard possible answers inconsistent with
  those lists. If many possibilities survive, each consumes a
  position in the other list. At a suitable reference point this
  leaves at most half the candidates for each input in a block.
  One stored reference works for the whole block. A fixed family
  of translations spreads the references without assuming
  independence from which inputs were ambiguous.
* [Section 8](list-reduction.md#8-quantitative-version-and-a-pointwise-sampler)
  gives a sufficient version with just one random candidate per
  draw. It may, for example, have only 1% probability of giving
  the correct output at each covered input, **even if a specific
  wrong answer has 99% probability**. This is not a condition
  on average accuracy alone. The transfer uses the generator on
  related short sources as well. The candidate length can have
  any fixed exponent saving from N.
* **Still missing:** a generator attaining that coverage and
  comparison simultaneously for arbitrary short input circuits.
  These are constructive reductions, not additional assumptions
  or a general solution. The two-list and halving proofs passed
  internal review; the pointwise corollary is an author argument.

Two unconditional constructions at restricted scope are
[canonical three-layer cyclic synthesis](binary-route/feedback.md)
and [coupled local choices](review-q9-q11/shell-votes.md). The
former gives a common neighbor for a two-edge path, not a way
to agree on a midpoint of arbitrary paths. The latter gives
a table-only choice rule and an affine middle special case,
not a reason that its menus cover every input.

**Earlier general progress, 20 December.** [Exact probes, Q108](
exact-probes.md) give an unconditional gate conversion for **every**
supplied reversible circuit Z. Pin three or more inputs in the
calculation of one output bit. A circuit on the original wires can
now perform a prescribed three-cycle on the local register precisely
when that bit is one, in parallel across all remaining inputs.
It does not need the actual register to start at the pinned value.
For an L-gate Z the length is (L+1) times 2^o(n), replacing a
previous cost of order sqrt(N L) up to polynomial factors for small
L. This is a gate-count result. It can expose Z.

* Use several readings whose errors stay in small groups of rows.
  A majority agree on each *whole group*. A fixed permutation word
  corrects even errors which moved points across rows. The
  [group review](binary-route/probes.md) and [implementation
  review](review-q9-q11/probes.md) found no blocking issue at
  the stated scope. Section 6 combines their refinements to
  give overhead 2^O(n^(4/5) log(n+2)^(2/5)); that combined
  quantitative refinement is an author argument.
* [One bit, Q109](weak-reversible.md): a reversible word of length
  <=N^(1/2-alpha) can now be the weak predictor on a given large
  set. No restriction on its depth, its intermediate gates or
  its other n-1 answers. The proof repairs counts after summing
  over all possible input completions.
* [Whole answers, Q110](sorted-mixture.md): words of length
  <=N^(1-alpha) suffice instead if at almost every input the
  right image receives an inverse-power lead over each rival.
  Grouping the inputs by their selected candidate allows direct
  conjugation inside complete blocks. The selected answers need
  not even be jointly injective on the mistakes.

**Also sufficient for unrestricted comparison B:** construct either
weak predictor with the required comparison of the entire retained
word or draw, including all designations. Both conversions apply
to arbitrary polynomial input bounds and require no further
cryptographic premise. Their utility and comparison requirements
are tasks, not new assumptions. Neither tests nor the existence
of the original short spelling establish both simultaneously.
The two transfers passed internal review only.

Two separate unrestricted reductions are also available:
[recursive refresh](binary-route/recursive-cut.md) needs overlap
on just two record partitions at one cut at each scale, with
normalization before recursing; [sparse interfaces](
review-q9-q11/relay-atlas.md) need only O(n^2) labeled records
per single-gate transition. The first still needs an overlapping
cut procedure for the enlarged state class, the second a table-only
method to choose *compatible* intermediate data.

**Unconditional progress, 20 December.** Three restricted results
give **identical words** on equivalent descriptions, even when
only one description has the useful form. These are author
arguments, not independently certified or general xiO.

* [Direct graph reader, Q106](bank-charts.md): between two
  equal parts, a protocol for the whole permutation can now
  communicate up to (1/2-lambda)n bits, for any fixed positive
  slack lambda, rather than roughly n/3. Local computations need
  not be small. For a wire order with small total gate span, the
  sufficient leading coefficient on n^2 rises from 1/6 to 1/4,
  and for gates on consecutive triples from 1/12 to 1/8, each
  with fixed positive slack. The proof uses separate mixing of
  coordinates within the parts and reads the permutation graph
  directly. It does not split a rank term into reversible gates.
* [Statistical cuts](binary-route/statistical-cuts.md) randomize
  whole intermediate states and give exact functionality with
  negligible statistical distance under compatible layer schedules.
  Section 2 also recovers unique-path networks from the table.
  [Observable cuts, Q107](observable-cuts.md) recover hidden states
  up to harmless local changes even for the iteratively refined
  dependencies in (107.1). All spellings qualify if some listed
  schedule works and the transition widths have the stated slack.
  This permits examples where every output depends on every input.
* [Diagonal completion](review-q9-q11/sweep-parity.md) covers
  one pass over all targets, even with arbitrary quadratic
  interactions between already updated and still untouched
  wires. The two within-side quadratic ranks must each stay
  bounded per step. A pass can contain order n^3 elementary
  gates; there is no implication from the gate count alone.

The issue is coverage. No graph split, schedule with the
required width, or qualifying equation system is guaranteed
here for an arbitrary polynomial-length circuit. The following
**separate** general route still uses
computational assumptions even though its missing code does not.

**Latest general progress, 20 December.** The [counting
argument](row-compression.md) and [shuffled batch](
shuffled-code.md) reduce the unrestricted scalar step to
a code for random data, **with no security requirement on
the code itself**. Here is one sufficient version. Draw an
independent uniform m-bit row b and fair binary matrix A.
Give the encoder b, A and a public list made from rounded
A x values and independent offsets, as in Q105 Section 1.

* Send m-1 bits in total. The decoder must reproduce b A
  exactly over the integers and predict a single high bit
  of the offset row sum on the list. It can read the same
  public list. It does not get b A separately.
* It suffices that both the exact label and at least
  1/2+1/sqrt(n) fraction correct on the batch hold with
  probability 1/2+3 n^(-c) or greater, for a fixed positive
  integer c, at the Q105 sizes and decoder price. Other
  savings have corresponding thresholds. The coefficient
  distribution and all successes are joint, not marginal.
* The proof hides a unit in one integer counter using the
  fact that different rows must sometimes use the same
  successful code. A shuffle and a zero reference let the
  same code supply every estimate. Verification before
  printing and a full-row fallback ensure exact final bits
  even on bad tapes. The two ordinary inputs are Q29's
  raw comparisons and the ordinary Q90 selector.

**Still open:** construct the code at this rate and price.
The one-bit saving is a counting threshold on an intermediate
message, **not** an achieved saving on circuit length. Even
a proof of the scalar conclusion would require completion
of the full array and same-wire checks. [Arithmetic](
row-compression-results.json) caught a sign/index error in
an earlier telescoping formula. Both (105.5) and [the
partial-list (4)](binary-route/print-composition.md) now
start from the finest scale and **add** the corrections.

**Other routes.** [Partial lists](binary-route/print-composition.md)
use opposite narrow intervals and allow arbitrary answers
outside the list. [Multiple changes](review-q9-q11/joint-many.md)
handle any nonempty collection of activated free blocks by
completing at the last changed block. They still need a
short printer with a comparison guarantee. These independent
proposals are separate from the Q104-Q105 counting proof.

**Earlier transfer.** The [forward
table](binary-route/forward-table.md) and [Q103](
one-bit-print.md) implement the previously missing unit change
*inside a different scalar construction* using only the ordinary
inputs. There is no separate secret-dependent column publication
to simulate in that step. The cost is another obligation, now on
a deterministic function of supplied binary rows and columns:

* Print a five-state program for the high bit of the addressed
  inner product modulo P. All sums are far from both boundaries.
  In the comparison only one row changes. Each of its sums moves
  by at most m least units, and every bit stays the same.
* A whole-program gap <=1/4 suffices even given both arrays.
  Literal tables give zero gap but take too many letters. We
  still need a construction with a fixed exponential saving.
  An ordinary arithmetic program alone gives no such comparison.
* Q103 makes P at most I poly(n), independently of the number
  J of columns. Its single-bit query uses a shift chosen from
  **all** reference rows. The issuer can compute that reference
  in generation; the printed program does not contain it.
  Section 1 gives sufficient prices even for unequal splits.
  [Rounding and attachment checks](one-bit-print-results.json).

**Alternative without a printer.** [Q102](fixed-columns.md)
reduces the numerical route further: just **3,200 columns**
of (101.1) suffice if the complete joint gap can be bounded
by 1/2. A linear number in n suffices at the weaker rate
below. Wide fresh coefficients give two translations of a
sum using the same fixed number of original hidden multipliers.
[Finite counts](fixed-columns-results.json) check the elementary
identities; they do not prove any gap.

**Further alternative.** [Joint bases](
review-q9-q11/joint-bases.md) localizes the change in the actual
raw attachment. The complete modified-output comparison is
proved there. So is comparison after deletion of any one
selected block, even retaining its smoothed contributions.
The honest-to-modified change with **all** blocks present
is unresolved. Marginals do not establish it.

**Earlier reductions.** Both the row and
column counts in the separate numerical task can now be
polynomial in **n**, not just in N=2^n. This holds for
unrestricted scalar formulas, and retains the Q99 rate.
There are two distinct reductions:

* [Q101](direct-small.md) needs just the small restriction
  of (98.10). Only one numerical response changes. A public
  expansion reuses that response across independent groups
  after a small translation on the unmarked side. A single
  sum constraint makes an overlap in **one** group enough.
  This proof does not invoke a separate selector comparison.
* [Q100](small-bank.md) changes a single matrix entry in
  a different record with independent public matrices. The
  optional selector in Sections 5-6 transfers this to a
  change in just **one prescribed column** of a related
  record with different noise widths. This uses the scaled
  coefficients of the [independent variant](
  binary-route/scaled-handoff.md). Another [variant](
  review-q9-q11/spreading-rows.md) admits simultaneous
  changes on many rows via linear filters and coloring.
  These variants are not proofs for each other's laws.

**Open on this route.** Prove the joint bound in (101.9) or
(100.11) in the sense of ruling out the indicated large gap,
or replace the generation while retaining the fixed-record
switch. A bound by 1-2^(-ceil(n/4096)) at all enlarged
nonuniform poly(N) sizes suffices under the raw comparisons.
**No such estimate has been proved or assumed.** Dimensions
polynomial in n do not relax these sizes. The bit issuer is
not the full array or physical same-wire construction.

**Earlier scalar reductions.** [Q98](slot-amplification.md)
and [Q99](slot-batching.md) return the correct **bit** on every
tape for the unrestricted scalar inputs. They reduce the needed
comparison to a separate numerical calculation generated without
a circuit or truth table. Q98 sums all the row masks into one
field. Any one appropriately generated block can then remove
the selected secret in the spelling proof. Its signed product
argument suffices with a one-block gap strictly below 1/2.

**Stronger rate.** [Q99 Sections 1-3](slot-batching.md) use
independent raw records on disjoint strips. Within a single
comparison record, the proof can average over many independent
groups of columns conditional on the common row data. A proved
one-block gap at most 1-2^(-ceil(n/4096)) would suffice for
negligible scalar gap with length below 2^(3h/4) eventually.
It even suffices to rule out the particular one-sided outcome
(99.3). The rates are **sufficient**, not attained estimates.

**Smaller numerical target.** [Independent bank](
binary-route/column-handoff.md) has only poly(n) columns and
fresh expansion after the bank is drawn. Its (2) needs only
binary multipliers at scales 1 and p. The note proves the
reduction from the row to column change, a fixed-bank spelling
switch, the zero-offset insertion and amplification. Q99
Section 4 extends the rate to this different law. The records
in the two reductions must not be interchanged. Arithmetic
checks: [Q98](slot-amplification-results.json), [Q99 and
bank attachment](slot-batching-results.json).

Q100-Q101 now give smaller sufficient tasks. Separate
comparisons of the row labels and the columns still do
not supply a joint proof.

[Independent Q92 continuation](review-q9-q11/rounded-votes.md)
offers another general route. The signed accuracy of an
individual proposal may be zero: its squared correlation
after fitting on blocks is what matters. The tag-only option
has statistical comparison by (4); the mass of sufficiently
good fits remains open. This separate transfer is pending
full review.

**Previous table result.** [Q97](increasing-walks.md)
removes the shift-agreement condition of Q96. Take walks
whose row numbers strictly increase. Two different walks
with the same start, finish and net shift give an exact
reading of the latest row, after deleting their common tail.
An earlier row may now occur **twice**, at different addresses.
The walk count bounds how many full reference rows need to
be stored. This works even if the two shifts of each row are
completely unrelated, with no supplied graph. [Section 4](
increasing-walks.md#4-consequences-and-first-open-step) states
the same-wire consequence and the **separate** conditional
use on residuals. The latter requires a property not shown
for the Q89 publication. No unrestricted result is claimed.

Two independent direct Boolean reviews, [first](
binary-route/hidden-edges.md) and [second](
review-q9-q11/row-certificates.md), give another proof via
directional differences. The second review's Section 2 improves
the cost of s shifted requests to one J-entry table to
poly(n) J sqrt(s); Q97 incorporates this bound. Its separate
fiber-routing application is not needed in Q97. Both the
monotonicity wording in Q95 and the stray line in Q96 have
been corrected. [Finite checks](increasing-walks-results.json)
include shared tails and different offsets on repeated rows.

**Previous constructive result.** [Q95](row-certificates.md)
uses short equations between shifted rows. Greedily store a
row only if no checked equation can read it from earlier
stored rows. Every remaining row then needs exactly one
equation and no recursive reading of other equations.
Different occurrences may use different column translations.
The price is bounded in (95.4)-(95.5).

[Q96](hidden-edges.md) gives a **restricted unconditional
same-wire construction**. Each good truth row can be the XOR
of two arbitrary dictionary entries, shifted, plus a bounded
sum of functions with many periods. With sufficiently few
dictionary names and relative shifts, any large set of rows
contains a short cycle. Its dictionary terms cancel. The
compiler finds the resulting short programs **without** the
graph, dictionaries, or period spaces, by using the common
table. See (96.1)-(96.5) and Section 3 for the exact rates.
This is not known to hold for every short input.

There is a separate application to the **encoded** Q89:
it would suffice for the residuals, not necessarily the
individual bits, to cancel on enough short shifted equations
up to a small lift. No such property of Q89 has been proved.
Changing the tags to graph differences would require a new
joint proof, including the selected-row step. The two
applications must not be interchanged.

**Previous table result.** [Q93](affine-residual.md)
lets each truth row choose from its own list of predictors.
If the right choices would leave a common binary correction of
rank r, the compiler needs neither those choices nor the space:
it uses elimination and increases the rank to at most r plus
the largest dimension contributed by r rows' choice spaces.
[Section 3](affine-residual.md#3-from-scalar-bits-to-positive-reversible-words)
gives an unconditional restricted **same-wire** construction via
Q32. For example arbitrary unknown row functions on c-bit
public summaries can be added to a rank-r table when
2^c (1+r) fits (93.6) and the summary lookups meet their price.
This is a sufficient table condition, not a bound for all inputs.

**What not to rely on.** [Q94](phase-contrasts.md) builds a
list by signed sums and rounding, with one binary correction.
Section 3 gives an explicit grid criterion. Section 5 proves
a limitation: when the list is fixed by a record with a
function-independent middle law, k options and correction
rank R with k R <= I/8 cannot suffice for all shallow tables
in the stated range, even with inverse-polynomial success.
This does not cover table-dependent lists or records comparable
only on equal functions. Section 6 shows why a verified output
from a directly samplable middle law, if available, could give
statistical comparison. The Q92 proof does **not** give that
joint sampler. [Small checks](phase-contrasts-results.json)
include examples meeting the greedy rank bound with equality.

[Q93 review](review-q9-q11/affine-residual.md) checks the
rank rule and proposes additive exceptional-row cost and
mixed differences. [Q94 review](binary-route/phase-contrasts.md)
checks Section 5 with the stronger k R <= (1/4-c) I for any
fixed c>0. It also proposes an exact compiler when the unknown
bilinear labels switch infrequently on the two axes. The new
extensions are recorded separately pending review.

**Current computational target.** [Q92](rounded-offset.md)
reduces the scalar stage to one random bit problem. Draw a
uniform matrix A and two independent uniform keys x,x'. Publish
A and the leading bits of A(x'-x). A proposed algorithm sees
this public data and *one* key. With x it should issue a short
program that predicts the leading bit of A x at a random row
with positive bias. With x' its entire output program should
compare to the first, even given both keys. The utility and
comparison draws are identical. One fixed precision suffices,
potentially just one public bit per row. The key length is
polynomial in n.

**Unresolved.** There is no such short issuer proved here.
This is a construction target, not a new hypothesis. Q92
derives the transfer using ordinary dyadic inputs and the
[shared columns](review-q9-q11/half-turn.md) from the Q29
review. It accounts for correlations across blocks by
regenerating every other block with the very same pads.
[Finite checks](rounded-offset-results.json) cover only the
algebra, threshold counts and size exponents. Comparison B
still requires the issuer and full array and same-wire checks.

The [joint audit](review-q9-q11/rounded-offset.md) confirms the
context regeneration and gives a compact common pad. With a
uniform issuer over the parameter range its price improves from
2^((1-gamma/4)h+o(n)) to 2^((1-gamma/2)h+o(n)) before slack.
A [separate reduction](binary-route/rounded-offset.md) via
[the single-mode calculation](binary-route/unit-phase.md)
allows a rarely accepted phase estimate and a constant relative
margin for the comparison of retained records. It changes the
utility and control requirements, uses independent banks, and
is pending full review. Neither review constructs the issuer.

**Alternative route.** [Q91](unit-phase.md) has only one mode
and independent uniform inputs in its utility test. Its comparison
instead changes a private query by a direction in a separately
generated matrix experiment. Two step sizes handle rounding
and carries. Section 6 gives an alternative with a single
kind of move and an extra relation in the proof. The [full
review](review-q9-q11/unit-phase.md) reduces the cost there
to one comparison per column per direction: add the same w
to every translated query, then retain w in the simulated
columns. The change of variables for the current column
regenerates all preceding columns by differences of shifts.
See also the [arithmetic checks](unit-phase-results.json). Neither task is
assumed or solved; they bypass the missing Q90 comparison
by changing which fields are actually published.

**Earlier direct construction, 20 December: plaintext output.**
[Q90](plain-pivot.md) returns the actual bit on every tape in
a five-state program of length 2^(h/2+o(n)). It uses two
different powers of two as moduli. A noisy selector suffices:
the row fields absorb the selector errors, and two independent
boxes in the proof absorb both small errors and whole multiples
of the inner modulus. The comparison works for changes on a
preselected subpower number of rows when paying for their
individual directions from the outset. That price does not
scale to every row. The [review](review-q9-q11/plain-pivot.md)
gives an exact deterministic correction for each selected
row and a different two-sided comparison. The latter moves
one shared correction, not independent ones on every row.

**First open step.** For the short general version, ordinary
decision LWE covers selecting a row. To prove the spelling
change I currently need to add a rank-one term to the column
table. Both versions read the right bit, but I have not proved
the change of the complete distribution. [Equation
(90.8)](plain-pivot.md) keeps both missing terms explicit.
No new assumption is made. Neither this step nor the earlier
encoded comparison proves the other.

**Different construction, 20 December: an encoded output.**
[Q89](two-column-shift.md) implements a whole-record
comparison for the shallow Boolean step using ordinary LWE,
DDH and short exponent indistinguishability at the stated
nonuniform sizes. Two column tables suffice. The row masks
are correlated in the real sampler; changing one encoded
product makes just the selected mask independent. Both
columns can then be simulated using the unencoded shifted
transcript and the common function. No D12 postcondition
or other evasive implication is used. The [internal
review](review-q9-q11/two-column-shift.md) checked the
joint comparison, including the two simulated columns.
The [second review](binary-route/two-column-shift.md) also
checks the proof and gives a restricted exact interpolation
when the inner left-branch functions have short public spans.

**The output type matters.** The short record evaluates to
a group element whose exponent has a lift near zero or
half the group order according to the answer. This is not
a returned bit. The bound is too large for the earlier
explicit short-list circuit. There is no literal same-wire
NCT construction from this statement yet. The next design
goal is a version that issues an *exact usable relation*,
while retaining the joint comparison and the size saving.

* [Exact cancellation of one field](review-q9-q11/cancel-fields.md)
  uses a correlated column mask whose uniform part cancels in
  every honest reading. The author gives an ordinary comparison
  argument with a polynomial residual multiplier on the short
  exponent width. This is a separate encoded variant pending
  review, not a way of implementing Q90's column change.
* The [independent-source variant](review-q9-q11/two-column-shift.md)
  publishes the shifted transcript as numbers and a separate
  correction in the group. The proof translates a uniform
  matrix by a term involving the selected row; this cancels
  that row's secret from the correction. With the stated
  dyadic matrix premise and two binary projections, the
  worst-case exponent error drops from 2^(11 n^2) to
  2^(2 n^2 + O(n log(n+2))). This still does not yield a bit.
  Its separate list-based construction requires a short
  public list on zero outputs; the rounding bound does not
  provide the requisite list size for the quoted price.
* [Q88](encoded-batch.md) gives a publication with plaintext
  corrections. Compare two batches differing at one row with a
  small image change. The [two-row variant](review-q9-q11/group-tags.md)
  eliminates the extra block when group outputs suffice.
  Its ordinary-DDH-only result controls rank, not error magnitude.
  Q88 Section 1 includes the user's general source argument:
  the one-element comparison is needed for the chosen law, not
  a min-entropy bound. With fresh uniform bases a single ordinary
  DDH comparison handles all products sharing one exponent.
  The rectangular product step consequently takes min(k,I)
  DDH comparisons instead of k I, with the indicated statistical
  charge. This does not reduce the number of short-source changes.
* [Exact cancellation](binary-route/group-tags.md)
  is proved for supplied corrections in a public
  dictionary. Its two-sided point identity is an
  algebraic coupling only; programming the joint
  transcript remains unresolved. There is no claim
  that the Q89 errors meet the dictionary condition. A subsequent
  [paired-column construction](binary-route/paired-columns.md)
  handles private horizontal factors shared on public address
  sets if the change is separately linear on each set. Aggregate
  linearity without that restriction is not covered there.
  The [aggregate variant](binary-route/aggregate-columns.md)
  handles equality alone under a public incidence price bound
  and separately reduces residuals to multiple hits. No
  unrestricted incidence bound follows from the hit counts.

**Alternative binary reductions, 20 December.** In each route
we are still missing the short publisher: a way of issuing a
program from either of two representations such that the
**whole description** compares, even given both representations.
The two procedures see different inputs. Ordinary generator
security is only used on independent seeds when their values
suffice. None of the following publication tasks is an assumed
primitive or a new hardness assumption.

**Current binary task.** Issue a short program
taking **one binary input string and a public matrix**. It
only needs to predict a parity at a random row of that matrix.
In a different experiment the matrix is sampled with prescribed
parities on the difference of two strings. The entire program
must compare when issued on either string, given both. The
targets at this intermediate step need not even agree everywhere.
See [Q83 Section 1](parity-reader.md) for the precise draws.
Neither the comparison nor the ordinary gain alone suffices.
The original requirement is still exact action of every final
word and negligible gap in N.

* [Q87](projection-votes.md) separates **publishing prediction
  rules** from deciding what weights to give them. With constant
  comparison density one may supply a space of up to
  M^(2/5-epsilon) orthonormal directions with mean projection
  energy strictly above the raw comparison gap. Section 2
  constructs the calibration; Section 5 requires cheap evaluation,
  which does not follow from the dimension alone. This extends
  the [class selection proof](binary-route/protected-rows.md).
  The [independent review](binary-route/projection-votes.md)
  centers the fit to permit M^(3/5-epsilon) directions and
  gives a separate singular-value criterion for a sign grid.
  The unrestricted raw release is still missing.
* [Q86](vanishing-rate.md) instead allows the fraction of
  changed parity bits in the comparison to **tend to zero**.
  In particular one may take a dyadic rounding of M^(-sigma)
  for any fixed rational 0<sigma<1/4 at the specified widths.
  The [separate review](review-q9-q11/vanishing-rate.md)
  reaches c=r by sampling rows, with a polynomial factor in n
  in the parent-to-leaf ratio. No automatic transfer of the
  constant-density rank bounds to that endpoint is claimed.
* [Q85](weighted-parity.md) permits a **weighted vote**, even
  zero on most readings. For votes of size one when present,
  write p for the voting probability and t for the conditional
  correlation. Any fixed multiplicative gap below p t^2
  suffices, even at some inverse-power rates under the price
  in Section 1. The [review](review-q9-q11/weighted-parity.md)
  gives a separate constant-part rule, lower carry cost and
  shrinking margins subject to its (W5).
  The weight may depend on the response. The whole response
  including that weight is observed.
* [Q84](protected-rows.md) handles unweighted signs at **any
  fixed gap below squared correlation**. Keep one part of
  the rows unchanged at a time, multiply before repeating,
  then take majorities. [Review and extension](binary-route/protected-rows.md).
* [Q83](parity-reader.md) proves amplification at initially
  smaller constant tolerances by projecting random matrices
  while preserving one prescribed action. It uses the
  [two-leg split](review-q9-q11/plain-iid.md) on iid error
  bits: the same private coefficient works twice and becomes
  a mask only after both argument changes. [Independent
  audit and three-copy variant](binary-route/parity-reader.md).
  The correct root width includes both the zero column in
  the tensor and W. The inner route needs only the ordinary
  binary decision term at the base width; the separate array
  and outer terms are unchanged.
* [Q82](row-marks.md) is a different reduction. There is only
  one random matrix, acting on a list of independent optional
  symbols. **No dense private coefficient** occurs in its
  remaining task. A random matrix split hides the tensor
  structure in each comparison; the paired matrices are iid
  conditional on their common coset. The [audit](review-q9-q11/row-marks.md)
  also gives a disjoint-list alternative. The [iid split](review-q9-q11/squares.md)
  supplies the input law. The [one-AND implementation](binary-route/one-and.md)
  gives identical words on specified correlated changes and a
  separate partial comparison on unrestricted inputs. It does
  not give privacy for independently changing lists.
* [Q81](single-squares.md) is a simple binary
  calculation on the unrestricted route. Each address needs a
  **linear calculation plus one AND**. The AND marks one point
  or none in each square. Both descriptions use the same public
  matrix. Splitting into P=ceil(log2(n+2)) parts removes
  collisions, and a mean absolute correlation d in one part
  gives at least d^P after recombination. A literal program
  costs M^(23/24+o(1)) in summed options. The [first review](review-q9-q11/squares-checkpoint.md)
  checks the order of the replacements. The short program is
  **not private**. Section 2 specifies exactly which comparison
  and which weak accuracy guarantee still need to hold together.
* [Q80](quadratic-blocks.md) gives the underlying quadratic
  reduction using ordinary binary LPN, without a local generator
  premise. It allows several marked points per square. Its
  accuracy criterion is on the marked input only, with a
  uniform target table. The proof estimates useful addresses
  separately for each attempted public matrix; it does not
  apply the ordinary comparison conditional on selection.
  The separate outer inputs are unchanged.
* [Q79](two-ends.md) is an alternative via Q76. Give each
  slot two possible sources of private randomness. Switch
  the other slots in its row to the other source before
  simulating the slot. The [review](review-q9-q11/ends.md)
  shows that only the left private state must be disclosed
  in this switch. It also gives a better placement schedule
  and a partial construction: the two ends can produce
  matching public tags but not yet a useful private reading.
* [Q77](twin-sums.md) reduces the batch problem to a **comparison
  between two keys for one list of small modular sums**. Publish
  a useful program given one key; its complete description must
  compare even given both keys and the input preparation. The
  high bits agree at every address, with slack. Only the middle
  step gets this extra context. The [independent review](review-q9-q11/twin-audit.md)
  checks the loss eta + 4 E(L0) + beta. It also gives different
  tasks with shorter signed inputs, or an unweighted intersection
  count with every public pattern having the same weight.
* [Q78](hamming-pairs.md) replaces the modular sums by **Hamming
  distances to public patterns**, read modulo the square root
  of the length. The two private strings are almost independent
  uniform before revealing public data, not conditional on them.
  All readings are correct for either string, including extreme
  padding choices. The [other distance version](review-q9-q11/twin-audit.md#6-alternative-one-hamming-distance-uniform-query-marginals)
  uses a single shorter correction block. In both, a cheap
  literal evaluator exists but is not a private publication.
* [Protected shares](binary-route/shares.md) implements a
  **partial** batch publication using ordinary binary LPN and
  an ordinary local generator. The printed part compares given
  all original keys. Only one private vector remains for all
  slots and addresses. A sublinear number of linear checks at
  each address can be publicly answered exactly, even dense ones.
  The proof does not authorize releasing that last vector, or
  give public readings with the necessary average correlation.
* [Q76](independent-batches.md) needs only a **batch of
  independent keys** for Q75's four-stream bit. A publisher
  can produce all the responses jointly using private setup.
  For one uniformly chosen slot, simulate the whole publication
  using its answer table and the other keys. No prescribed
  marginal law, common seeds, chosen inputs or public randomness
  are needed in this task. The other rows in a trial must not
  repeat across calls: a modular schedule enforces this, and
  reversible address changes let the bank remain shared.
  With subpower batch option counts, any fixed reuse exponent
  between 0 and 1/2 suffices. Section 5 charges separately for
  ordinary global controls. The reduction uses physical gates
  on the original wires and **does not claim** an ordinary
  scalar instruction list with the same bound. [Placement
  audit](review-q9-q11/batches-checkpoint.md). An independent
  [crossed-scan packing](binary-route/open-audit.md) does give
  ordinary lists at a different split: any fixed exponents
  0 <= alpha < lambda <= 1 suffice at saving xi < (lambda-alpha)/4
  under its price and batch rules. Its exact simulation by
  group votes has gain of order sqrt(d/r) using d columns per
  address for r slots, below the required rate at fixed saving.
* [Q75](open-cycle.md) uses four independently generated bit
  streams. XOR two, multiply by a third, add the fourth. The
  eight-link cycle has one parity restriction if every link
  passes, and otherwise no restriction. Even powers prevent
  cancellation of a useful signal. It builds on the independent
  [selector construction](review-q9-q11/paired-audit.md), whose
  Section 6 also gives short exact evaluators, **not** a
  security proof for their descriptions. These are two
  different sufficient tasks, both for arbitrary ordinary
  Boolean generators with the stated sizes and gaps. Sections
  4-5 of Q75 give intermediate variants. A [different one-key
  construction goal](binary-route/paired-audit.md) tolerates
  comparison gap proportional to advantage using a local
  generator, encoding, signed simulation and balancing. Its
  proof does not give that tolerance for the Q76 batch task.
* [Q74](triangle-reader.md) asks for just a product of two
  independent bit streams plus two independent masks. A weak
  average sign reading suffices. The compiler shares each
  record around a cycle, adding the parity of the three pairwise
  products of three public streams. This parity is fair on
  independent bits, isolating the desired reading even when it
  depends on other addresses. This uses no locality bound, but
  asks for negligible comparison gap. The [five-stream alternative](binary-route/frame-stream.md)
  uses a local generator and **one more** mask, allowing a small
  constant gap at its stated accuracy, or a coded average test.
* [Q73](paired-probes.md) asks for equality of two colors, both
  generated by the same four-slot rule. To compare hidden colors,
  correlate two probes on a sparse random set and subtract a
  third reading. The single-address contribution survives;
  the combined contribution of every other subset is small by
  pairwise independence and the sum of squared coefficients.
  [Context check](binary-route/paired-checkpoint.md) and
  [score check](review-q9-q11/paired-checkpoint.md).
* [Q72](five-labels.md) uses public probes with a different
  five-color rule. Its [comparison audit](binary-route/five-audit.md)
  also allows any fixed inverse-power gap with a separate local
  generator. [Direct handoff](review-q9-q11/five-bp.md) uses
  a single ordinary priority array instead of puncturing in
  the inner step, or a different inner-product publisher to
  avoid even that array. Neither removes the outer terms.
* [Histogram alternative](review-q9-q11/i1-histograms.md):
  just two specific edits of a parity of paired zero tests at
  one input width suffice. It allows an explicit leaf exchange
  and a move of the private frontier. Neither is yet supported
  by a proved short program.

**Unconditional restricted result.** [Nonlinear summaries](review-q9-q11/batches-audit.md)
extend the table-only construction. For example, each output
sign in each direction can be a product of constantly many signs
with a different disjoint linear-size block for each factor
and a linear-size remainder. A factor can use everything outside
its block and an arbitrary message of a quarter of that block's
length. The compiler does not need the blocks or messages. With
physical controls it also improves the old translation price on
l bits with t saved directions from exponent l-t/16 to l-t.
The physical and five-state prices should not be interchanged.

[Translated votes](review-q9-q11/open-audit.md)
can use different large linear subspaces for different factors,
without receiving the subspaces. Section 4 implements the
algebraic publication on a restricted class of four Boolean
tables. This is **not** a utility proof for ordinary generator
inputs. Sections 5-6 give identical complete words, for example
when each bit in each direction has a linear-size binary formula
on arbitrary affine parity leaves. Another application allows
polynomially many Toffoli gates in a fixed number of groups with
the raw-input and external rank bounds of Section 6 in both
directions. The count of gates alone does not ensure these bounds.

**Direct route, 20 December.** [Q70](abstaining-votes.md)
asks for an ordinary bit prediction on part of a truth table.
The compiler gives the predictor a large set of points of one
fixed size. It can choose where to vote, abstain everywhere
else, be wrong on many votes and succeed only with inverse-power
probability. But the net score on the given set must reach
(70.1), and we need the **whole retained program or blank**
to compare for either input. All score tests use the common
table. Adaptive reweighting, counting sparse votes by random
parities, and point corrections then suffice. No encoding,
arithmetic assumption or separate obfuscator enters this reduction.

[Q71](volume-votes.md) **implements the weighted step on a
restricted class** and makes the whole compiler deterministic.
In each direction each output bit may use different local
rules, each on a coordinate subcube. On that cube the vote is
an XOR of two arbitrary bits, each missing some linear number
of free variables (the missing sets can be disjoint). Even
unit-ball inner products work. Require the average absolute
weight and margin-loss bounds (71.1). Charge a coefficient only
on the points where its rule applies. No bound on rule count
or worst-point overlap is needed; no rules are supplied.
This extends the overlapping OR application in kind to signed,
possibly conflicting votes. There is no proof of (71.1) for
all short sources. [Section 6](volume-votes.md#6-stronger-tradeoff-after-the-two-audits)
combines the [vote audit](review-q9-q11/abstaining-audit.md)
and [volume audit](binary-route/volume-audit.md) in (71.2).
For example with delta n omissions on each side per rule and
strict unweighted majority everywhere, average participation up
to 2^(delta n/800) suffices for exponent saving delta/51200.
These are proof arguments, not a practical implementation.

**Random restrictions.** A separate direct reduction starts
from a rare random affine slice on which one bit has a short
comparable program. A weak correlation with an **encoding**
of that bit also suffices; ordinary uniform accuracy alone
is not the same requirement. The following are alternatives.

* [Q67](random-slices.md) gives the decoder, stitching and
  comparison. [Q68](slice-cap.md) permits success N^(-kappa)
  for any fixed kappa<1/4 with suitable dimensions, charging
  for successes only. [Audit](binary-route/slices-audit.md)
  gives deterministic anchors and an uncoded block variant.
* [Q69](joint-slices.md) uses arbitrary overlapping flats.
  At dimension .49 n a success rate about N^(-.48) suffices
  for any fixed fractional price saving, but **all bits**
  must work and compare together on that slice.
* [Lift and audit](review-q9-q11/slices-audit.md) allow any
  fixed inverse power for one bit by asking at a slightly
  larger intermediate width. The final gate list still uses
  n wires. [Partial domains](review-q9-q11/partial-slices.md)
  allow just 2^w valid addresses at price 2^((1-gamma)w+o(n)),
  including fixed masks, some adaptive ones and nonlinear
  embeddings. Arbitrary adaptive masks can miss entire output
  bits. These reductions do not themselves make proposals.
* [Signal patterns](binary-route/issue-patterns.md) give an
  actual table-only algorithm when a bit factors through
  low-degree signals with sufficiently few joint values,
  even with unrestricted final processing. The proof pays
  for about half the log of the number of patterns.
  [Adaptive extension](binary-route/cap-patterns.md) permits
  unrelated signal families at the ends of decision paths.
  Section 3 explains why for some fixed signals a rare small
  range on random slices already implies concentration on a
  small global set of values.

**Other advances.** [Mixing short paths](review-q9-q11/mix-paths.md)
implements a mixture selected on the forward side alone with
the cost of (1). The individual paths can be full n-wire
permutations. Using source-dependent paths proves synthesis,
not a comparison, unless the common-law conditions hold.

[Q65](packet-code.md) gives an explicit binary code with a
short random anchor for each packet and a shallow decoder,
including repeated-root recovery. [Q66](average-issuer.md)
adapts the stream route below. It suffices to correlate at
one random address, with comparison gap at most a small
constant times the correlation. This changes the streams to
include an encoding and fresh ordinary pad. See the [vote
bound](binary-route/packet-audit.md) and [independent error
refresh argument](review-q9-q11/average-audit.md).
The initial publisher is still missing.

**Weak readings.** [Q64](four-stream.md) reduces the
two rate requirements of [Q53](triple-translation.md) together.
The new target has four copies of the same stream Z instead of
three. Compare a program for the XOR of four streams to one for
four fresh streams plus a public column making the two answers
equal. Give the observer both tuples of keys. A separate accuracy
experiment with independent uniform public column need only give
correctness probability (1+delta)/2 at each address. For explicit
delta>=2^(-o(n)), a sufficiently small fixed multiple of delta^2
as the comparison gap suffices. Both rates can be constants.
The public correction is the **same on both sides**. Conditional
accuracy is proved using the supplied keys in the comparison;
independence of repeated readings at a typical key is not assumed.
The remaining problem is actually issuing the short comparable
programs, not an additional assumption.

**Grid alternative.** [Q62](grid-translation.md) uses ordinary
DDH as a black box in place of a local Boolean generator at the
scalar step. One type of call uses three hashed grid bits multiplied
together plus two masks. [Q63](grid-correction.md) allows a weak
reader with negligible comparison gap. Replace a publicly printed
end mask by a uniform table **only in the test of correctness**,
never in the comparison of the descriptions. [Grid refinement,
Section 7](binary-route/grid-linear.md) shares this correction across
rows, so no short group-arithmetic reader is necessary for it.
Sections 1-6 give a different target: XOR just three hashes, with
the same public hash inside a call, on a larger cell representation
including cubic features. This does not claim linearity in the
original raw bits. The author proof uses one strip of the garbling
and differences from row-coordinate flips. Its public hashes are
independent of the source; private coefficients use key reuse or
permutation. Q64's two-rate result does not transfer automatically
to these grid targets. Neither grid publisher is constructed.

**Table-only subcases.** These obtain identical words for equivalent
sources under stated structural restrictions, without the grid or
any publisher.

* [Two nonlinear bank layers](review-q9-q11/pools-banks.md) can
  sandwich an arbitrary affine mixing layer, with independent
  unknown wire partitions of width <=(1-delta)n per bank. For
  constant 0<delta<=1/3 the endpoint table suffices for eventual
  poly(n) 2^((1-delta)n) gates before padding. The construction
  numbers common tags, aligns the other symbols by translations
  on the fibers, then computes the remaining linear map. There
  are extensions to changing bases and networks with a separation
  property. This is not a reduction of arbitrary words to two
  such layers.
* [Translation pools](review-q9-q11/menu-directions.md) require
  only a constant fraction of the translation permutations at
  each interior cut in a suitable pool, with no order or basis.
  Any spelling gives a private pool. The open part is supplying
  suitable common ones for every endpoint.
* [Adaptive depth reduction](binary-route/depth-transfer.md) charges
  a shared answer once. Its Section 2 bounds the degree by 416
  times the maximum path sum of individual approximation degrees.
  This includes o(n^2)-leaf De Morgan formulas on raw literals
  for bases of scalar output masks in **both** orientations,
  and selected shared circuits. Arbitrary NCT words need not
  present a decomposition with the required cost.

**Linear route.** [Q55](counter-recursion.md)
reduces the publication step [Q18](plain-linear.md) to two
constant rates. With public matrix A, column y, private vector
u and bit a, issue a short program reading A u + a y. For
accuracy, a random reading on uniform data should be close
with probability at least 2/3. For comparison, set y=A theta+e
with a random shift and small box offset; give the test both
keys and every public field. The whole program from (u,0)
should resemble the one from (u-theta,1). This is a separate
experiment from accuracy. The proof uses two counters and a
[correlated comparison](counter-product.md); it needs the
[shared public preprocessing](binary-route/counters.md).

* [Q56](counter-bit.md) needs just one bit with a fixed positive
  sine correlation and sufficiently small constant gap. An
  [audit and alternative](review-q9-q11/counter-bit.md)
  reduce this to a binary public matrix, one public bit per
  address and a single O(log L)-bit modulus. [Q57](window-bit.md)
  instead uses independent binary keys and sliding public windows.
* [Shared rounding](binary-route/window.md) reduces the window
  size by changing the comparison law. A short publisher works
  for separate floors of groups of up to four terms, or a single
  floor with at most two nonzero fractional terms per row.
  **The needed dense joint floor remains open**: it introduces
  a carry not supplied by these programs. Neither variant is the
  full publisher.
* [Q61](offset-dictionary.md) proves a short common dictionary
  exists for each fixed public table even with the joint floor.
  It also gives an efficient construction for a restricted
  class by using public random references. Existence for each
  table does not supply efficient common preprocessing. The
  bound (61.2) on fresh references is not proved in general.
* [Q58](erasure-comparison.md) and [Q59](erasure-counters.md)
  show how an accurate numerical issuer can have a comparison
  gap approaching one. [Q60](rare-overlap.md) allows gap
  1-delta when failure is at most c delta for a small fixed c.
  The [independent one-layer proof](review-q9-q11/erasure.md)
  is the preferred version: order 1/delta calls and one common
  carry suffice. Even delta an inverse power of L is allowed
  with a sufficiently small exponent relative to the length
  saving. Here delta bounds the gap complement, **not** a
  promised probability of a detectable blank.
* These alternatives do not assume the missing publication
  result. They leave the separate Q17, Q9, array and outer
  proof obligations intact, including exact endpoint checks.
  The original excluded dependency is not used as a premise.

**Binary route.** [Q48](xor-translation.md)
replaces the earlier matrix problem with one fixed binary
generator H and a public string W. Given W, one key s and a
mode bit a, issue a short program for H(s) XOR a W. Two tests
matter:

* With a=0, W and s independent uniform, each fixed output
  bit is usually read correctly, averaging over these data
  and the publisher's coins.
* For independent uniform s,t put W=H(s) XOR H(t). The
  programs issued with (s,0) and (t,1) should have small
  **computational** gap, even given both keys and W.
  The two intended tables are identical.

[Q49](xor-amplify.md) and [Q50](xor-recursion.md) reduce this
to achieving sufficiently small **positive constant** error
and comparison gap for a modified generator. In Q50, one layer
essentially squares the gap. Logarithmically many layers
suffice for negligible final gap in N, still with polynomial
cost. The algorithm does not depend on the desired decay power.
A [second proof and Q48-Q49 audit](review-q9-q11/xor.md)
uses fewer levels, polylog(n) seed bits per address, and even
allows averaging over public auxiliary field columns.

**Three-stream target.** [Q53](triple-translation.md)
takes H to be the XOR of three copies of the same stream Z
on independent keys. W is the XOR of **six** such streams.
The first program gets the first triple; the second gets
the other triple and adds W. The comparison test knows both
triples. No extra public input is needed. The fixed Z, gap
and error bounds are in Section 1. This uses the
[paired-column proof](binary-route/public.md) to absorb the
mode within the same recursion. Its Section 6 also enlarges
the allowed public preprocessing without charging for the
whole bank at each letter.

**Alternative targets.** The [additive variant](review-q9-q11/publish.md)
uses a uniformly random public matrix, one membership test
for an affine subspace and two ordinary masks. The
[erased variant](erased-translation.md) restricts each
publication to a random subset of addresses and removes one
reference bit. Its second formulation uses a fixed Boolean
predicate evaluated on lists of indices, with independent
binary labels in separate arrays. Even a single fixed lookup
predicate would suffice there; it is not solved for general
lists.

**Earlier binary version.** The [fixed binary version and Q50
audit](binary-route/xor-leaf.md) need only the same constant
number of input bits per address at every level. Here H is the
XOR of the local formula record, three generator masks and
one key bit times a uniform public column U. Include U in both
tests above, drawing it independently first. Stop the signed
expansion when two nonadjacent positions have been selected.
They already have independent inputs. This leaves only the
empty set, singletons and adjacent pairs to handle by deletion,
so a cycle suffices. The two fixed tolerances are explicit
in Section 1 of that note.

**First missing step.** Construct the program and prove those
bounds with a fixed power saving over writing the M-bit table
out in full. Direct evaluation is short but has no such proof.
The ordinary generator premise is used for independent pads;
it does not give the comparison above. None of the publication
tasks is adopted as a new assumption. These reductions preserve
the [array](binary-route/array.md) and [outer](review-q9-q11/outer.md)
proof obligations. The final word must be exact for every tape.

**New unconditional subcases.** [Q51](erased-translation.md)
gives canonical programs for real thresholds and simultaneous
affine equalities, including conjunctions. [Q52](tuple-margin.md)
covers arbitrary fixed predicates when the list can be split
into two projections with sufficiently few distinct tuples.
It uses only the requested signs, even when most pairs are
absent. Section 5 gives a direct identical-word reversible
compiler when each output bit on the prescribed forward and
inverse slices admits weak prediction under every weighting by
a pair of small public index maps. The maps can depend on all
live bits and vary between votes. No such coverage is known
for arbitrary polynomial-size descriptions.

**Earlier matrix reduction.** [Q47](redundant-frames.md)
reduces the scalar step for arbitrary polynomial input bounds to
publishing a **single bit** with a saving in length. At each
column it is the product of a 50-bit row, a matrix on at most
two address bits, and a 50-bit column over F2. The two vectors
use independent seeds and public column data. Three internal
proofs give the following tolerances on **ordinary** local
publications at each fixed address, averaged over that data
and the publication coins:

* [Direct decoder](redundant-frames.md), Sections 1-3: 1/2000
  error. Correct each transition before multiplying.
* [Two fits](binary-route/redundant.md), Section 3: 1/50 error.
* [Alternating duals](review-q9-q11/rectangular.md), Sections 2-4:
  any fixed error below **1/16**. This variant needs no separate
  link matrices and admits a change to just one vector component.
  A recursive majority operates on possible boundary values.

[Q47 Sections 4-5](redundant-frames.md) even permit a smaller
constant error averaged over addresses, depending on the saving.
The approximation is internal: the full final word is checked
and is always exactly correct.

**What is missing.** The short program itself, with all instructions
visible, must have negligible change under [two specified local
changes](rectangular-transfer.md) even with the two keys provided
in the proof. Neither equality of the bits nor the pseudorandom
generator premise proves this. There is no such publisher in this
checkpoint. [Q45](row-transfer.md) explains the independent ordinary
generator comparisons and why the shared columns cost a sum of
lookup sizes. [Q46](rectangular-transfer.md) uses binary rectangular
frames to avoid a private inverse. Its local bit reads only constantly
many selected seed bits with Q9's NC0 generator. The [Q45 audit
and alternative](review-q9-q11/transfer.md) use a different utility
relaxation based on selecting a complete path of successful slots.
The [array](binary-route/array.md) and [outer](review-q9-q11/outer.md)
handoffs still require their separate bounds. No new cryptographic
assumption is made.

**Unconditional results.** Two extensions do not require a
publisher or a security premise:

* [Rank descent](binary-route/rank-drop.md) removes the affine
  selector conditions on a graph with a sufficiently cheap membership
  test and sufficiently many independent low-degree relations.
  For example, delta n^2 independent quadratic relations save
  delta^2 n/32 enumeration bits before routing costs. Merely having
  quadratic defining equations does not guarantee this many relations.
  [Review](review-q9-q11/transfer-checkpoint.md).
* [Midpoint elimination](review-q9-q11/crossing.md) uses common
  labels computed from the endpoint alone. It handles certain
  pairs of low-degree maps toward a hidden intermediate junction,
  also with a separately affine middle graph. The [audit and
  extension](binary-route/crossing.md) permit nonlinear live
  slices and public overlapping covers when the prescribed
  spaces of functions generate the required input bits. There
  is no unrestricted supply of these spaces.

[Q44, Section 6](visible-rank.md) gives another deterministic,
assumption-free compiler under a bound on intermediate signals.
View each wire's values on all N inputs as one binary vector.
Span the input bits, output bits and constant one over F2.
If some computation of the permutation needs at most
**floor(n/50) additional independent vectors** to contain
every intermediate wire, the entire printed word can be made
identical for every spelling. The supplied words need not be
that computation. There is no restriction on the dimension of
the input/output span beyond its automatic bound. Generation
is polynomial in N and the input bound, with very large constants.
The eventual length is 2^floor((1-2^(-28))n), with exact
functionality on the original n wires. This is **not** a
bound of n/50 gates or a theorem for every linear-size circuit.

The [first review](review-q9-q11/visible.md) sharpened the
selector calculation and enumerated the affine slices at both
ends. The [second review](binary-route/visible.md) checked
the routing and cost and obtained the same range with different
slack. These are internal proofs. Q44 Section 7 also shows
how to reuse the allowance at cuts where all current signals
lie in the input/output span. This requires extra conditions
at high visible rank. The unrestricted gap is to handle
computations lacking either kind of witness, or to obtain
comparably cheap row tests and slices by other means.

**Other direct approaches.** Neither closes the general case.

* [Q41](shortening.md): it would suffice to find **one** strict
  shortening whenever the word is not shortest but every proper
  interval is. This needs only words up to one gate longer than
  the input bound. Repeated local shortening followed by first-gate
  probes gives a unique final spelling, even with arbitrary local
  tie choices. The simplest rule using just original segments,
  their inverses and individual gates fails in four letters on
  every n>=3. [Internal review](review-q9-q11/relays.md) found
  no blocking issue. There is no general local rule yet.
* [Q43](approximate-charts.md): tables of intermediate signals
  can contain redundant columns and even some **wrong rows**.
  It is enough to find many independent shifts keeping almost
  the same set of rows, together with the specified approximate
  affine projections in the existence proof. No projection has
  to be supplied. The compiler repairs the labels, limits the
  effect of changed colors via component sizes and makes one
  exact correction at the end. The missing step is to generate
  enough such tables from P alone.

The common representation behind the new searches is a
**frame**: the span of the current bits and the constant one
on all N inputs. Invertible affine changes at any cut are free
in the search, then printed using ordinary gates. The two
workers independently used this representation. Results and
reductions at internal scope:

* [First-difference repairs](review-q9-q11/frontiers.md) permit
  search spaces that depend on the supplied path; a first-step
  improvement on at least one of two disagreeing stopped paths
  would suffice. The rank search pays for excess directions per
  segment, not over the whole word. The note also checks Q40.
* [Signal spaces](binary-route/meeting.md) give closed Q39 updates
  under width or rank conditions, and an endpoint-only result
  from high-degree ranks of the forward and inverse tables.
  Those ranks can force short lists under arbitrary intervening
  affine gates. The note also checks Q38.
* [Q42](frame-lists.md) can list full frames in larger spaces by
  testing balanced output masks or differences of input rows.
  A coset density bound suffices even with linearly many extra
  coordinates. It does not follow from the dimension alone.
* [Row routing](binary-route/row-route.md) bypasses listing:
  overshoot up to any fixed fraction below n is allowed if the
  set of **rows** has a suitable low-cost membership test.
  The test may have a small error set. This uses a different
  property from the shifts of Q43.
* [Balanced joins](review-q9-q11/relays.md) instead allow
  increasing both the number of changes and their prices by
  exponential factors in n/log(n+2) at each balanced level.
  The proposed replacement of intermediate actions at joins is
  still missing. A factorization of P can be used to prove an
  endpoint-only search succeeds; it cannot be used secretly to
  populate that search.

**Meeting lists.** [Q39](meeting-lists.md)
isolates a direct route that requires no outside assumptions.
From each short word generate a polynomial-in-N list of equivalent
short words. It would suffice that any two lists for the same
permutation intersect, **including after applying the rule to its
own outputs**. They need no common entry across the entire family.
Random choices for polynomially many rounds would give negligible
statistical error between equivalent inputs. No such general list
procedure has been established.

**Four-slot result.** The [pair-update obstruction](review-q9-q11/patch.md)
refutes the concrete Q37 test below. A four-slot example forces
two contradictory exit-rate inequalities even for couplings of
the mixtures of all three positions. Allowing all pair factorizations
also fails in the stated fixed-block regime. This does not exclude
other metrics, context-dependent updates or wider windows.

**Positive alternative.** With constraints on shared interval
products, the same review gives strict contraction and exact ideal
agreement after one sweep of overlapping windows.
[Q40](window-cosets.md) characterizes the components for the
whole-window version by prefix cosets and eliminates randomness
by a deterministic left-to-right scan. A counting argument rules
out one fixed short-overlap schedule covering every literal Q35
root, before any preprocessing. Finding a general update is open.

**Amplification, 20 December.** [Q38](rescale.md)
shows how to amplify a **computational** comparison on a common
class by feeding the short output back as input. For direct
length-preserving n-wire lists even a guarantee of gap at most
1-N^(-a) on every equivalent pair in that family would suffice.
For the scalar task, a local change bounded by any fixed inverse
power of the enlarged address space suffices with the stronger
reusable output size in (36.4). Neither update has been constructed.
The proof estimates only the ordinary remaining computation,
not nested estimates, and uses nonuniform hardwired extremal
acceptance values. Releasing all the intermediate results would
not give the conclusion.

[Q36](reblocking.md) gives a separate sufficient condition via a
walk on short matrix layouts. It is enough to show that expected
graph distance between neighbors does not increase, under the
transition probability and support conditions (36.1). No full
diameter bound is required. [Q37](patch-certificate.md) makes
one version of this **update-design** question a single finite
linear feasibility problem with rational-function coefficients,
using patches of at most four slots and symmetry of the address
names. Its size is independent of the source length and parameter,
but it is enormous. The unit-cost instance is infeasible as above.
[Internal audit and extension](binary-route/weighted.md) checks
Q36-Q37 and permits different costs in each direction and a small
positive excess under (W1). Its partner swap simplifies Q36. It
also describes variants with context beyond the immediate pair
and rebuilds under subexponential closure without a known growth
rate. The feasibility of the broader certificate remains open.

[Q35](local-matrix.md)
reduces the scalar step for arbitrary polynomial input bounds to
invariance under **one adjacent transfer** on a fixed matrix alphabet.
The transferred operation is a single binary addition controlled by
at most one address bit. Intermediate products act on 50 binary
coordinates inside this proof only; these are not new output wires.
The path uses 2^(h+o(n)) transfers on lists of length 2^o(n), where
h is the scalar address length. The remaining array and outer
compilation still use their own hypotheses.
The unconditional short local construction has exact functionality
and at most 3/h plus rounding loss in total variation **per transfer**.
This does not yield negligible total error along the path. The
open task is a sufficiently stable short issuer. The local estimate
does not satisfy Q14's full-square simulation requirement.
[Internal review](binary-route/matrix.md) found no blocking gap;
the working-space conventions for blanks and inversion are now
explicit. The same note gives zero change for transfers with a
suitable representation of **one** prefix column. The
[algebra construction](review-q9-q11/gauge-algebra.md) gives zero
change for compatible algebras at each cut, including triangular
examples on all bits. Neither covers all transfer directions at
every cut.

**Latest unconditional results, 20 December.** These give identical
complete words, including on unequal spellings, on the stated classes.
All positive results here are internal arguments pending human review.

* [Projected equations](binary-route/project.md) can charge the
  approximation of the coefficients once for a whole system.
  Only the target coordinates must be forced. This allows long
  state recurrences with suitable observable checkpoints and
  nonlinear sweeps under the substitution width condition of
  Section 7, even in arbitrary affine input and output coordinates.
* [Products of equations](review-q9-q11/dag-products.md) allow an
  exponential number of terms in a binary sum of products of
  fixed-degree tests. The application to directed circuits charges
  choices used **together** in an expansion. A bound on single
  paths alone does not generally suffice. Neither of these two
  arguments covers every linear-size circuit.
* [Cylinder construction and Q32 review](review-q9-q11/cylinders.md):
  a new unconditional criterion for scalar bits from both directions.
  Products of a constant number of signs, each missing some linear
  number of inputs, need only give extremely weak prediction on each
  sufficiently large subset (Section 1 gives the exact size).
  Different products need not omit the same bits. This covers
  arbitrary **linear-size formulas at any constant**, linear-length
  oblivious branching programs of subexponential width, and circuits
  with sublinear internal treewidth and linearly many occurrences of
  raw inputs. The Q32 review found no blocking issue. At end sorts
  preserve all original labels in retained-first order as in P7.
* [Q34](branching.md) extends the application to adaptive,
  nondeterministic branching programs, including ambiguous ones.
  Subexponential size and bounded syntactic reads on just a fixed
  positive fraction of the coordinates suffice; readings elsewhere
  can be arbitrary. The sum of **individual syntactic maxima** in
  (34.1) matters, not just the maximum total length of one path.
* [Q33](adaptive-trees.md) gives a different regime: up to
  N^(1-epsilon) leaves and as many errors, adaptive tests on a
  constant number of fresh bits per node. Point corrections allow
  identical compilation without access to the witnesses.
* [Affine charts for banks](binary-route/banks.md) cover arbitrary
  independent affine changes at the two ends of a direct product,
  including a limited interface, with linear-size banks in bits.
  Its more general low-rank listing result needs extra hypotheses:
  its probability is over the family of endpoints, not an assurance
  for every endpoint.
* [Q31](bank-routing.md) implements low binary rank permutation
  graphs via temporary regions within the same register. The
  [review and stronger bound](review-q9-q11/banks.md) groups edges
  by support and limits the number of labels per bin. It is enough
  that r^(3/2) 2^k <= min(A,B), with k=floor(lambda n), lambda
  fixed positive, for the graph rank r across two banks of A and B
  **states**. The cost estimate includes a parameter L and N/L
  errors before sparse repair; it is not a pure r^(3/2) gate bound.
  In a protocol with matched initial and final bank sizes this
  permits (3/2)t+k <= min(log2 A,log2 B) for total communication t.
  A spelling with total gate span at most (1/6-epsilon)n^2 in any
  wire order suffices. For gates on consecutive triples this permits
  (1/12-epsilon)n^2 non-NOT gates. Earlier 1/24 and 1/8 span
  coefficients below and in Q31 are superseded in this setting.
* [Q32](fixed-subcubes.md) permits choosing a single set of live
  coordinates in each direction and compiling all its restrictions,
  instead of requiring random affine slices. For example each bit of
  the forward and inverse tables may have its **own** balanced input
  partition and communication protocol with (1/4-epsilon)n bits.
  No common protocol is needed, and the respective linear output
  masks, individual partitions, and protocols need not be supplied.
  The unrestricted missing step is a sufficiently short comparable
  program on the chosen restrictions.
* [Block transport](binary-route/transport.md) allows a different
  action around different loops of the block graph. The proof
  handles a class with all rooted types distinct in the chosen
  coordinates. It does not show that suitable intermediate charts
  can be listed from every short endpoint.

**Alternative general reduction, 20 December.** [Q29](shift-bit.md) and
[Q30](sparse-shifts.md) return to arbitrary polynomial-size input
words. At the missing step it suffices to publish a short program
for **one bit of the Hamming distance** between a row string and
a column string. All strings can have the same weight. They need
length about the square root of the number of rows, up to factors
polynomial in n. The bit is a specified binary digit, not the
whole distance or its comparison with one threshold. Public
rounding corrections use only the table of existing readings.
A change of the selected row in the proof leaves all requested
bits exactly equal. The algorithm must still make the **complete
publication** indistinguishable on those two inputs. We have no
such general algorithm. This does not assume FE, or replace the
excluded premise with another conjecture about the sampler.

* [Internal review](review-q9-q11/half-turn.md) checked Q29 and
  gives a deterministic alternative to Q30's hashing. Its Sections
  2-5 and 8 reduce the required utility to an inverse-polynomial
  advantage on a random cell and the comparison to a single
  noiseless sampled experiment on the whole square. The proof
  regenerates correlated data outside that square. It is not
  enough to compare the marginals of single cells.
* [Three restricted constructions](binary-route/overlap.md)
  handle bounded ordinary sums, concentration near a common grid,
  or close changes with a limited number of relevant carries.
  Q29 does not give those extra hypotheses. In particular its
  rounded operands are **not** known to have equal exact sums.
* [Ordinary majority](review-q9-q11/no-wrap.md) uses the publicly
  available value modulo a half turn. It requires a separate small
  approximation of the number of full turns and allows exceptions.
  This condition is not established on general inputs.
* A possible literature shortcut does not supply the stated
  interface. [Cheng and Goyal, ePrint 2026/1874, Definition 9.1](
  https://eprint.iacr.asia/2026/1874.pdf#page=65)
  uses distinct equality targets of a single common function in
  the satisfying case. At most one of those tests accepts an input.
  We need potentially many ones per row. This is a scope distinction
  only; no result from that paper is used as a premise here.
* Two other partial results are independent of Q29. The
  [local rewrite reduction](review-q9-q11/local-path.md) connects
  auxiliary layouts for arbitrary equivalent words by a single
  type of adjacent contraction. A common useful publication rule
  stable under each contraction is still needed. The
  [lookup construction](binary-route/lookups.md) improves the
  whole-program price of looking up a table at an XOR address
  to poly(b) 2^(3b/4) times the child predicate price for b bits.
  Its table compiler needs a suitable enumerable family of partitions.

**Additional results, 20 December.** Three ways to go beyond the
basic gate count, at different scopes:

* [Two-bank construction](review-q9-q11/chunks.md): unlimited
  internal computations on either side of a partition, with a
  linear budget on bits communicated. In particular total gate
  span below (1/24-delta)n^2 in some wire order suffices. This
  allows quadratically many gates at bounded range, or arbitrary
  polynomial size within the banks. A separator of width <=n/64
  in an ordinary circuit for the endpoint also suffices under the
  conventions there. The compiler tests binary matrix ranks on
  the table; it does not reconstruct the wiring diagram.
* [Q27](packet-labels.md): group points by common labels on
  edges. A set of representatives invariant under the matching
  and a supply of simple symmetries reaching it suffice. For
  n+floor(a/4) Toffolis, a=floor(n/2^28), and arbitrary affine
  gates, a sufficient additional rank condition is (27.3).
  [Independent review and extension](review-q9-q11/packets.md)
  replaces the dimension a there by floor(a/32) in better
  coordinates, using polynomial invariants of the matching.
* [Q28](packet-tags.md) instead processes the different changes
  of a short tag separately. No invariant set of representatives
  is needed, but a suitable tag map must be found on a polynomial
  list. An available small space containing the initial target
  directions works, even for completely unrestricted controls.
  Neither this nor Q27 yet removes both requirements. The
  [degree estimate](binary-route/degree.md) is a structural
  result on the conjugated translations, not a way to find the
  required complete gate lists. The [Q28 review](review-q9-q11/tags.md)
  also allows nonlinear tags selected by linear equations, provided
  the resulting labels separate sufficiently many possible images.
  There is no proof of that condition for all short words.

**Direct gate count, 20 December.** Start with
[Q26, Sections 4-5](two-charts.md) and the [additive group
construction](binary-route/rooted.md), Sections 2-4 and 6.
For fixed rational 0<lambda'<lambda<1 put k=floor(lambda n).
There is a deterministic table compiler with eventual public length
2^floor((1-lambda')n) and zero comparison gap for every endpoint
admitting **some** spelling with

    2 (#Toffolis) + (#CNOTs) <= 3(n-k) - 2.

NOTs are free in this condition. The actual input descriptions need
not have that form or the same length. This includes all spellings
with fewer than (1.5-delta)n non-NOT letters for fixed delta>0,
with appropriate lambda, and a larger class with three parts each
having polynomially many gates. For example take three arbitrary
circuits each leaving k coordinates untouched, with arbitrary
affine changes between them. The untouched sets may be different.
Exactness and the length rule hold outside the class as well,
but the comparison assertion is restricted to endpoints passing
the table test. The [count review](binary-route/count.md) also
allows a bounded number of shared parities among the controls,
and gives a separate search using constant differences on output
masks. At one wire the two endpoints necessarily have
different length parities; finite conventions are in the proofs.

**Why it works.** Color the table by chosen input and output bit
flips. Count how many different colored components are seen from
a marked record, up to isomorphism. With k independent translation
directions per side it suffices to have at most N/2^k such views.
Shared symmetries let one implement the different reorderings on
many copies together. The count bound above ensures success by
trying just pairs of coordinate subsets. With **unrestricted CNOTs**,
up to 3 floor((n-k)/2) Toffolis still give good spaces, but the
proof does not find them within the time bound for every spelling.
For arbitrary polynomial-length words even the existence of good
spaces is open. The stronger synthesis in Q26 Section 4 needs no
external group-size theorem or earlier conditional security proof.
There are further table-only selection tests using [which loops
change](binary-route/rooted.md), Sections 5-6, and [pair
displacements](review-q9-q11/rooted.md). The latter also gives a
direct construction for one matching under a bounded ambiguity
condition. None supplies the missing general choice.

**Other unconditional results, 20 December.** These give exactly
the same output word on equivalent descriptions at their stated
scopes. None requires a short witness supplied with the input.

* [Q22](threshold-layers.md) builds a short program from the table
  by learning a sequence of threshold rules on combinations of the
  actual input and output bits. The [review](review-q9-q11/layers.md)
  extends the sign dictionary to quadratic phases at the same
  constants, higher fixed degree at smaller savings, and selectors.
* [Q23](parallel-graph.md) can check n successive updates in parallel
  if a linear number of output bits in each direction can be computed
  early. [The residual-list extension](review-q9-q11/parallel.md)
  dispenses with **both** early computations if a linear fraction of
  the rules in a single complete direction has constant normalized
  weight. In both results the graph errors count pairs, not inputs.
* [Rank contraction on residual sets](binary-route/compose.md)
  gives a fixed saving for two layers of polynomially many unbounded
  AND/OR gates interleaved with unrestricted parity, in both
  orientations. Interior bits need not be visible in the final
  outputs. The extension to arbitrary fixed depth gives a **shrinking**
  saving, not the target exponent. The [review and extension](review-q9-q11/compose.md)
  also allows additional layers with short certificates for their
  activation patterns.
* [Q24](orbit-copies.md) generates one matching by reusing the
  same swaps across isomorphic copies. The [seed rule](binary-route/orbits.md)
  can identify usable translations under additional table conditions.
  The [review and refinement](binary-route/copies.md) also uses
  repetition **inside** a component, including connected examples
  with no commuting ordinary translation.
* [Q25](rooted-types.md) uses arbitrary automorphism orders.
  Its first proof uses the odd-order theorem. The [additive
  refinement](binary-route/rooted.md) avoids that dependency and
  gives the two-sided construction used at the top of this report.

**New direct route, 20 December.** [Q21](balanced-pool.md) reduces
the full same-wire problem to one shape of approximate calculation.
For a toggle of a single wire, take a random affine slice on 2a
variables and sum its last output bit over the last a variables mod
two. We need a program shorter than its 2^a-entry table by a fixed
exponent, with constant error <=2^(-200) and success probability
>=2^(-c a) on at least 1% of the slices. The complete candidate must
also have a security proof for **one uniform slice**, given both
spellings. The construction may use either spelling or the common
table. No such general algorithm is proved. This route uses the
earlier combinatorial routing, with no external security premise for
the conversion. It is separate from the conditional scalar route.

**Why approximate answers suffice.** [Adaptive pooling](review-q9-q11/pooled-slices.md)
reduces the error by asking for parities of larger sets of points.
[The half-density proof](binary-route/pooling.md) allows many
directions to fail. Q21 uses one standard shape of query, recovers
a table from differences and a few anchor values, and includes a
security argument for the whole adaptive selection and final word.

**Scalar construction target.** [Q20](binary-phase.md)
asks for a short program with just one positive average correlation
on uniform inputs. On a separate input law it must hide which of two
given keys produced its complete instruction list. The public column
has one bit per row, with a single modulus and no additive errors
in this last comparison. The first requirement alone, or even a
proof that the two readers usually agree, would not suffice.
The [phase reduction](phase.md) and [binary-key version](binary-route/plain.md)
lead to Q20. Both internal readers checked the implication, including
the use of extra shared tables per indexed public pair. It is not a
standalone bound counting those entire tables once per call.

**How this fits.** [Q17](rectangle.md)
factors the optional point as a product of two vectors and reduces
both signs to the publication of *linear maps only*. [Q18](plain-linear.md)
removes the position even from that last comparison. The only task
at this interface is to issue a short approximate program for
`Au + a y` (one private bit a), with the comparison (18.2)
between (u,0) and (u-theta,1) when y=A theta+e. The observer
knows A,y,theta,e,u. We have **not** constructed that issuer;
(18.2) is a proof obligation, not a new assumption. These steps
give a different route through Q9 from the sampled-line results
below. The [rectangle review](review-q9-q11/rectangle.md) checks
the second sign and modulus changes; the [linear review](review-q9-q11/plain.md)
supplies the two-counter simplification and exact honest marginals.

**Joint alternative.** [Batched affine releases](binary-route/batch.md)
give an actual short program for certain simultaneous changes. Applying
it to a general rectangle still requires the bounded table condition
(B7); dropping the integer carries in (B10) is invalid. The
[batch review](review-q9-q11/batch.md) also gives an exact binary
construction when a public system spans the required table, including
a class with multiple flags. General coverage is open.

**Binary route.** [Sampled lines](binary-route/weak.md) meet the
middle statistical comparison at full-publication scope, with a short
reader. The open part for that construction is accuracy, not the
middle comparison. [Its review](review-q9-q11/weak.md) gives a pooled
correction rule and sufficient average rank bound allowing outliers.
The available feature count does not prove that bound.
The [derivative construction](binary-route/derivative.md) couples
the coefficients involving line bits. The dictionary-only block
is still open. Another variant uses address-dependent projections;
its proof needs the simultaneous cancellation in (D10).

**Another route.** [Q16](selected-views.md) gives a public selection
and sparse repair algorithm that can use a different winning dictionary
in every square. The long line lookups are paid once, not once per
trial. A one-trial success probability of 2^(-m/2) for each fixed
square suffices. No general lower bound of this size has been proved.
This is a distinct, semantic scalar strategy. Its trial generator
must use the known truth table and public data alone.

**Amplification.** [Q14](vanishing-cover.md) shows
how to amplify a vanishing statistical discrepancy in the *joint*
selected-square law. [Q15](resilient-shares.md) additionally allows
a fixed probability of error below 1/2 for each individual field
symbol. Independent issuance across polynomial shares is essential.
The statistical step is between two intermediate laws, not an
assumption about computational gaps. The two surrounding computational
steps must still have negligible gaps in N. A construction achieving
both weak requirements at once is open.

**Outer handoff.** The [array and transition derivation](binary-route/array.md)
and [outer accounting](review-q9-q11/outer.md) take an arbitrary fixed
scalar saving, update the tuple parameter and retain a fixed gate-count
saving. For Q15, taking chi=xi/4 yields epsilon=xi/[144(8+xi)].
These are implications, conditional on the missing scalar publisher,
the independent ordinary comparisons with their stated budgets and the
full-deck shuffle theorem. The [shuffle check](review-q9-q11/shuffle.md)
matches the cited theorem and checks both amplification schedules.
The external preprint proof is a dependency, not independently audited.
Neither outer review imports the earlier excluded
scalar security proof. The length counts gates, not serialized bits.
Uniform fixed lengths for n=1 across both endpoints are impossible;
as in the outer review use the asymptotic convention with finite
exceptions.

**New binary route.** For a fixed common matrix and layout,
[line parities](binary-route/report.md) give identical complete
publication laws on equal tables with at most 63 exceptions per
square per column. [Q13](planes.md) also allows arbitrarily many
exceptions on one plane of a cube, plus 63 outside. The plane can
depend on a column class and differ between representations without
being printed. [Correlated covers](binary-route/cover.md) give another
exact case when the ordered collections of threshold sets agree.
These are restrictions on intermediate inputs, not conclusions for
general circuits. [Q12](square-switch.md)
programs one whole square at a time. The columns violating the load
bound fit in the erasure budget with negligible overflow probability.
The missing step is a rule for choosing those erasures (possibly with
extras) and simulating the choice under (12.3). Only the real rule
needs coverage. The [line review](review-q9-q11/lines.md) and
[square review](review-q9-q11/square.md) are internal. See also the
[binary checkpoint](binary-route/halfway.md).

**Review refinement.** The [joint review of planes and covers](review-q9-q11/planes.md)
confirms both restricted cases. Its last section supersedes the
extra-pad cost in (C6) of the cover note: use the common public
output map of Q12, keeping the actual table and public context.
The comparison can then omit all private tuples of the selected
square. Q12 alone needs a negligible bound on the resulting gap;
Q14 and Q15 replace that requirement in the specified statistical step.
For auxiliary layouts read the original V by its fixed index.

**Alternative target:** [Q11, section 1](positive-slot.md):
one short program for a modular affine reading with an optional marked
position, with just one positive change of vector and no private scalar.
The issuer does not know the comparison witness. A binary counter
implements both signs and the private coefficient required in
[Q10, sections 1 and 6](point-slot.md). Its sparse assembly would discharge
the missing step in [Q9, sections 1 and 5](common-affine.md):
publish a common binary matrix product with a short list of bit flips
per row. Two given decompositions have exactly equal values. We can
evaluate either one within the length budget, or print a wide canonical
table. No construction here both saves an exponent and hides which
decomposition was used on general inputs. This is an open algorithmic
task, not a premise.
The [accepted-shift alternative](review-q9-q11/slot-boost.md)
shows how local acceptance rules can suffice for that comparison;
its unnormalized successful laws still have to match.

[Q9-Q11 review](review-q9-q11/report.md), with
[intake](review-q9-q11/halfway.md): a separate same-model reviewer
accepted the conditional scalar reductions with qualifications.
The exponent, error budget, sharing, and order of refresh are clarified
in the revised notes. The review includes the complete finite error
ledger and an explicit exponent saving. It does not cover the
existence of S or the outer composition.

| Claim | Status | Input | Evidence | Review | Action |
| --- | --- | --- | --- | --- | --- |
| Q1: smudge, then choose a canonical representative | proved at author scope | public table and simultaneous small lift | [proof](quotient.md) section 1 | exact finite checks only | keep |
| Q1 applied to the old scalar publication | conditional | ordinary decision comparisons plus the unproved representation condition | [section 2](quotient.md) | no independent review | need different buffer or representation |
| Outer error fits a public row-specific code | proved at author scope | P11 arithmetic | [section 3](quotient.md) | not independently reviewed | does not include inner or buffer errors |
| Q2: deterministic compiler for graphs defined by bounded-arity tests on affine forms | proved at author scope, restricted | P7 routing and a new parallel batch argument | [proof](local-graphs.md) | partial finite checks only | keep; no internal witness variables yet |
| Q3: different bounded-arity systems on exponentially many mixed affine slices | proved at author scope, restricted | Q2 and simultaneous rank guarantee | [proof](sliced-graphs.md) | exact small rank checks only | keep; arbitrary short NCT inputs not covered |
| Q4: binary linear reconstruction from dense summands with extra parity witnesses | proved at author scope, restricted | Q2, Q3, P7 parity queries | [proof](parity-atlas.md) | small flats and filters only | keep; still requires a suitable dictionary |
| Q5: all quadratic permutations in either direction, more generally parity images of quadratic charts | proved at author scope, restricted | P7 parity queries and determinant recurrence | [proof](quadratic-images.md) | exact small coefficients and parity queries | keep; not a reduction from arbitrary short words |
| Q6: automatic discovery of hidden quadratic chart for bounded equation space and derivative exceptions | proved at author scope, restricted | Q5 | [proof](hidden-charts.md) | three graphs and small field identities | keep; a family has growing degree in both directions |
| Q7: weak prediction of coded parities to exact five-state scalar publication | conditional, author reduction | private predictor with a constant exponent saving and bias as in (7.1) | [proof](weak-prediction.md) | small algebra checks only | open: construct the predictor and audit the reduction |
| Q8: move a sparse correction to a common pad | conditional, author reduction | ordinary binary decision LPN at the stated rate and a still missing private publication algorithm | [proof](sparse-transfer.md) | finite probability and gate identities only | the switch allows a correlated list; need the short publication in section 3 |
| Q9: reduce shallow scalar publication to binary affine rows with sparse exceptions | conditional, author reduction | ordinary binary decision LPN, Boolean local PRG and a missing construction, not a new assumption | [proof](common-affine.md) | finite gate laws, shared expansion and substitutions only | need step 2 in section 5, followed by integration and audit |
| Q10: a single mark versus an empty slot suffices for Q9 | conditional, author reduction | ordinary decision LWE and a missing short slot construction | [proof](point-slot.md) | finite reindexing and placement checks only | prove (10.3) for a short implementation, with both signs |
| Q11: reduce both signs and the free scalar to one positive mark | conditional, author reduction | ordinary decision LWE and a missing short positive publisher | [proof](positive-slot.md) | finite carry and residual identities only | construct S for (11.2) without a witness at issuance |
| Binary lines: short joint publication under a load bound | proved at internal scope, restricted | fixed common H, equal table, both loads <=63 | [proof](binary-route/report.md) | [review](review-q9-q11/lines.md) | keep; no unconditional load promise for Q9 |
| Q12: high-load column count fits the erasure budget | proved at internal scope | Q9 honest draws, also raw alternate lists | [proof](square-switch.md) section 3 | [review](review-q9-q11/square.md) | keep; does not control overcoverage |
| Q12: one square comparison on released choices suffices | conditional | Q9 premises, missing cover construction | [proof](square-switch.md) sections 2 and 4 | same internal review | need (12.3) with the public data and actual G retained |
| Joint erasures from ordered cuts of the load scores | restricted exact law and conditional reduction | equal chains suffice; ordinary pad comparison for extra masks | [proof](binary-route/cover.md) | internal | no general guarantee for changing chains |
| Q13: two families of lines tolerate one hidden plane per class | proved at internal scope, restricted | common H, equal table, stated plane witnesses | [proof](planes.md) | [review](review-q9-q11/planes.md) and finite geometry check | no general plane promise |
| Q14: amplify vanishing joint statistical discrepancy | conditional | fixed-input weak issuer, Q9 ordinary premises | [proof](vanishing-cover.md) | [review](review-q9-q11/vanishing.md) | construct the weak issuer |
| Q15: tolerate constant fixed-symbol error below 1/2 as well | conditional | Q14 comparison on enlarged party templates, independent coins | [proof](resilient-shares.md) | [review](review-q9-q11/resilient.md) | need both bounds for one issuer |
| Scalar to same-wire NCT, every fixed saving | conditional | scalar contract, separate D13 ordinary comparison, external shuffle input | [array](binary-route/array.md) | [outer](review-q9-q11/outer.md), complementary derivations | do not read as a general sampler |
| Full-deck mixing rate at the outer dimensions | conditional | cited preprint, Corollary 1.2 | [internal amplification audit](review-q9-q11/shuffle.md) | source statement matched via PDF mirror | keep external dependency explicit |
| Sampled line masks, whole-transcript discrepancy and rank criterion | proved at internal scope, conditional utility | Q12 programmed draws; restricted rank for accuracy | [proof](binary-route/weak.md) | [review and pooled repair](review-q9-q11/weak.md) | W7 or another utility proof needed |
| Q16: many dictionaries with one selected line table | conditional | public trials meeting (16.1) | [proof](selected-views.md) | [review](review-q9-q11/selected.md), finite selection, rank and repair checks | prove adequate decoded success on general inputs |
| Projected derivatives and reindexing | restricted, author proof | common layout and cancellation at the stated scope | [proof](binary-route/derivative.md) | no independent audit yet | need (D10) or a different full comparison |
| Accepted portion of Q11 suffices | conditional | efficient local flags and weighted law (S1) | [proof](review-q9-q11/slot-boost.md) | no second audit yet | not implied by a numerical TV bound alone |
| Q17: two linear issuers per matrix reading suffice | conditional | ordinary comparisons and short Lin at (17.3) | [proof](rectangle.md) | [review](review-q9-q11/rectangle.md), finite identities | use larger tolerance in Q18 |
| Q18: one fixed point-free comparison suffices | conditional | Q17 and missing Plain construction | [proof](plain-linear.md) | [review](review-q9-q11/plain.md), finite counter checks | construct (18.1) and prove (18.2) |
| Q19: a global sine moment per precision suffices | conditional | shared Q18 tables and bit issuer family | [proof](phase.md) | [review](review-q9-q11/phase.md), [second derivation](binary-route/phase.md), finite phase arithmetic | no such issuer yet |
| Binary keys and one-bit public column | conditional | per-row bound and binary comparison | [proof](binary-route/plain.md) | combined with Q19 in Q20 | superseded by average utility below |
| Q20: one global cosine moment at one modulus suffices | conditional | short issuer satisfying (20.1) and (20.2) | [proof](binary-phase.md) | [review and tighter boundary bound](review-q9-q11/binary-phase.md), [alternate estimator](binary-route/phase.md) section 6 | construct issuer, not a new assumption |
| Joint affine release, both signs | proved for structured shifts, conditional for Q17 | common short table expansion (B7) | [batch](binary-route/batch.md) | [review](review-q9-q11/batch.md), Section 1 | carry obligation open |
| Binary projection and selector interpolation | proved at author scope, restricted | membership in a public linear image | [batch review](review-q9-q11/batch.md), Sections 2-4 | algebra checked, not independently certified | general coverage open |
| Adaptive contraction for pooled parities | conditional | approximate semantic programs for the required directions | [pooled slices](review-q9-q11/pooled-slices.md) | [review](binary-route/pooling.md), Section 1 | keep contraction |
| Half of the random injections per dimension suffice | conditional | table-only utility, Section 2 | [proof](binary-route/pooling.md) | subspace and restriction bounds also used in Q21 | generator not supplied |
| Q21: one balanced query on a padded toggle suffices | conditional | missing Section 1 construction | [proof](balanced-pool.md) | [first review](review-q9-q11/balanced.md), [second review](binary-route/balanced.md), finite tests | need both utility and full comparison |
| Q21 restricted cases by differences and tensor ranks | proved at author scope | stated directional or eight-block criteria | [construction](review-q9-q11/balanced.md), Sections 3-4 | algebra reviewed, no external audit | keep separate |
| Q21 restricted cases by label certificates | proved at author scope | residual coverage, including bounded affine lists | [construction](binary-route/balanced.md), Sections 3-5 | no external audit | no general coverage |
| Composition by rank contraction | proved at internal scope, restricted | fixed AND/OR depth with unrestricted XOR | [construction](binary-route/compose.md) | [review](review-q9-q11/compose.md) | fixed saving at depth two only without extra hypotheses |
| Local multipliers and upper activation rules | proved at author scope, restricted | (7) of the review or its disambiguation conditions | [construction](review-q9-q11/compose.md), Sections 2-5 | no second audit | arbitrary upper layers open |
| Q22: deterministic threshold compiler | proved at internal scope, restricted | (22.1)-(22.2) both ways | [threshold layers](threshold-layers.md) | [review](review-q9-q11/layers.md), toy votes | keep |
| Fixed-degree signs and selectors in thresholds | proved at author scope, restricted | (L1)-(L2) | [column differences](review-q9-q11/layers.md), Sections 2-7 | no second audit | no general coverage |
| Q23: approximate graph and two early prediction spaces | proved at internal scope, restricted | pair and program budgets of Section 1 | [parallel graph](parallel-graph.md) | [review](review-q9-q11/parallel.md), finite rank and parity checks | keep |
| Q23 without early predictions | proved at author scope, restricted | independent affine families with bounded mass and cheap verifier | [residual lists](review-q9-q11/parallel.md) | no second audit | growing-mass case unresolved |
| Q24: one representative per component type | proved at internal scope, restricted | (24.4), deterministic selection, D2.1 | [proof](orbit-copies.md) | [review](binary-route/copies.md) Section 1, finite swaps | keep |
| Diagonal-orbit seed selection | proved at author scope, restricted | table conditions on a fixed-size seed | [selection](binary-route/orbits.md) | checked in Q24, refined in [C5](binary-route/copies.md) | no general seed |
| Internal free actions of power-of-two order | proved at author scope, restricted | (C1)-(C2), ell>=3k | [construction](binary-route/copies.md) | adapted in Q25 | subsumed by additive price |
| Q25: all rooted types | proved at internal scope, restricted | (25.3), ell>=9k, odd-order theorem and D2.1 | [proof](rooted-types.md) | [review](binary-route/rooted.md), finite intervals and action identities | first proof, superseded |
| Additive rooted count | proved at internal scope, restricted | linear alignment and full group batching | [construction](binary-route/rooted.md) | adapted and checked in [Q26](two-charts.md) Section 4, small alignments | keep; no odd-order theorem |
| Q26: direct two-sided synthesis | proved at internal scope, restricted | count of rooted types on both sets of translation colors | [proof](two-charts.md) Sections 1-4 | [additional derivation](binary-route/rooted.md) Section 6, finite tests | use (26.4), not (26.1) |
| Q26: weighted gate-count theorem | proved at internal scope, restricted | (26.7) or distinct controls in the outer segments | [proof](two-charts.md) Section 5 | [count review](binary-route/count.md) Section 1, finite split and rounding checks | genuine search guarantee, not general coverage |
| Bounded-rank controls or concentrated masks | proved at author scope, restricted | fixed bounds r,j, criteria in Sections 2-3 | [further searches](binary-route/count.md) | proof read, not externally reviewed | no guarantee from Toffoli count alone |
| Q26 with unrestricted affine operations and only a Toffoli bound | existence of charts only | (26.6) and no condition on targets | [proof](two-charts.md) Section 4 | also in [additive proof](binary-route/rooted.md) | non-coordinate selection unresolved |
| Deterministic extension using loop counts | proved at author scope, restricted | induced actions on seed relations | [selection rules](binary-route/rooted.md) Sections 5-6 | proof read, no external audit | no general seed |
| Displacements and bounded ambiguity | proved at author scope, restricted | seed class tests or constant packet count and price (1) | [alternative](review-q9-q11/rooted.md) | proof read, no external audit | no general seed |
| Two-bank rank and span budgets | proved at author scope, restricted | low rank in one partition per matching | [construction](review-q9-q11/chunks.md) | coordinator proof read | deterministic; includes small separators |
| Degree dichotomy above n | author argument, not certified | common exceptional set per matching | [note](binary-route/degree.md) | not independently verified | does not supply synthesis |
| Q27: separating labels and invariant centers | proved at internal scope, restricted | (27.1), bounded displacement and inexpensive centers | [proof](packet-labels.md) | [review](review-q9-q11/packets.md), finite label and clipping checks | keep; not a consequence of the count alone |
| Polynomial invariant centers | proved at author scope, restricted | many distinct signatures or weaker projection condition | [extension](review-q9-q11/packets.md) | coordinator proof read | keep |
| Q28: split by tag differences | proved at internal scope, restricted | available h and (28.1) | [proof](packet-tags.md) | [review](review-q9-q11/tags.md), finite tests of transfer and total interval count | no general tag list |
| Nonlinear tag selection | proved at author scope, restricted | collision bound (1) for the invariant differences | [extension](review-q9-q11/tags.md) | coordinator proof read | unknown coverage in general |

### December continuation

claim | status | assumptions | evidence/artifact | independent check | action
---|---|---|---|---|---
Computational amplification, Q38 | proved at internal scope | uniform one-step guarantee on the relevant fibers | [proof](rescale.md) | [review](binary-route/meeting.md) Section 5 | one-step construction missing |
Intersection of closed lists, Q39 | proved criterion | whole states intersect on each pair in closure | [proof](meeting-lists.md) | [uses](binary-route/meeting.md) | no unrestricted menus |
Overlapping fixed windows, Q40 | proved at internal scope | specified overlap groups and private intervals | [proof](window-cosets.md) | [review](review-q9-q11/frontiers.md) | restricted |
Strict local shortening suffices, Q41 | proved criterion | shorten all critical intervals through s+1 | [proof](shortening.md) | [review](review-q9-q11/relays.md) and finite checks | construct a sufficient rule |
Raw segment dictionary for Q41 | refuted | gates, interval products and inverses | [four-letter example](shortening.md) Section 5 | same review and enumeration | rejection only at this scope |
Frame direction lists, Q42 | proved at author scope | (42.2) or successful pivot budget | [proof](frame-lists.md) | finite tests, no independent audit | need adequate cut spaces |
Approximate public charts, Q43 | proved at author scope, restricted | (43.1), affine projections and transition budget | [proof](approximate-charts.md) | finite tests, no independent audit | no universal source of tables |
Intermediate spaces under arbitrary affine changes | restricted | rank or width tests as stated | [frontiers](review-q9-q11/frontiers.md), [meeting](binary-route/meeting.md) | common representation arrived at independently | keep scopes separate |
Row membership and routing | restricted author proof | explicit D sequence and membership/transition bounds | [construction](binary-route/row-route.md) | coordinator proof read | supply spaces |
Balanced joins | conditional | parent-visible actions as in R2 | [construction](review-q9-q11/relays.md) | coordinator proof read | join rule open |
Visible-rank-independent synthesis, Q44 | proved at internal scope, restricted | h<=floor(n/50) | [proof](visible-rank.md) Sections 1-6 | [first review](review-q9-q11/visible.md), [second review](binary-route/visible.md), finite price and list checks | no general h bound |
Reuse across intervals | restricted author proof | visible boundaries, local h and high-rank end conditions | [corollary](visible-rank.md) Section 7 | not yet separately reviewed | keep scope separate |
Degree descent on low-rank rows | restricted internal proof | fixed-degree relation count and cheap membership | [proof](binary-route/rank-drop.md) | [review](review-q9-q11/transfer-checkpoint.md) | keep; counts necessary for this argument |
Two halves at an unlisted midpoint | restricted internal proof | degree and slice conditions | [proof](review-q9-q11/crossing.md) | [review](binary-route/crossing.md) Section 1 | keep |
Nonlinear slices and covers | restricted author proof | growth and feature-space conditions | [proof](binary-route/crossing.md) Sections 2-4 | coordinator read | no general cover |
One row, one slot, Q45 | conditional reduction | ordinary generator, local publisher | [proof](row-transfer.md) | [review](review-q9-q11/transfer.md), order checks | publisher open |
Candidate paths | conditional utility improvement | Q45 comparison, ordinary failure <=1/4 | [proof](review-q9-q11/transfer.md) | coordinator read | not an issuer |
Rectangular links, Q46 | conditional reduction | Q9 generator, one-bit publisher | [proof](rectangular-transfer.md) | [review](review-q9-q11/rectangular.md), finite tests | publisher open |
Redundant frames, Q47 | conditional utility improvement | Q46 comparison, (47.1) | [proof](redundant-frames.md) Sections 1-3 | [review](binary-route/redundant.md), finite tests | publisher open |
Two nearest fits | conditional utility improvement | Q46 comparison, ordinary per-address error <=1/50 | [proof](binary-route/redundant.md) | coordinator proof read | publisher open |
Alternating duals | conditional utility improvement | specified comparison, per-address error <1/16 with fixed slack | [proof](review-q9-q11/rectangular.md) | [coordinator check](redundant-frames.md) Section 5, order checks | publisher open |
Address-averaged error | conditional utility improvement | (47.3) or Section 5 tradeoff | [proof](redundant-frames.md) Sections 4-5 | not separately audited | no issuer |

Parity for masked frames | conditional reduction | small computational gap in n at a masked transfer or constant group gap | [proof](review-q9-q11/parity.md) | suffix estimate reused in Q49-Q50 | short issuer not known |
Joint panel publication | proved invariance, restricted compiler | common short dictionary for utility | [proof](binary-route/elementary.md) | row-space change and telescoping | not all schedules |
XOR transfer, Q48 | conditional reduction | ordinary local PRG and (48.1)-(48.2) | [proof](xor-translation.md) | [review](review-q9-q11/xor.md) and binary cases | weak algorithm open |
One-layer amplification, Q49 | conditional reduction | ordinary PRG, vanishing comparison gap, inverse linear error | [proof](xor-amplify.md) | [review](review-q9-q11/xor.md) | apply to equal tables only |
Recursive amplification, Q50 | conditional reduction | ordinary PRG, both starting rates fixed small constants | [proof](xor-recursion.md) | [audit](binary-route/xor-leaf.md) and finite interpolation, expansion, graph and size identities | no publisher |
Fixed binary version | conditional reduction | same kinds of rates, one extra averaged binary column | [proof](binary-route/xor-leaf.md) | cycle, cube marginal and nonedge accounting checked | extended by paired columns |
Paired columns | conditional reduction | fixed local core and three pads, no auxiliary column | [proof](binary-route/public.md) | Q53 and 31-vertex graph | use an interchangeable core |
Uniform matrix query | conditional reduction | fixed codimension, two ordinary masks | [proof](review-q9-q11/publish.md) | cube and asymmetric control costs | no issuer |
Erased comparison, Q51 | conditional reduction | random half or fixed lookup predicate on lists | [proof](erased-translation.md) Sections 1, 2 and 5 | anchor identities | general lists open |
Canonical predicate programs | proved, restricted | affine tests, thresholds or projected tuples | [proof](erased-translation.md) Sections 3, 4 and 6 | small lists including repeated tuples | use stronger two-projection version below |
Two-projection programs, Q52 | proved, restricted | (52.1) or (52.3), cheap public indices | [proof](tuple-margin.md) | [audit](review-q9-q11/margin-checkpoint.md), small matrix and moment checks | Section 5 direct reversible application via Q32 |
Composing permutation charts | proved at author scope, restricted | public bank path and product or margin rule | [proof](review-q9-q11/margin.md) | coordinator proof read | no general bank |
Symmetric three-stream comparison, Q53 | conditional reduction | specified local Z and fixed small rates | [proof](triple-translation.md) | [review](binary-route/three-checkpoint.md), graph and interpolation checks | publisher open |
Ternary index lists | proved at author scope, restricted | finite alphabets and K<=M^(1/2+o(1)) | [reference-edge proof](binary-route/three.md) | coordinator proof read | no unrestricted template for Z |
Correlated pair comparison, Q54 | proved at internal scope | lift norm and conditional samplers | [proof](counter-product.md) | [review](binary-route/counters.md), small lift norm | use with common parent |
Two additive counters, Q55 | conditional reduction | constant utility and comparison bounds, shared public banks | [proof](counter-recursion.md) | [review](binary-route/counters.md), finite difference and wrap checks | publisher open |
Sine correlation, Q56 | conditional reduction | one-bit positive fixed rate and small fixed gap | [proof](counter-bit.md) | [review](review-q9-q11/counter-bit.md), phase identities | binary matrix alternative in review |
Binary sliding windows, Q57 | conditional reduction | tent-square offsets and two constant bounds | [proof](window-bit.md) | [audit](binary-route/window-checkpoint.md), expansions and translation estimates | publisher open |
Shared rounding | conditional reduction; restricted programs proved at author scope | (W1) versus grouped (W5) | [proof](binary-route/window.md) | coordinator algebra check | need the dense joint carry |
Independent erasure comparison, Q58 | proved at internal scope | fixed number of child records, one-edge mean bound | [proof](erasure-comparison.md) | [audit and scalar improvement](review-q9-q11/erasure.md), category checks | test-specific expectation only |
Disclosed counters, Q59 | conditional reduction | high accuracy versus small overlap | [proof](erasure-counters.md) | mask and growth checks | use stronger rates below |
Rare overlap, Q60 | conditional reduction | failure proportional to gap complement | [proof](rare-overlap.md) | cube checks and [independent one-layer alternative](review-q9-q11/erasure.md) | short issuer not known |
Offset dictionaries, Q61 | proved size bound, restricted publisher | (61.2) for the efficient version | [proof](offset-dictionary.md) | finite group checks, no independent audit | no general public reference rule |
Iterated field variant | conditional reduction | same kinds of rates, averaged public field columns | [proof](review-q9-q11/xor.md) | alternative size and interpolation argument | no publisher |
Cubic grid, Q62 | conditional reduction | ordinary DDH at stated sizes, comparable publisher | [proof](grid-translation.md) | degree, twin and incidence checks | no publisher |
Corrected grid, Q63 | conditional utility improvement | separate marked parameters, weak correlation, negligible comparison | [proof](grid-correction.md) | [shared ends](binary-route/grid-linear.md), exact split moments | use shared end correction |
Three linear grid hashes | conditional reduction | scaled parameters and feature lift, separate marked interface | [proof](binary-route/grid-linear.md) | coordinator proof read, connector ranks and strip checks | no publisher |
Four streams, Q64 | conditional reduction | local Z of Q53 and (64.1) | [proof](four-stream.md) | correction and sign checks, not separately audited | missing construction |
Adaptive depth transfer | proved at author scope, restricted | (4) and Q32 | [proof](binary-route/depth-transfer.md) | path error and degree calculation read | no universal decomposition |
Translation pools | proved at author scope, restricted | pool size and (1) | [proof](review-q9-q11/menu-directions.md) | centralizer and chart argument read | no universal common pool |
Nonlinear banks with affine middle | proved at author scope, restricted | bank width bound | [proof](review-q9-q11/pools-banks.md) | table-only reconstruction checks for (1) | varying bases and longer chains separately scoped |

Anchored packet code, Q65 | proved at internal scope | true anchor, independent location | [code](packet-code.md) | [audit](binary-route/packet-audit.md), finite polynomial tests | applied in Q66-Q67 |
Average-address issuer, Q66 | conditional reduction | Q53 with encoded streams and (66.1)-(66.2) | [proof](average-issuer.md) | [audit](review-q9-q11/average-audit.md) | short publisher open |
Signal patterns | proved at author scope, restricted | (I5)-(I6) | [construction](binary-route/issue-patterns.md) | rank, codimension and price checks | adaptive version below |
Mixed paths | proved at author scope, restricted | supplied paths and selector, (2) | [construction](review-q9-q11/mix-paths.md) | partial matching and charge argument read | distinguish synthesis from comparison |
One random scalar slice, Q67 | conditional reduction | success and masked comparison in Section 1 | [proof](random-slices.md) | [substitution](binary-route/slices-audit.md) and [sampling](review-q9-q11/slices-audit.md) | no unrestricted proposal |
Capped slices, Q68 | conditional reduction | kappa below min(a,b-a) | [proof](slice-cap.md) | incidence and variance checks | no unrestricted proposal |
Adaptive switches and signal banks | proved at author scope, restricted | (1) and joint or separate bounds | [proof](binary-route/cap-patterns.md) | coordinator path and collision proof read | common fixed-bank limit in Section 3 |
Nonparallel vector slices, Q69 | conditional reduction | joint rather than marginal successes | [proof](joint-slices.md) | [audit](review-q9-q11/partial-slices.md), projection and presence checks | restricted example in Section 5 |
Larger auxiliary width | conditional reduction | Q67 one-bit task at v, any fixed inverse power | [proof](review-q9-q11/slices-audit.md) | concentration argument and finite frame counts | [partial domains](review-q9-q11/partial-slices.md) need shape conditions |
Abstaining votes, Q70 | conditional reduction | uncoded score (70.1) on every T and marked comparison | [proof](abstaining-votes.md) | [audit and ternary vote](review-q9-q11/abstaining-audit.md), finite arithmetic | general predictor not supplied |
Volume votes, Q71 | proved at internal scope, restricted | (71.1) and two omitted sets per rule | [proof](volume-votes.md) | [audit](binary-route/volume-audit.md), moments, pinning and threshold checks | full word identical on this class |
Combined tradeoff, Q71 Section 6 | proved at author scope, restricted | (71.2) with 0<sigma<tau<=delta/400 | [proof](volume-votes.md#6-stronger-tradeoff-after-the-two-audits) | uses both audit improvements; combination not independently audited | eta=sigma in Q32 |

Five raw streams | conditional reduction | local generator and Section 1 publisher | [proof](binary-route/frame-stream.md) | frame law and edge cancellation checked by coordinator | trades a third pad for constant tolerances |
Paired histograms | conditional reduction | two edits, D13 | [proof](review-q9-q11/i1-histograms.md) | singleton, pin and fixed-arity accounting read by coordinator | no issuer |
Five labels, Q72 | conditional reduction | ordinary independent streams and Section 1 comparison and gain | [proof](five-labels.md) | [probe](review-q9-q11/five-checkpoint.md) and [transcript](binary-route/five-audit.md) audits, finite tests | inverse-power variant needs local generator |
Direct BP handoffs | conditional reductions | Q72 plus ordinary array, or different Boolean inner-product publisher | [proof](review-q9-q11/five-bp.md) | coupling and prefix rotation inspected; full variants not independently audited | separate outer terms |
Paired probes, Q73 | conditional reduction | Section 1 equality issuer and ordinary terms | [proof](paired-probes.md) | [privacy](binary-route/paired-checkpoint.md), [accuracy](review-q9-q11/paired-checkpoint.md), finite covariance and subset checks | no issuer |
Public triangle, Q74 | conditional reduction at author scope | (74.1) publisher and ordinary terms | [proof](triangle-reader.md) | finite split and sign tests; no independent audit yet | needs negligible gap |

Selector cycle | conditional reduction | four-stream selector issuer, independent ordinary terms | [proof](review-q9-q11/paired-audit.md) | cycle split and even Fourier powers checked by coordinator | exact evaluators alone insufficient |
Open cycle, Q75 | conditional reduction | (75.1) issuer and ordinary terms | [proof](open-cycle.md) | [audit](review-q9-q11/open-checkpoint.md), finite output laws and moment checks | no general issuer |
One-key and private batches | conditional reductions | Section 4 simulation or Section 5 joint release with prescribed marginals | [proof](open-cycle.md#4-alternative-one-key-and-no-prescribed-programming) | [check](binary-route/open-checkpoint.md) | Q76 removes shared key case |
Signed simulation with balancing | conditional at author scope | local generator and Section 2 encoded channel | [proof](binary-route/paired-audit.md) | coordinator inspected sign and accumulator accounting, no separate full audit | one-key issuer not implemented |
Translated votes | proved at internal restricted scope | coset degree, dimension and mass of Sections 2-6 | [proof](review-q9-q11/open-audit.md) | coordinator read proof, finite translations, moments and transcript checks | unconditional on stated class |
Independent batches, Q76 | conditional reduction | one iid batch experiment and ordinary terms | [proof](independent-batches.md) | [audit](review-q9-q11/batches-checkpoint.md), finite incidence, pin and permutation checks | no issuer |
Crossed-scan packing | conditional reduction | independent batch, 0 <= alpha < lambda <= 1 | [proof](binary-route/open-audit.md) | incidence and cost reviewed by coordinator | xi < (lambda-alpha)/4; separate optional signed assumptions |
Shared-column vote | proved, insufficient gain | no external premises | [construction](binary-route/open-audit.md#5-an-actual-reusable-private-bank-with-a-rate-loss) | central binomial identity | no fixed-saving utility |
Nonlinear input summaries | proved at internal scope, restricted | block, type, residual and margin conditions | [construction](review-q9-q11/batches-audit.md) | reviewed alignment, greedy inequality, physical controls and global restriction | not all short inputs |
Two copies, Q77 | conditional reduction | A Section 2 and a private issuer, plus downstream terms | [proof](twin-sums.md) | [audit](review-q9-q11/twin-audit.md), finite algebra | honest and mixed have different obligations |
Signed and fixed-weight alternatives | conditional reductions | same ordinary comparison and their own reader laws | [derivation](review-q9-q11/twin-audit.md) | coordinator checked T1, rounding and count blocks | no blanket equivalence between laws |
Square-root period, Q78 | conditional reduction | Q77 with transformed reader law | [proof](hamming-pairs.md) | [audit](review-q9-q11/reference-checkpoint.md), finite padding, parity and weight checks | need private comparison |
Two-axis shares | partial construction | Q8 ordinary binary LPN, Q9 local generator | [proof](binary-route/shares.md) | coordinator checked ordinary replacements, projection and prices | protected public part only; individual reads require the private vector |

Reference insertion | restricted construction | integer lift or common reference price bounds | [proof](review-q9-q11/reference.md) | checked linear reindexing and carry qualification | not the general local reader |
Two ends, Q79 | conditional reduction | switch and removal, Q76 | [proof](two-ends.md) | [audit](review-q9-q11/ends-checkpoint.md), finite placements and prices | crossed scan must price global choices |
One-sided test and equal-radius schedule | conditional refinements | Q79 rectangle or Q76 interface at stated prices | [proof](review-q9-q11/ends.md) | coordinator checked row disclosure and color separation | tag-only simulation lacks utility |
Exact selector | partial construction | ordinary binary LPN; degree bound only for final restricted construction | [proof](binary-route/selector.md) | forced-set argument used in Q81 | no suitable degree guarantee for full handoff |
Prescribed erasures | restricted construction | local lists and bounded union of erased positions per address | [proof](binary-route/factors.md) | coordinator checked the three moments in Section 3 | not arbitrary path edges |
Binary squares, Q80 | conditional reduction | ordinary binary LPN, Section 3 issuer, outer inputs | [proof](quadratic-blocks.md) | [initial audit](review-q9-q11/squares-checkpoint.md), finite expansion and counts | condition on pilot, not programmed W |
One point, Q81 | conditional reduction | ordinary binary LPN, Section 2 issuer, Q80 handoff | [proof](single-squares.md) | [initial audit](review-q9-q11/squares-checkpoint.md), finite splits and moments | no general publication comparison |

IID square openings | conditional reduction | ordinary binary terms, one-point issuer | [proof](review-q9-q11/squares.md) | checked occupancy hazards, both conditional draws, cyclic incidence | not an independence claim across shares |
One AND: polar terms | restricted construction | Section 1 public change spaces and polar span | [proof](binary-route/one-and.md) | coordinator expanded diagonal and cross terms | Section 3 compares tags alone |
Plain row labels, Q82 | conditional reduction | Section 1 issuer, Q81 ordinary terms | [proof](row-marks.md) | [audit](review-q9-q11/row-marks.md), projections, cosets and splits | no issuer for the independent labels |
Disjoint labels | conditional reduction | separate split-list comparison | [proof](review-q9-q11/row-marks.md) | coordinator checked potential proposals versus surviving proposals | not a conditioning argument |
Two iid calls | conditional reduction | iid issuer, ordinary width-k term | [proof](review-q9-q11/plain-iid.md) | coordinator checked the two masses and kernel translation, [width audit](binary-route/parity-reader.md) | additive mask only after both switches |
Random parity, Q83 | conditional reduction | constant utility and comparison, plus two-leg handoff | [proof](parity-reader.md) | [audit](binary-route/parity-reader.md), weight mixtures and rank bounds | repaired D0 and raw tape convention |
Public confidence and three copies | conditional refinement | squared conditional correlation and Section 3 rate | [proof](binary-route/parity-reader.md) | reviewed variance and majority argument | no publisher supplied |
Untouched addresses, Q84 | conditional reduction | gap below squared gain at fixed constants | [proof](protected-rows.md) | [audit](binary-route/protected-rows.md), count interpolation | estimation before amplification |
Weighted votes, Q85 | conditional reduction | (85.1), explicit price slack | [proof](weighted-parity.md) | [audit](review-q9-q11/weighted-parity.md), moments and prices | need the two guarantees on one algorithm |
Constant parts and carry counts | conditional refinement | fixed c and (W5) | [review Sections 2-5](review-q9-q11/weighted-parity.md) | alternative to bottom TV and R^25, extended schedule not separately certified | keep distinct from Q86 |
Protected class weights | conditional refinement | joint raw guarantee, o(1/r) classes | [review Sections 3-6](binary-route/protected-rows.md) | compare Q87 for a different calibration | selection works only on the issuer's own input |
Vanishing density, Q86 | conditional reduction | n^2 r/c=o(1), c=o(1), adjusted widths | [proof](vanishing-rate.md) | [tilted counts](vanishing-rate-results.json), [review](review-q9-q11/vanishing-rate.md) | separate sampled variant reaches c=r |
Projected votes, Q87 | conditional reduction | fixed c, cheap weighted evaluation, raw gap below mean energy | [proof](projection-votes.md) | [subset and translation checks](projection-votes-results.json), [review](binary-route/projection-votes.md) | construct the raw directions |
Encoded linear batch, Q88 | conditional proof | ordinary DDH, G-SEI, lifts and widths in Section 1 | [proof](encoded-batch.md) | [joint context and alternatives](review-q9-q11/group-tags.md), [arithmetic](encoded-batch-results.json) | encoded values only |
Exact group correction | restricted conditional proof | ordinary DDH, matching public dictionary | [proof](binary-route/group-tags.md) | reindexed simultaneous change; no composition with Q89 established | two-sided placement still open |
Two columns, Q89 | conditional proof for a different output type | ordinary matrix comparisons and Q88 group terms | [proof](two-column-shift.md) | [internal review](review-q9-q11/two-column-shift.md), [arithmetic](encoded-batch-results.json) | no honest bit program |
Plaintext shifted labels, Q89 variant | conditional encoded result | dyadic matrix premise, DDH and G-SEI as quantified | [variant, Sections 2-4](review-q9-q11/two-column-shift.md) | coordinator checked uniform translation, binary projections and rounding; [related review](binary-route/two-column-shift.md) | smaller error, still a group output |
Cancellation of uniform field | author proof, encoded only | Q89 terms | [construction](review-q9-q11/cancel-fields.md) | contraction identity checked, full proof review pending | not a plaintext bit |
Source rerandomization, Q88 Section 1 | conditional reduction | one-element comparison and ordinary DDH, matching public data | [batch proof](encoded-batch.md) | determinant a b-c, exceptional mass 1/p, supplied powers only | no arbitrary entropy claim |
Plaintext noisy selector, Q90 | exact scalar functionality, restricted comparison, general unresolved | ordinary dyadic terms at two moduli for the proved switches | [proof with gap](plain-pivot.md) | [review](review-q9-q11/plain-pivot.md), [arithmetic](plain-pivot-results.json) | account for column change at short price |
Aggregate columns | restricted exact and partial binary results | Q9 terms for the pad variant | [note](binary-route/aggregate-columns.md) | author scope | incidence price unresolved |
Unit phase, Q91 | conditional reduction | ordinary dyadic terms; one short algorithm still missing | [proof](unit-phase.md) | [review and one-call improvement](review-q9-q11/unit-phase.md), [arithmetic](unit-phase-results.json) | retain common w and regenerate preceding queries; no comparison premise added |
Rounded offset, Q92 | conditional reduction | ordinary raw comparison; short two-key publisher to construct | [proof](rounded-offset.md) | [arithmetic](rounded-offset-results.json), [joint audit and compact pad](review-q9-q11/rounded-offset.md) | seek issuer |
Single-mode and rare proposals | conditional variants | Q56, Q91 and marked proposal margin on a stronger estimate | [single mode](binary-route/unit-phase.md), [rare](binary-route/rounded-offset.md) | author scope; compact bank and normalization read, not independently certified | no actual proposal |
Affine residual, Q93 | proved at author scope, restricted | (93.3) price and Q32 | [proof](affine-residual.md) | [review](review-q9-q11/affine-residual.md), [small tables](phase-contrasts-results.json) | rank bound includes all selected spaces |
Phase contrasts, Q94 audit | internal review of Section 5; extension pending | fixed c>0; change budget for the separate extension | [two-sided splitting](binary-route/phase-contrasts.md) | packing and constants checked | keep separate from Q94 |
Phase contrasts, Q94 | proved at author scope, restricted | block price, Section 3 criterion, comparator where used | [proof](phase-contrasts.md) | [arithmetic](phase-contrasts-results.json) | Section 5 rules out the stated fixed-menu product budget; vary menu using f or an equal-only record |
Short equations, Q95 | proved at author scope, conditional for shared records | verified tests and reference count (95.1) | [proof](row-certificates.md) | [arithmetic](hidden-edges-results.json) | no equations established on the unrestricted records |
Hidden graph, Q96 | proved at author scope, restricted | (96.1)-(96.5), periodic corrections, Q32 | [proof](hidden-edges.md) | [first review](binary-route/hidden-edges.md), [second review](review-q9-q11/row-certificates.md), [arithmetic](hidden-edges-results.json) | Section 4 is a separate sufficient condition, not a property of Q89 |
Increasing walks, Q97 | proved at author scope, restricted | (96.1) only for the graph, bounded corrections as in Section 4, Q32 for bits | [proof](increasing-walks.md) | independent internal check of the walk counting and tail deletion, [arithmetic](increasing-walks-results.json) | no shift agreement required; still need the dictionaries and correction bound to exist |
Slot product, Q98 | proved quantitative transfer at internal scope | (98.1)-(98.9), raw input as in Q29 | [proof](slot-amplification.md) | independent check of minimax, tensor bound and reindexing; [arithmetic](slot-amplification-results.json) | (98.10) joint gap open |
Slot batching, Q99 | proved quantitative transfer at internal scope | (99.1), raw input, independent real strips | [proof](slot-batching.md) | independent review of rates, common labels, price; [arithmetic](slot-batching-results.json) | no numerical gap estimate inferred |
Independent bank | partial conditional transfer | Q29 raw and Q90 selector; separate modulus input in optional variant | [proof](binary-route/column-handoff.md) | coordinator checked (1)-(10), [rate](slot-batching.md) and [attachment](slot-batching-results.json) | nonzero (2) still open; optional variant pending |
Scaled handoff | partial conditional transfer | modified right law (A), Q29 and Q90 | [proof](binary-route/scaled-handoff.md) | checked the two shears, scaling and fixed-record charges | one unit column unresolved |
Spread rows | partial conditional transfer | (1),(4),(5), raw terms | [proof](review-q9-q11/spreading-rows.md) | direct column argument used in Q101; general filtering variant pending full review | no estimate for spread comparisons |
Small bank, Q100 | proved quantitative transfer at internal scope | (100.1), raw terms; optional selector | [proof](small-bank.md) | independent review of Sections 1-5, [arithmetic](small-bank-results.json); scaled Section 6 at author scope | one entry or optional one column open |
Direct small, Q101 | proved quantitative transfer at internal scope | (101.1), Q29 raw cost and Q99 | [proof](direct-small.md) | independent review of conditioning, dependent coefficient and price; [arithmetic](small-bank-results.json) | (101.9) alternative only, joint gap still open |
Fixed number of columns, Q102 | proved quantitative transfer at internal scope | (101.1) projection, (102.1)-(102.5), Q29 and Q99 | [proof](fixed-columns.md) | independent review of entropy, count, attachment and improved constants; [arithmetic](fixed-columns-results.json) | joint gap unproved |
Forward table | partial conditional transfer | ordinary Q29 and Q90, stated binary-sum printer | [proof](binary-route/forward-table.md) | checked the x translation, signs and prefix averaging; Q103 revisits the choice of offsets | no saving for literal tables |
One high bit, Q103 | proved quantitative transfer at internal scope | Q29 raw cost, ordinary Q90 selector, single-print argument | [proof](one-bit-print.md) | independent review of both couplings, amplification and split price; [arithmetic](one-bit-print-results.json) | need short compared printer |
Joint bases | partial conditional transfer at author scope | Q29 and binary projections | [proof](review-q9-q11/joint-bases.md) | checked the pivot identities and modified-label path; erasure variants pending full review | full tail replacement open |
Row compression, Q104 | proved quantitative transfer at internal scope | (104.2)-(104.3), ordinary Q29 and Q90 costs | [proof](row-compression.md) | independent review of counting, conditioning and all-tape bounds; [arithmetic](row-compression-results.json) | code not constructed |
Shuffled code, Q105 | proved quantitative transfer at internal scope | (105.1) or Section 5 with stated decoder conditions, Q104 | [proof](shuffled-code.md) | independent review after sign correction, [arithmetic](row-compression-results.json) | no prediction rate established |
Partial lists | partial transfer at author scope | Q103 ordinary inputs and listed-row compiler | [proof](binary-route/print-composition.md) | corrected (4) and checked telescoping on varying odd denominators; rest pending full review | short compared issuer open |
Multiple changes | partial transfer at author scope | ordinary Q29, (1)-(3) printer conditions | [proof](review-q9-q11/joint-many.md) | checked the pivot equation and width ordering; full transfer pending review | need printer meeting both conditions |
Rounded votes | author transfer pending review | Q92 and stated sizes, (1)-(3) | [proof](review-q9-q11/rounded-votes.md) | tag boundary union bound checked | unknown activation rate |
Bank charts, Q106 | proved at author scope, restricted | (106.1) or constructible (106.2), P7 deterministic routing | [proof](bank-charts.md) | [query and counting checks](bank-charts-results.json); full proof awaits independent review | supersedes Q31 whole-graph sufficient constants |
Intermediate masks | proved at author scope, restricted | common relative schedule; absolute cuts or unique paths for table variants | [proof](binary-route/statistical-cuts.md) | checked relative coupling, predecessor action and unique paths | no unrestricted dependency bound |
Observable cuts, Q107 | proved at author scope, restricted | listed dependency schedule and width, intermediate masks block renderer | [proof](observable-cuts.md) | [small schedules](observable-cuts-results.json); proof awaits independent review | table-only extension, not unrestricted |
Diagonal completion | proved at author scope, restricted | Section 1 equations in both directions, Q23 | [proof](review-q9-q11/sweep-parity.md) | checked packet support, diagonal recovery and branch counting; full routing audit pending | no per-equation bound for all inputs |
Cut overlap | conditional transfer | score overlap at every capacity for enlarged states | [proof](binary-route/recursive-cut.md) | checked normalization, recursion and size | missing cut operation |
Sparse interfaces | conditional transfer | table-only compatible labels and prior renderer | [proof](review-q9-q11/relay-atlas.md) | checked monomial row spanning and sampling bound | existence does not give a common choice |
Exact probes, Q108 | proved at internal scope for (108.1), author refinement (108.2) | literal supplied word only | [proof](exact-probes.md) | [group review](binary-route/probes.md), [incidence review](review-q9-q11/probes.md), [finite identities](exact-probes-results.json) | usable implementation, no comparison by itself |
One bit, Q109 | conditional transfer at internal scope | (109.1), retained word comparison, Q108 and P7 | [proof](weak-reversible.md) | independent review of weighting, reordered enumeration, parity repair, size and comparison; [checks](exact-probes-results.json) | construct predictor |
Sorted mixture, Q110 | conditional transfer at internal scope | (110.2), complete compared draws, Q108 and D2.1 | [proof](sorted-mixture.md) | independent review of selector, conjugation, size and amplification; [checks](sorted-mixture-results.json) | construct draws |
Cyclic shifts | proved at author scope, restricted | alternating three centralizer layers | [proof](binary-route/feedback.md) | checked grid conjugations and cycle multiplicities | common neighbors do not settle longer paths |
Coupled local choices | restricted author transfer | Section 1 menus and margin, Q110 | [proof](review-q9-q11/shell-votes.md) | menu and application inspected; detailed audit pending | no general menu |
Two lists, Q111 | conditional transfer at internal scope | (111.1), marked comparison at enlarged size, Q108 and Q110 | [proof](two-list.md) | independent review of both forced cases, costs and adaptive comparison; [checks](list-results.json) | construct pair generator |
Unranked lists, Q112 | conditional transfer at internal scope through Section 7; Section 8 author corollary | (112.1), complete comparison and enlarged input bounds, Q108 and Q110 | [proof](list-reduction.md) | independent review of spreading, halving, recursive mask costs and comparison; [checks](list-results.json) | construct generator, not solved by average coverage |
Trajectory | conditional transfer at internal scope | independent path-product menus at the stated lengths, Q108 and Q110 | [proof](binary-route/trajectory.md) | [review](review-q9-q11/trajectory.md) including Q24 at logarithmic k; two rate clarifications incorporated | general fixed saving needs longer inputs; line correction restricted |
Union ports | restricted author construction | bounded-degree table relation and short bidirectional neighbor tests | [proof](review-q9-q11/union-ports.md) | inspected projection, routing and exceptional-set estimates | not a general list generator |
Binary folds, Q113 | conditional transfer at internal scope | compared lists on (113.1), Q108 and Q110 | [proof](folded-lists.md) | [review and alternate query](binary-route/fold.md), [checks](folded-lists-results.json) | folded menus still required; unweighted refinement author argument |
Profile folds, Q114 | restricted unconditional construction at internal scope | (114.1) or verified lists in both orientations, Q109 and Q113 | [proof](profile-folds.md) | separate review of the rank, degree and price bounds; [finite rank and tag checks](profile-folds-results.json) | extend profile coverage |
Implicit folds, Q115 | restricted unconditional construction at internal scope | exposure under (115.1) along both sequences, Q114 | [proof](implicit-folds.md) | separate review of field arithmetic, repeated factors, depth and scope; [finite determinant and root tests](implicit-folds-results.json) | no exposure guarantee for all short sources |
Forest fold reader | author transfer and restricted construction | Q113 reads or cross-section coverage at each fold | [proof](review-q9-q11/fold-forest.md) | checked cycle mechanism and approximate price | construction needs coverage |
Partial addresses | author transfer and restricted construction | cheap partial lists, moment bound and one full reader | [proof](binary-route/ports.md) | inspected chart, tag and terminal selection charges | two expensive readers alone do not suffice in this argument |
Random parities, Q116 | conditional transfer at internal scope | random query responses in Section 1, Q108 and Q109 | [proof](random-parity.md) | [audit and product-mask variant](review-q9-q11/random-parity.md), [checks](random-parity-results.json) | missing general responder |
Compact parities, Q117 | conditional transfer at internal scope | (117.1)-(117.2), Q116 | [proof](compact-parity.md) | [review and simplifications](binary-route/compact.md), [checks](compact-parity-results.json) | no general responder; packed refinement author argument |
Graph parities, Q118 | conditional transfer at internal scope | random table predictor, Q109 and Q117 | [proof](graph-parity.md) | separate review of line selection, injection and P7, [checks](compact-parity-results.json) | no uniform-score guarantee for all positions |
Finite questions, Q119 | restricted construction and general transfer at internal scope | Q118 with packed questions, average criterion or (119.1) | [proof](finite-questions.md) | separate review of projection, modular price, question count; [checks](finite-questions-results.json) | fixed clipping refinement by author; proving full coverage open |
Adaptive rows, Q120 | restricted unconditional construction at internal scope | weighted sign approximation or actual coverage, Q119 | [proof](adaptive-rows.md) | separate review of weighted fitting, rounding, row calibration, amplification and price; [checks](adaptive-rows-results.json) | general coverage open |
Layout-free law | conditional transfer at author scope | one random hash prediction task, Q117 | [proof](review-q9-q11/general-hash.md) | common-block selection reused with different law in Q121 | no general responder |
Derivative predictors | restricted unconditional construction at author scope | adequate aggregate derivative correlations | [proof](binary-route/shift-bank.md) | inspected price and fixed-layout trace calculation | scalar separation does not prove coverage on graph questions |
One finite law, Q121 | conditional transfer at internal scope | Section 1 solver, Q108, Q109 and Q117 | [proof](universal-graph.md) | two internal reviews of Sections 1-4, [checks](universal-graph-results.json) | comparison automatic for deterministic table-only solver; missing solver |
Multiplier law and shared references | author proof, separate transfer and restricted solver | Q121 Sections 5 and 6 | [proof](universal-graph.md) | based on reviewer suggestions, [checks](multipliers-results.json) | no general modal coverage guarantee |
Fresh control directions, Q122 | restricted unconditional compiler and ensemble bound at internal scope | Q26, fresh control and visible sinks, or Section 7 | [proof](fresh-controls.md) | separate review, [controls](fresh-controls-results.json) and [cubic](cubic-updates-results.json); corrected inverse subspace after review | no arbitrary affine interleaving guarantee |
Sparse graph dictionaries | restricted unconditional construction, author proof | total support and one or two local ambiguity bounds | [proof](binary-route/from-source.md) | checked cycle argument, sampled intersections and gate example; clarified two-sided error scope | no unrestricted incidence bound |
Quadratic sweep frames | restricted unconditional construction, author proof | leading degrees in the two directions | [proof](review-q9-q11/from-source.md) | inspected middle flag, leading terms and late cancellations | not all hidden sweeps |
Omitted coordinates, Q123 | restricted unconditional construction, internal scope for omission principle, author extensions | Q23 variant, Q121 layout, equations and two partial readers | [proof](omit-coordinates.md) | two reviews of basic counting; [address](omit-coordinates-results.json), [elimination](repeat-elimination-results.json), [path](sweep-path-results.json) checks | hidden sweep case superseded by Q125; no general graph bound |
Single inexpensive end, Q124 | restricted unconditional compiler, author proof | graph test, partial reader and opposite triangular verifier | [proof](one-sided-sweep.md) | checked two-cube collision count and routing substitutions, also used in Q125 | no shallow reader supplied for general endpoints |
Quadratic evaluation | partial formula saving, author proof | ternary mux counted once | [evaluation](binary-route/all-sweeps.md) | checked difference from actual program copies | not a standalone whole-product saving |
Approximate bracket | restricted unconditional compiler, author proof | small total missing dimensions at a cut | [bracket](review-q9-q11/all-sweeps.md) | inspected pivot and closure argument | Q125 solves the sweep class by another method |
Hidden affine sweeps, Q125 | restricted unconditional compiler at internal scope | fixed degree; full lists and short joint separation, also disjoint blocks in Section 7 | [proof](batch-or-branch.md) | two reviews of core argument, [both branches](batch-or-branch-results.json) | no unrestricted gate claim |
Weighted batches, Q126 | restricted unconditional compiler, author proof | bounded cumulative short degrees, small fibers and polynomial tags | [proof](weighted-sweeps.md) | reviewed variable width argument, [price bounds](timed-sweeps-results.json) | not arbitrary growing-degree lists |
Timed repeated writes, Q127 | restricted unconditional compiler at internal scope | quadratic updates and h<=g-2 | [proof](timed-sweeps.md) | two reviews of chronology and literal discount, [checks](timed-sweeps-results.json) | freeze representations before later masks; no restriction on placement |
Direction rank, Q128 | restricted unconditional at internal scope for Sections 1-4; author extensions in Sections 5-6 | m-r<=g-2 or extra hypotheses on unresolved dependencies | [proof](direction-sweeps.md) | two reviews of rank argument, corrected rounding; [cuts](direction-sweeps-results.json) | Q131 removes the Section 5 cut; no conclusion from low rank alone |
Path products, Q129 | internal constructive lemma | fixed degree, supplied chronological rules and output, linear step count | [proof](path-products.md) | two reviews of extraction, monomial-path refinement by reviewer; [algebra](path-products-results.json) | actual transvection on all initial slots; constant bank required |
Formula products, Q130 | internal proof of printing lemma; author transfer | arbitrary-depth formulas or bounded bags with supplied representation | [proof](formula-products.md) | separator review, [compression](formula-products-results.json) | does not find general predictors for Q121 |
Independent lists, Q131 | restricted unconditional construction at internal scope; author parameter instantiation | degree closure, partial rules in both directions; Section 3 timed variant | [proof](cut-free-lists.md) | two reviews of clock argument, [window](path-products-results.json), [two passes](cut-free-lists-results.json) | no joint cut; no proof for arbitrary polynomial size |
Translation ranks, Q132 | restricted scalar lemma, author proof | separated hidden quotients, degree and rank or multiplicity bounds | [proof](translation-rank.md) | two reviews of the core argument, [finite algebra](projected-rank-results.json) | no unrestricted formula discovery or xiO claim |
Projected translation ranks, Q133 | restricted scalar lemma and Q32 application, author proof | (133.1) and the separate live-coset promise for the application | [proof](projected-translation-rank.md) | two reviews of the iterative argument before writeup, [finite checks](projected-rank-results.json) | unequal ranks allowed; stronger separation cost, no automatic inheritance on cosets |

**Earlier quotient calculation.** The conceptual saving is removal of the earlier short kernel spanning
requirement. Every entry of a noise row being small does not suffice in
place of a simultaneous lift. At modulus 16 the two columns (1,1) and
(1,4) can each produce their desired values 1 and -1 with unit cost, but
a common vector must be (7,-6) modulo 16, of minimum one-norm 13. A
previous candidate example with second column (1,5) and target -3 did
not separate the two costs; it was discarded.

## Tests

From the repository root at 1172f728be6dc00b0588a6f7540a22a2a9962d60
plus the uncommitted experiment, Python 3.14.4, standard library:

```sh
python3 experiments/20261219-xio-direct/check_quotient.py
```

[Raw results](results.json). No random draws. Exhaustive in the stated
shapes: 512 matrices, 12,800 coefficient inputs, and 27 simultaneous
shifts for the singular example. Every reading was preserved and equal
readings had identical representatives. The 27 exact joint variation
distances satisfied the bound. The parameters q=2 test just the
arithmetic. No security conclusion, full circuit sampler, changed gate
logic or uniform-bridge claim follows from these checks.

Same environment, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_local_graphs.py
```

[Q2 raw results](local-graphs-results.json). The prefix progress bound
held on 387 small item families / parameter choices (89,967 orders or
prefixes). Compared valid lists to brute force on 8,256 affine fibers
over small graphs, with thresholds 1,2,3 to exercise both branches.
The four independent disallow-11 tests with one extra bit give 162
outputs. The initial expectation that a Toffoli needs arity three
was incorrect; two affine forms per test suffice. The three-control
toggle on four variables has 18 points in the arity-two closure versus
16 graph points. This test is of a relation; use a borrowed fifth wire
to realize it as a positive NCT permutation. The checks use direct
enumeration for small linear algebra and valid codes, not a compiled
parallel circuit or the downstream in-place routing.

Same environment, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_slices.py
```

[Q3 raw results](sliced-graphs-results.json). Compared 28,113 conditional
probabilities with exhaustive basis counts for all dimensions 0 through
3, all independent ordered prefixes, all row masks and all target
subspaces. All matched. This checks only section 2's probability formula.

Same environment, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_parity.py
```

[Q4 raw results](parity-atlas-results.json). Checked 20765 vanishing
monomial sums on affine flats in dimension 0 through 5, with examples
of odd sums at the equality boundary. Recovered four toggle graphs by
elimination and compared 4,096 filtered parity queries to their graph
definitions, including an extra system with paired witnesses. No
cryptographic experiments or end-to-end NCT construction are involved.

Same environment, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_quadratic.py
```

[Q5 raw results](quadratic-results.json). The variable coefficient
routine matched 18,621 direct sums, including all unordered pairs with
replacement of squarefree-represented quadratic-or-lower forms in three
variables. Larger dimensions use the displayed deterministic lists
in the script. All 1,440 filter, address and cut-point combinations on
four chart projections matched direct sums. Numerical exponent checks
are secondary to the analytic estimates. The script uses ordinary
elimination for small determinants, not the parallel implementation,
and does not test the physical routing.

Same environment, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_hidden.py
```

[Q6 raw results](hidden-results.json). The existence proof's tuple
recovered the vertical subspace after mixing the ambient coordinates
on the 5-bit and 7-bit cube graphs and a product of two 3-bit graphs
(a boundary check below the example's r bound). This uses the known
subspace to pick one successful tuple for testing, not a benchmark of
the exhaustive discovery algorithm. The paired-scaling and register
identities held for 31,744 and 1,024 cases respectively over the
5-bit field. Checks use direct finite field arithmetic, not NCT words.

Same environment, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_weak.py
```

[Q7 raw results](weak-results.json). The finite checks include 65,536
block sets and 3,481 program pairs. They check algebraic steps only,
not the full reduction or the existence of a private predictor.

On resumption, base 55749c9, Python 3.14.4, standard library, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_transfer.py
```

[Q8 raw results](transfer-results.json). Checked 20 conditional coordinate
identities and normalization over 1,705 short strings, 69,905 instances
of the row equality for lengths zero through four, four gate cases, and
72 majority and 116 block tail bounds. These are arithmetic checks,
not security evidence. The conditional statement and the unresolved
publication step in Q8 are independent of Q7.

Same environment as Q8, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_affine.py
```

[Q9 raw results](affine-results.json). The 131,072 one-gate encodings
decoded correctly, with equal complete histograms for equal output
bits across all truth tables and input pairs. One toy local map with
a common dependency on every output and an unused seed coordinate
gave 1,024 exact row and fanout checks and 1,048,576 instances of
(9.2). This uses a fixed toy map, not a PRG, and checks neither
security nor a complete publisher.

Same environment as Q8, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_point_slot.py
```

[Q10 raw results](slot-results.json). The reindexing identity and change
of reading held for 62,208 cases modulo 16 with integer column changes
from -3 to 3. The slot translation modulo 4 was bijective and preserved
the target sum, including all 30,720 insertion/deletion pairs at three
slots. This is a finite check of the coupling, not of a cryptographic
comparison or the missing algorithm.

Same environment as Q8, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_positive.py
```

[Q11 raw results](positive-results.json). At counter widths 1 through 5
the public residuals agreed in 2,856 nonwrapping cases, with 120 wraps
accounted for separately. Checked 11,904 output pairs, 61,440 layer
readings and 164 box shifts. These check arithmetic, not security.

Same environment as Q8, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_square.py
```

[Line and Q12 raw results](square-results.json). At D=2 on 16 rows
checked all 65,536 flag columns and 16,777,216 residual differences.
All 120 columns of weight two gave a nonzero residual somewhere.
In four small erasure settings the 128 coefficient cosets agreed
with the prescribed fibers, including changes to multiple rows. Also
checked 12 exact finite moment inequalities with shared input bits.
This tests algebra, not the missing comparison or the D=64 asymptotic
claim.

Same environment as Q8, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_planes.py
```

[Q13 raw results](planes-results.json). For Q=4, D=2, checked 768
incidences and all 16,777,216 target-row, plane and in-plane pattern
triples. Five selected patterns with one arbitrary outside mark gave
61,440 additional readings. In all 256 choices of target and plane,
two deliberately chosen outside points spoiled the selected votes
at that target. This checks the strict threshold for that family,
not impossibility for other representations.

Same environment as Q8, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_vanishing.py
python3 -B experiments/20261219-xio-direct/check_resilient.py
```

[Q14 raw results](vanishing-results.json): 17,152 interpolation checks,
128 marginals, 510 XOR sets and 108 signed tail bounds.
[Q15 raw results](resilient-results.json): 35 mask subspaces over
GF(8), 1,135 correct readings and an explicit three-error case outside
the two-error radius that decodes to a different constant. These are
arithmetic checks, not evidence for the missing comparison.

Same environment as Q8, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_selected.py
```

[Q16 raw results](selected-results.json): 20,480 extension checks,
5,184 rank inequalities, 256 readings with winners 0 and 1 on two
different squares, including two deliberately introduced discrepancies
for repair. D=2, Q=4 for the latter. No asymptotic utility claim.

Same environment as Q8, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_rectangle.py
python3 -B experiments/20261219-xio-direct/check_plain.py
```

[Q17 raw results](rectangle-results.json): 612 matrix instances,
including 306 where the high coefficient is necessary; 32,768
triangular translations. [Q18 raw results](plain-results.json):
1,170 nonwraps and 180 wraps for separate counters, 1,470 high
shifts, 894,814 shared-counter increments, 52 uniform histograms
and 80 joint box translations. These are deterministic arithmetic
fixtures. None checks a cryptographic premise or the missing issuer.

Same environment as Q8, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_phase.py
```

[Q19-Q20 raw results](phase-results.json): 5,440 sine and 299,520
cosine identities, 10 interval and 258 translation checks, 11,244
lifts (2,190 requiring at least one signed carry outside {0,1}),
16,384 projection pairs (5,632 dependent). These are deterministic
checks of arithmetic identities, not of security or of an issuer.

Same environment as Q8, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_pool.py
```

[Q21 raw results](pool-results.json): 128 affine cancellations,
1,377,792 small query checks, 780 variance inequalities, 12,800
nested coset identities, 1,048,576 integrations with a missing
basis direction and 833 numerical bounds. The projected matrices
were exactly equiprobable in both enumerated shapes (6 and 168
possibilities). A denominator was initially not squared in the
test of the majority bound; the corrected integer comparison passes.
These are finite algebra checks, not tests of a cryptographic
construction, the probability of finding a candidate, or routing.

Same environment as Q8, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_layers.py
python3 -B experiments/20261219-xio-direct/check_parallel_graph.py
```

[Q22 raw results](layers-results.json): 16,384 affine-system
identities; 10,240 rounds on a prescribed five-wire ordering in
two directions; 3,072 rounds with one exceptional point, retired
then repaired. Checked 3,360 ordered triples and 29,120 local
swap identities on four wires. Not the greedy closure search.

[Q23 raw results](parallel-graph-results.json): all 168 three-bit
bases, 218 prefixes, 12,208 rank probabilities. Two orientations,
3,840 address cases, including 2,201 raw lists larger than their
correct lists. All 245,760 filtered parities matched after repair;
21,329 needed changing. These checks cover small algebraic steps,
not the full in-place compiler, asymptotics or security.

Same environment as Q8, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_orbit_copies.py
python3 -B experiments/20261219-xio-direct/check_rooted.py
```

[Q24 raw results](orbit-copies-results.json): 105 matchings on
eight points, of which three needed fewer representative points
than the full set. Two six-bit examples included a mixed matching
on five three-row copies plus one other row. Six replicated swaps
and eight leftover swaps in that example. The eight-point check is
combinatorial, not the n>=4 synthesis claim.

[Q25 raw results](rooted-results.json): all 2,744 intervals on
four, five and six bits, both ideal and with the forbidden flips
omitted; at most nine differing points per approximate reversal.
Checked the block decomposition for 2,304 rectangular transposes,
and 432 noncommutative and 4,394 cyclic action identities in S3
and C13. Not the asymptotic subgroup or full assembly proof.

Same environment as Q8, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_two_charts.py
```

[Q26 raw results](two-charts-results.json): 2,197 four-bit splits
with fixed affine changes. The counts for 1, 2 and 4 rooted types
were 953, 1,092 and 152 respectively; the bipartite and contracted
root equivalences always agreed. Checked 173,056 root transports
and 745,472 commutations. Also checked 3,528 double-coset names
and 84,672 shift identities over 147 ordered stabilizer choices
in S4, including unrelated row stabilizers. The optional-factor
schedule took four growth steps in this case. All 23,176 weighted
sequences through m=7 passed, including 8,855 at equality in (26.7)
and 670 with both outer cuts losing a unit and a full middle.
These are finite checks; the complete compiler and asymptotic
comparison theorem are mathematical constructions.

Same environment as Q8, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_packets.py
```

[Q27-Q28 raw results](packets-results.json): checked 4,560 Toeplitz
images and 4,096 ordered edge labels, including 1,024 distinguished
edges; all 6,435 eight-point list profiles, including 1,744 with
clipping in the best bin split. All 544 products of tag trials
matched the intended involution. This checked 67,584 tag identities,
including cases with noninjective assignments. These are small checks
of selected steps, not the score construction, the routing compiler,
or the asymptotic comparison proof.

Same environment as Q8, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_shift_bit.py
python3 -B experiments/20261219-xio-direct/check_sparse_shifts.py
```

[Q29 raw results](shift-bit-results.json): 65,536 two-row grids,
1,873,920 rounding cases (468,480 wraps), 32,768 binary expansions.
[Q30 raw results](sparse-shifts-results.json): 3,014,656 bucket
events, 514 near and 15,356 far translations, and 65,536 pairs
of balanced encodings. These test arithmetic identities on small
inputs, not any security premise, issuer, or asymptotic property.

Same environment as Q8, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_bank_routing.py
python3 -B experiments/20261219-xio-direct/check_fixed_subcubes.py
```

[Q31 raw results](bank-routing-results.json): 6,065 directed
partial lists, 20,072 switches before cancellation and 19,560
retained swaps; 121,728 conjugates on 81,024 region partitions.
Includes all 40,320 eight-point permutations. Of the conjugates,
75,426 required repair. These checks cover combinatorial identities,
not the literal word compiler, asymptotics, or the later binning proof.
[Q32 raw results](fixed-subcubes-results.json): 484,224 conditional
image checks, 10,272 coset restrictions, 5,760 ordered pairs and
24 exact variance checks. Small examples only, not the general
tie bound or the whole routing algorithm.

Q33 and Q34 use the same Python environment at 55749c9 plus
these files, without random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_adaptive_trees.py
python3 -B experiments/20261219-xio-direct/check_branching.py
```

[Q33 raw results](adaptive-trees-results.json): 65,812 ordered
table/witness pairs through three bits, all partitions on one or
two bits, 273 box moments. The four-bit example uses one internal
repair at charge five instead of six leaves.
[Q34 raw results](branching-results.json): all 4,096 assignments
of six variable indices on one fixed graph, all 32 inputs each.
Includes 52,512 cases of multiple accepting lists and 2,902 of
multiple paths within a list. Tests of the combinatorial reductions,
not tests of the whole Q32 or cylinder compiler.

Q35, same version and checkout as Q34, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_local_matrix.py
```

[Q35 raw results](local-matrix-results.json): with two-bit blocks
instead of five, 256 doubled-port tests, 8,192 leaf sum identities,
12,732 marker identities, 2,880 crossing leaves and 1,296 boundary
identities; also 5,312 finite cut-offset counts. These only check
combinatorial identities, not the general derivation, implementation
of a complete issuer, or security.

Q36-Q38, same environment, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_reblocking.py
python3 -B experiments/20261219-xio-direct/check_rescale.py
```

[Q36/Q37 raw results](reblocking-results.json): 212,396 tangent
bounds including 140,418 overshoots, 240,552 partner swaps, 612
edges of a cyclic group benchmark and 357,754 labeled extensions
in 8,152 classes. No claim to solve the full transport system.
[Q38 raw results](rescale-results.json): 2,105 exact binomial
expectations with clipping and rounding and 340,380 two-point
oscillation checks. These are arithmetic checks only.

Q37 obstruction and Q40, same environment, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_patch.py
```

[Raw results](patch-results.json): 18 unique-product tests in
three binary dimensions on up to two address bits, 136,080
high/low adjacency exclusions and 2,052 cost atoms. The positive
example checks 324 exact sweep laws on a small noncommuting
group, 1,872 ordered comparisons and 162 deterministic
normalizations in 18 components. These are finite checks on
the proofs, not evidence for the general update.

Q41-Q43, same environment, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_shortening.py
python3 -B experiments/20261219-xio-direct/check_frame_lists.py
python3 -B experiments/20261219-xio-direct/check_approximate_charts.py
```

[Q41](shortening-results.json) checks every endpoint through three
wires with a finite reference shortening rule, including 40,320
unequal input pairs at n=3. The separate literal-dictionary test
stops on the 280th critical example at n=3. [Q42](frame-lists-results.json)
checks 6,492 finite listings, 5,434 required inclusions, and 722
bijection tests. [Q43](approximate-charts-results.json) checks
4,096 one-row perturbations; rooted counts increase in 828.
These are finite checks on identities and algorithms only.

Q44, same environment, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_visible_rank.py
```

[Q44](visible-rank-results.json) checks three entropy bounds
using integer powers, the rational price margins, the linear
list identities in 3,720 buckets, and the two expected end-list
sizes including the negative-exponent case. No full-size compiler
or security experiment is represented by these counts.

Q45-Q47, same environment, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_rectangular_transfer.py
python3 -B experiments/20261219-xio-direct/check_redundant_frames.py
```

[Q45-Q46](rectangular-transfer-results.json) covers 216 group
identities, 192 vector identities, and 78,624 slot pairs at
dimension two and widths 1, 2 and 3. This includes rank failure
and both orders of the shared change. In the alternating variant
it checks 7,776 products of three and 216 adjacent changes.
[Q47](redundant-frames-results.json)
uses d=2 and width 32, no error or one error per observed table,
with error locations represented up to repetitions of the same
true type. There were 102 retained pairs, six distinct frames
and 216 transition checks. It also checks the extension argument
on the three-bit cube for all subsets of density >2/3.
These are checks of matrix and counting identities, not of
a security premise or of a full compiler.

Q48-Q50, same environment, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_xor_recursion.py
```

[Results](xor-recursion-results.json) cover 2,088 binary cube
cases, 121 deletions and 455 triples for the 15-vertex graph
with 45 edges, 1,680 field interpolation pairs and 15 power sums.
The truncated signed expansion has 4,091 terms before collection;
the check compares all 32,768 basis coefficients. It also checks
1,536 size cases. These are finite algebra and accounting checks,
not security tests or a construction of the missing publisher.

Q51-Q53, same environment, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_erased.py
python3 -B experiments/20261219-xio-direct/check_tuple_margin.py
python3 -B experiments/20261219-xio-direct/check_triple_translation.py
```

[Q51](erased-results.json) covers 16,384 anchor identities,
768 field projections (up to three columns) and 768 threshold
tables (up to 36 updates), including repeated and empty lists.
[Q52](tuple-margin-results.json) covers 84 small signed lists,
including incomplete matrices and ten negative-direction steps,
and tests the projection moments on 6,561 pairs of vectors.
It does not implement the full rounding and vote compiler.
[Q53](triple-translation-results.json) checks 98 evaluation
subsets and 128 quadratic polynomials on the three-cube and
236 mode/deletion choices on the 31-vertex paired graph.
These check algebraic identities, not security assumptions.

Q54-Q60, same environment, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_counters.py
python3 -B experiments/20261219-xio-direct/check_window_bit.py
python3 -B experiments/20261219-xio-direct/check_erasure.py
python3 -B experiments/20261219-xio-direct/check_rare_overlap.py
```

[Q54-Q56](counters-results.json) cover 8,192 lift draws,
349,524 signed tensor entries, 8,194 carry and 2,044 wrap
cases, and 41,472 phase identities. [Q57](window-bit-results.json)
covers 25,488 expansions, 516 pair moments, 258 displacements
and 150 product bounds. [Q58-Q59](erasure-results.json) cover
11,837 three-category splits, all 668 reveal masks in six
small cases, and 205 growth inequalities. [Q60](rare-overlap-results.json)
checks 22,528 eligible edges in dimensions 2 through 12 and
all 4,096 Boolean functions of the 12 feasible observations
in the two-bit fair-erasure example. The exact minimum error
3/16 agrees with distance 5/8. These are deterministic algebra
and counting checks only, not tests of a cryptographic premise.

Q61, same environment, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_offset_dictionary.py
```

[Results](offset-dictionary-results.json) cover 46 subsets
free of signed relations and 3,547 ordered lists, with 1,802
marked positions. Groups: two binary coordinates, one coordinate
modulo four, and two coordinates modulo three. This checks only
the finite counting identities in Section 1.

Q62-Q64 and the two roles, same environment at 55749c9, no random
draws:

```sh
python3 -B experiments/20261219-xio-direct/check_grid_correction.py
python3 -B experiments/20261219-xio-direct/check_public_correction.py
python3 -B experiments/20261219-xio-direct/check_block_layer.py
```

[Grid](grid-correction-results.json): 8,192 payload rows for all
binary gates, 104 factor completions, path and cycle incidences,
and 1,440 exact averages for 2 by 2 tables. [Public corrections](
public-correction-results.json): 4,096 XOR alignments, 2,401
absolute-sign inequalities, connector ranks up to 512 requests
and 2,120 strip reconstructions. [Block layers](block-layer-results.json):
reconstruct the endpoint in the tag and residual coordinates
of equation (1) using only the table and fixed block partition,
with all 6 and 20,160 invertible middle matrices in two and four
bits, plus 600 specified six-bit shear sequences (repeats allowed)
with verified nonlinear three-bit relabelings. The latter span
residual widths zero through six. These are deterministic algebra
checks, not a gate emitter, a test of security, or a proof of
the general statements.

Q65-Q71 at 55749c9 with the uncommitted experiment, Python 3.14.4,
standard library and no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_packet_code.py
python3 -B experiments/20261219-xio-direct/check_slice_cover.py
python3 -B experiments/20261219-xio-direct/check_abstaining_votes.py
python3 -B experiments/20261219-xio-direct/check_volume_votes.py
```

[Packet results](packet-code-results.json): 1,280 truncated
reconstructions over GF(4) with multiplicities 1-4 and nonconstant
units, 65,536 line averages and 1,044,480 shift/target pairs.
[Slice results](slice-cover-results.json): 51,754 ordered subspace
pairs up to dimension five, 577 relative second moments, all 155
two-dimensional directions in five bits for the constrained embedding law,
every 4-to-3 binary linear projection on each nontrivial proper
subspace and 30,867 presence queries with possible duplicates.
The first test draft incorrectly equated the two unnormalized
up/down path totals. They differ: every off-diagonal neighbor has
one path each way, while the diagonal multiplicities are the
respective extension and hyperplane counts. The test now checks
both denominators; the normalized equations in Q68 stand.

[Abstaining results](abstaining-votes-results.json): 2,720
exponential moment bounds on rounded subsets, 131,623 parity
mask contributions, 2,511 capped updates. [Volume results](
volume-votes-results.json): 10,044 conditional moment checks,
10,000 two-table threshold conversions and 1,268 choices of
retained positions. All are finite arithmetic or incidence checks,
not security tests or implementations of the full gate compiler.

Q72-Q76, same revision and Python 3.14.4, standard library,
deterministic, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_five_labels.py
python3 -B experiments/20261219-xio-direct/check_triangle_reader.py
python3 -B experiments/20261219-xio-direct/check_open_cycle.py
python3 -B experiments/20261219-xio-direct/check_independent_batches.py
python3 -B experiments/20261219-xio-direct/check_translated_votes.py
```

[Five-label results](five-labels-results.json): 3,600 pairs of
even permutations, 360,000 probe identities, 57,600 changes of
names, all 6,912 combinations of three-bit binary response and
coordinate correlation types, and 2,032 sparse-set bounds on
eight addresses. [Triangle results](triangle-reader-results.json):
4,096 triangle inputs, 327,680 split cases at cycle lengths 8,9,
10,000 exact corrected moments on two addresses, and 144 small
frame products. [Cycle results](open-cycle-results.json):
65,536 pattern/output counts, eight guard and branch cases
and 648 weighted moments. [Batch results](independent-batches-results.json):
872,340 directed meetings, 54,288 pinned name queries with all
partial injections from four to eight points and 522,079 swaps
for every permutation of 1, 2, 4 and 8 points. [Translation
results](translated-votes-results.json): 16,656 lookups, 1,792
coset averages, 256 interleaved group transcripts. These check
finite arithmetic, not a general issuer or a security premise.

Q77-Q78, same revision and Python 3.14.4, standard library,
deterministic, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_twin_sums.py
```

[Results](twin-sums-results.json): 65,536 fixed gadget column
identities, 524,288 XOR and rounding cases, 41,272 Hamming
counts including both parity choices and clamping, and all 254
difference strings of lengths one through seven under binomial
weight mixing. The small moduli check (78.2), not the large-n
margin promise. No security experiment is performed.

Q79-Q81, same revision and Python 3.14.4, standard library,
deterministic, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_two_ends.py
python3 -B experiments/20261219-xio-direct/check_quadratic_blocks.py
python3 -B experiments/20261219-xio-direct/check_single_squares.py
```

[Two ends](two-ends-results.json): 96,202 rectangle switches,
27,709 code differences, 4,857 code switches and 289,700 price
bounds. [Quadratic blocks](quadratic-blocks-results.json):
131,072 cell identities, 66,066 supports, 145 load bounds and
532 size checks. [Single squares](single-squares-results.json):
262,144 reserved supports, 17,472 edge splits, 10,000 Walsh
moments and 937 dimensions. These are finite arithmetic checks,
not evidence for the missing security comparison.

Q82-Q85, same revision, Python 3.14.4 and standard library,
deterministic, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_row_marks.py
python3 -B experiments/20261219-xio-direct/check_parity_reader.py
python3 -B experiments/20261219-xio-direct/check_protected_rows.py
```

[Row marks](row-marks-results.json): 279,936 cancellation
identities, 256 cosets, 4,096 coefficient splits, 36 label
normalizations and 3,121 dimensions. [Parity reader](parity-reader-results.json):
2,336 binary splits, 1,996 count identities, 2,000 rank bounds
and 39 recurrence checks. [Protected rows](protected-rows-results.json):
160 generating-function derivatives, 6,314 count mixture terms,
1,568 moment identities, 12 price checks. These are transparent
finite identities, not tests of cryptographic security or of
an unconstructed algorithm.

Q86-Q87, same revision, Python 3.14.4 and standard library,
deterministic, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_vanishing_rate.py
python3 -B experiments/20261219-xio-direct/check_projection_votes.py
```

[Vanishing density](vanishing-rate-results.json): 1,680 submeasures
and 6,384 tilted masses. [Projected votes](projection-votes-results.json):
24,597 signed subset moments, 259 permutation cases, 5,988
root-distance cases. These check arithmetic only, not the
asymptotic transfer or the missing publisher.

Q88-Q89, same revision, Python 3.14.4 and standard library,
deterministic, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_encoded_batch.py
```

[Encoded batch](encoded-batch-results.json): 40,350 linear
couplings, 46,309 reindexings, 478,368 two-column identities
and 193 rate checks. Finite arithmetic only, no testing of
security, cryptographic assumptions or a bit compiler.

Same environment, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_plain_pivot.py
```

[Q90 raw results](plain-pivot-results.json): 18,144 two-box
translations, including 1,485 distinct inputs with nonzero
carry, 3,888 readings with zero, one or two programmed rows,
and 24 finite margin checks at d=n^12. No test of a security
premise, of the missing column comparison or of the compiler.

Same environment, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_unit_phase.py
python3 -B experiments/20261219-xio-direct/check_rounded_offset.py
```

[Q91](unit-phase-results.json): 419,328 roundings including
221,714 inputs with both a nonzero error and a nonzero carry;
41,472 row translations, 258 threshold counts, 153,090 wide
changes and 24 rate cases. [Q92](rounded-offset-results.json):
37,440 key reindexings, 110,592 shared-pad readings, 433,152
boundary tuples and 249 price cases at gamma=1/4. These
are deterministic forward arithmetic checks, not tests of
security, a publisher or the asymptotic conclusion.

Q93-Q94, same revision, Python 3.14.4 and standard library.
Deterministic exhaustive or fixed inputs, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_phase_contrasts.py
```

[Results](phase-contrasts-results.json): 12,288 small affine
systems (2,988 nonoptimal, 2,556 tight nonoptimal), 69,904
digit expansions, 2,560 signed transforms and 115,064 quotient
counts. These check arithmetic, not security, asymptotics or
the full same-wire compiler.

Q95-Q96, same revision, Python 3.14.4 and standard library.
Deterministic, exhaustive or fixed inputs, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_hidden_edges.py
```

[Results](hidden-edges-results.json): 16,522 hypergraphs with
42,972 oriented readings, 16,658 translated lookups (1,060
nonzero corrections), 4,352 cycle equations and 16,896 oriented
readings of their terms, 25,152 signed residue identities
and 1,024 restriction steps for periodic summands. These
are finite arithmetic checks, not tests of security, the
asymptotic exponent or the entire reversible compiler.

Q97, same revision, Python 3.14.4 and standard library.
Deterministic, exhaustive or fixed inputs, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_increasing_walks.py
```

[Results](increasing-walks-results.json): 65,536 oriented
walks on 4,096 labeled multigraphs, 13,120 collisions
(2,688 with a common tail and 688 with different addresses
on a repeated edge), 8,444 walks constructed backwards on
larger examples and 294,912 lookup cases. These check
identities and finite implementations, not security, full
compiler coverage or the asymptotic count.

Q98-Q99, same revision, Python 3.14.4 and standard library.
Deterministic finite sums or fixed inputs, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_slot_amplification.py
python3 -B experiments/20261219-xio-direct/check_slot_batching.py
```

[Q98](slot-amplification-results.json): 1,092 signed product
entries, 1,768 threshold normalizations and 4,608 changes
of variables, 3,456 with multiple usable blocks. [Q99](
slot-batching-results.json): 4,608 readings, 2,304 marked
reindexings in the short-bank attachment, 4,997 carry-layer
counts and 28 finite sums. The leading-term inequality at
the smallest h need not hold up to n=768; the exact cases
tested are recorded. The proof uses eventual rates, not a
claim that n=769 suffices for all lower-order terms. These
are arithmetic checks, not tests of security, asymptotics
or the complete compiler.

Q100-Q101, same revision, Python 3.14.4, standard library,
deterministic fixed inputs and finite enumerations:

```sh
python3 -B experiments/20261219-xio-direct/check_small_bank.py
```

[Arithmetic](small-bank-results.json): 256 two-group lists,
175 with an overlap; 768 bit readings across the two Q100
scales and 768 for Q101, with both signs of the raw carry.
The small parameters check the finite identities only, not
security, entropy estimates in general or the full compiler.

Q102-Q103, same revision, Python 3.14.4, standard library,
deterministic fixed inputs and finite enumerations:

```sh
python3 -B experiments/20261219-xio-direct/check_fixed_columns.py
python3 -B experiments/20261219-xio-direct/check_one_bit_print.py
```

[Q102](fixed-columns-results.json): 3,596 integer differences,
328 pairs of bounded weights, 1,456 fair-coordinate identities
and the revised constants. [Q103](one-bit-print-results.json):
9,064 rounding cases, 4,800 bit readings, 1,200 paired readings,
68 wraps and 96 attachment identities. These are arithmetic
checks only, not tests of security or full-circuit compilation.

Q104-Q105 and the partial-list rule, same revision, Python
3.14.4, standard library, deterministic integer and rational
examples, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_row_compression.py
```

[Results](row-compression-results.json): 256 hit scales and
256 binomial translations, 512 counter identities, 432 mask
identities, 3,084 rotation estimates with 279 wraps, and
243 varying-rational checks. For the old rule a half turn
followed by zero, no errors and a single doubling already
gave zero instead of a half turn. The regression and corrected
rule both run in the script. These checks cover arithmetic
only, not security, code existence or the full compiler.

Q106-Q107, same fork revision 55749c9, Python 3.14.4, standard
library, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_bank_charts.py
python3 -B experiments/20261219-xio-direct/check_observable_cuts.py
```

[Graph queries](bank-charts-results.json): 13,824 residue readings
at primes 2, 3 and 5 including 594 with collisions, 1,120 triples
for the row coincidence calculation, 1,020 deletion and 204
commutator cases. [Cuts](observable-cuts-results.json): 2,312
schedules covering two-bit permutation pairs, three-bit positive
letter triples and eight bundle examples, 62,976 implications
checked in both directions, 6,360 transitions, 552 repeated tables.
These check the indicated finite internal steps, not complete
literal compilers, security or the asymptotic statements.

Q108-Q110, same fork revision 55749c9, Python 3.14.4, standard
library, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_exact_probes.py
python3 -B experiments/20261219-xio-direct/check_sorted_mixture.py
```

[Finite probe and query checks](exact-probes-results.json):
64 clean-row patterns, 252 powered trials including 128 faulty
restrictions, an 896-letter finite word giving six requested
majorities and four small-image rejections in a small example,
20,224 injected inputs and 3,712 corrected counts (222 changed
parities). [Mixtures](sorted-mixture-results.json): 162 mixtures
including 108 with colliding selections, 405 conjugates including
267 with errors on kept blocks. These test internal finite
identities, not the general word construction, a security premise,
asymptotic bounds, or an end-to-end sampler.

Q111-Q112, same fork revision 55749c9, Python 3.14.4, standard
library, fixed finite examples, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_lists.py
```

[Results](list-results.json): 12 pair examples used 528 direct
and 240 reference decisions. The deliberately damaged or
colliding examples produced 199 misses, all in the allowed bad
sets. The 60 masked-list examples for q=2,...,6 had 1,536
good sources, equally split between high and low survival, and
2,304 deliberately excluded sources. The checks include 49,152
intersections, 1,024 reference recoveries and 768 spreading
inequalities. These are local combinatorial checks, not a list
generator, asymptotic evidence from error rates, a test of any
security premise or an end-to-end compiler.

Q113-Q115, same fork revision 55749c9, Python 3.14.4, standard
library. Deterministic examples, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_folded_lists.py
python3 -B experiments/20261219-xio-direct/check_profile_folds.py
python3 -B experiments/20261219-xio-direct/check_implicit_folds.py
```

[Binary folds](folded-lists-results.json): 54 examples on 4, 6,
and 8 bits, 216 greedy matrices, 6,048 balanced and sequential
path comparisons. All 2,102 good addresses recovered the right
value. All 1,773 errors were on excluded addresses, including
cases with deliberate omissions and collapsed matrices.
[Profiles](profile-folds-results.json): 50,288 separated sets and
14 small affine-switch tables, 21 exceptional rows enlarging to
28 under linear span. All 996 promised rows were covered. Tests
use small degrees 1 and d+1, not asymptotic parameters.
[Implicit folds](implicit-folds-results.json): all 668 monic
polynomials of degrees 1-3 over fields of orders 4 and 8.
The 15,024 common-root tests for affine binary equations
Y^2+cY+a matched direct enumeration; 204 needed the final
scalar. All 57,888 series determinants matched permutation
expansion. These are local checks only, not proofs of asymptotic
cost, full compilers, security claims or cryptographic premises.

Q116-Q119, same fork revision 55749c9, Python 3.14.4, standard
library. Deterministic examples without random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_random_parity.py
python3 -B experiments/20261219-xio-direct/check_compact_parity.py
python3 -B experiments/20261219-xio-direct/check_finite_questions.py
```

[Random parities](random-parity-results.json): 32,768 mask-offset
identities, 2,048 marginal equalities, 4,032 weighted charts and
64,512 checks on child-error multiplicity. [Compact and graph
parities](compact-parity-results.json): 24 relations over a field
of eight elements and 672 lifts, with 36 high- and 60 low-agreement
cases; the latter included 38 wrong predictions, all within the
location bounds. Also 196 question bijections, 192 graph parity
checks and 224 scalings. These use small degrees and illustrative
lists and lift one coefficient at a time, not the full parallel
implementation. [Finite questions](finite-questions-results.json):
512 three-by-three sign tables, 1,540 energy cases including four
multi-step examples on larger matrices, 5,471 signed integer
reconstructions, 855 divisibility checks and 168 Toeplitz matrices.
Checks cover local identities, not asymptotic savings, sampler
security or the existence of general responses.

Q120-Q121, same fork revision 55749c9, Python 3.14.4, standard
library. Deterministic, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_adaptive_rows.py
python3 -B experiments/20261219-xio-direct/check_universal_graph.py
python3 -B experiments/20261219-xio-direct/check_multipliers.py
```

[Adaptive](adaptive-rows-results.json): 278 rational fits, 71
multi-step, 96 with zero weights, 340 reference products.
[One law](universal-graph-results.json): 4,608 small linearized
maps, 26,624 comparisons to direct counting across five forward
and six reverse positions, 2,816 field scalings. [Multiplier
variant](multipliers-results.json): 1,186 multiplier pairs,
3,558 translations and 4,096 modal tables. These are finite
algebra checks at illustrative sizes, not full implementations,
tests of security or evidence for universal coverage.

Q122-Q123, same fork revision 55749c9, Python 3.14.4, standard
library. Deterministic examples without random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_fresh_controls.py
python3 -B experiments/20261219-xio-direct/check_cubic_updates.py
python3 -B experiments/20261219-xio-direct/check_omit_coordinates.py
python3 -B experiments/20261219-xio-direct/check_repeat_elimination.py
python3 -B experiments/20261219-xio-direct/check_sweep_path.py
```

[Fresh controls](fresh-controls-results.json): 784 small
two-update circuits, 11,776 eligible parities including 5,376
not seeing the first target, 256 three-block examples and
3,840 field differences. [Cubic shifts](cubic-updates-results.json):
246 small rank checks, 100 inequalities, 266 passing and 53
exceptional examples. An internal reviewer found the missing
H_M in W_R; the revised formula matches all 32 masks in a
nonidentity middle fixture, with eight mismatches for the
superseded expression. [Coordinate omission](
omit-coordinates-results.json): 1,168 addresses with exact
agreement on 3,776 record occurrences at 24 positions, testing
the candidate count and uniqueness using actual table membership.
[Elimination](repeat-elimination-results.json): 248,832 formal
pairs across 243 schedules and 1,215 equations including 96
above degree two. [Subset paths](sweep-path-results.json):
48 positive paths and 768 point checks, and a negative fixture
outside the quadratic class. These do not exercise an entire
asymptotic compiler, establish universal coverage, or test
cryptographic premises.

Q124-Q128, same fork revision 55749c9, Python 3.14.4, standard
library, deterministic, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_batch_or_branch.py
python3 -B experiments/20261219-xio-direct/check_timed_sweeps.py
python3 -B experiments/20261219-xio-direct/check_direction_sweeps.py
```

[Batch or branch](batch-or-branch-results.json): 28 pairs of
small trees with illustrative thresholds, 12 joins through two
short lists, 16 using a batch (nine with multiple batches),
5,888 formal rows, 450 polynomial evaluations and 155 price
steps. [Timed sweeps](timed-sweeps-results.json): 625 schedules,
20,000 cut comparisons, 200,000 equation values, 86,355 suffix
checks and 2,020 numerical bounds. Corrected the direction of
the test for 2^(-1/16)<31/32 before recording the results.
[Direction sweeps](direction-sweeps-results.json): 6,707
schedules on three and four bits including 1,056 with distinct
but dependent directions. All 84,904 joint cut cases and
501,088 visible equations matched. These are finite checks
of algebraic steps. They do not execute the full asymptotic
compiler or validate cryptographic assumptions.

Q129-Q131, same fork revision 55749c9, Python 3.14.4, standard
library, deterministic, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_path_products.py
python3 -B experiments/20261219-xio-direct/check_formula_products.py
python3 -B experiments/20261219-xio-direct/check_cut_free_lists.py
```

[Path products](path-products-results.json): 15,936 nested
bank actions, checked on every basis vector, including 192
outer actions. There were 1,008 slot localization checks and
2,448 layer bounds. The two Q131 window inequalities use
integer arithmetic at k=4096. The small bank simulations use
k of two and three; they check raw predicates as single edge
weights, not their literal expansion. [Formula compression](
formula-products-results.json): 45 root instances on all 16
settings of four bits, 4,122 compressed graphs including
child calculations, 108 added branching points. [Independent
lists](cut-free-lists-results.json): 16 pairs of triangular
passes with affine changes on six bits, in both orientations.
Elimination with no supplied mask bases yielded 32 lists,
181 non-coordinate masks and 144 rules reusing earlier labels.
All 2,048 readings and 131,072 formal pair tests agreed.
These exercise separate algebraic steps, not security tests
or an implementation of the whole asymptotic compiler.

Q132-Q133, same fork revision 55749c9, Python 3.14.4, standard
library, deterministic, no random seeds:

```sh
python3 -B experiments/20261219-xio-direct/check_projected_rank.py
```

[Translation rank checks](projected-rank-results.json): 256
three-bit tables, 2,048 defects, 14,336 independent direction
sets, 128 projected differences for two different orders of
removing a summand, and 526 dictionary size inequalities.
These verify local identities, not the asymptotic separation
regime, recovery of all hidden summands or the full compiler.

## Fork changes since 55749c9

The Q8-Q133 checkpoint and two role directories, relative to this
directory. All 104 commands from Q8 onward have matching
recorded output. No change to the prior campaign worktree.

```text
report.md
abstaining-votes-results.json
abstaining-votes.md
adaptive-rows-results.json
adaptive-rows.md
adaptive-trees-results.json
adaptive-trees.md
affine-residual.md
affine-results.json
approximate-charts-results.json
approximate-charts.md
average-issuer.md
balanced-pool.md
bank-charts-results.json
bank-charts.md
bank-routing-results.json
bank-routing.md
batch-or-branch-results.json
batch-or-branch.md
binary-phase.md
binary-route/aggregate-columns-checkpoint.md
binary-route/aggregate-columns.md
binary-route/all-sweeps-checkpoint.md
binary-route/all-sweeps.md
binary-route/array.md
binary-route/balanced.md
binary-route/banks.md
binary-route/batch.md
binary-route/cap-patterns-checkpoint.md
binary-route/cap-patterns.md
binary-route/column-handoff-checkpoint.md
binary-route/column-handoff.md
binary-route/compact-checkpoint.md
binary-route/compact.md
binary-route/compose.md
binary-route/copies.md
binary-route/count.md
binary-route/counters.md
binary-route/cover.md
binary-route/crossing-checkpoint.md
binary-route/crossing.md
binary-route/degree.md
binary-route/depth-checkpoint.md
binary-route/depth-transfer.md
binary-route/derivative.md
binary-route/elementary-checkpoint.md
binary-route/elementary.md
binary-route/factors-checkpoint.md
binary-route/factors.md
binary-route/feedback-checkpoint.md
binary-route/feedback.md
binary-route/five-audit-checkpoint.md
binary-route/five-audit.md
binary-route/fold-checkpoint.md
binary-route/fold.md
binary-route/forward-table-checkpoint.md
binary-route/forward-table.md
binary-route/frame-stream-checkpoint.md
binary-route/frame-stream.md
binary-route/from-source-checkpoint.md
binary-route/from-source.md
binary-route/grid-checkpoint.md
binary-route/grid-linear.md
binary-route/group-tags-checkpoint.md
binary-route/group-tags.md
binary-route/halfway.md
binary-route/hidden-edges-checkpoint.md
binary-route/hidden-edges.md
binary-route/issue-checkpoint.md
binary-route/issue-patterns.md
binary-route/lookups.md
binary-route/matrix.md
binary-route/meeting.md
binary-route/one-and-checkpoint.md
binary-route/one-and.md
binary-route/open-audit.md
binary-route/open-checkpoint.md
binary-route/orbits.md
binary-route/overlap.md
binary-route/packet-audit-checkpoint.md
binary-route/packet-audit.md
binary-route/paired-audit.md
binary-route/paired-checkpoint.md
binary-route/paired-columns-checkpoint.md
binary-route/paired-columns.md
binary-route/parity-reader-checkpoint.md
binary-route/parity-reader.md
binary-route/phase-contrasts-checkpoint.md
binary-route/phase-contrasts.md
binary-route/phase.md
binary-route/plain.md
binary-route/pooling.md
binary-route/ports-checkpoint.md
binary-route/ports.md
binary-route/print-composition-checkpoint.md
binary-route/print-composition.md
binary-route/probes-checkpoint.md
binary-route/probes.md
binary-route/project.md
binary-route/projection-votes-checkpoint.md
binary-route/projection-votes.md
binary-route/protected-rows-checkpoint.md
binary-route/protected-rows.md
binary-route/public-checkpoint.md
binary-route/public.md
binary-route/rank-drop.md
binary-route/recursive-cut-checkpoint.md
binary-route/recursive-cut.md
binary-route/redundant-checkpoint.md
binary-route/redundant.md
binary-route/report.md
binary-route/rooted.md
binary-route/rounded-offset-checkpoint.md
binary-route/rounded-offset.md
binary-route/row-route.md
binary-route/scaled-handoff-checkpoint.md
binary-route/scaled-handoff.md
binary-route/selector-checkpoint.md
binary-route/selector.md
binary-route/shares-checkpoint.md
binary-route/shares.md
binary-route/shift-bank-checkpoint.md
binary-route/shift-bank.md
binary-route/slices-audit.md
binary-route/slices-checkpoint.md
binary-route/statistical-cuts-checkpoint.md
binary-route/statistical-cuts.md
binary-route/three-checkpoint.md
binary-route/three.md
binary-route/trajectory-checkpoint.md
binary-route/trajectory.md
binary-route/transport.md
binary-route/two-column-shift-checkpoint.md
binary-route/two-column-shift.md
binary-route/unit-phase-checkpoint.md
binary-route/unit-phase.md
binary-route/visible.md
binary-route/volume-audit-checkpoint.md
binary-route/volume-audit.md
binary-route/weak.md
binary-route/weighted.md
binary-route/window-checkpoint.md
binary-route/window.md
binary-route/xor-checkpoint.md
binary-route/xor-leaf.md
block-layer-results.json
branching-results.json
branching.md
check_abstaining_votes.py
check_adaptive_rows.py
check_adaptive_trees.py
check_affine.py
check_approximate_charts.py
check_bank_charts.py
check_bank_routing.py
check_batch_or_branch.py
check_block_layer.py
check_branching.py
check_compact_parity.py
check_counters.py
check_cubic_updates.py
check_cut_free_lists.py
check_direction_sweeps.py
check_encoded_batch.py
check_erased.py
check_erasure.py
check_exact_probes.py
check_finite_questions.py
check_five_labels.py
check_fixed_columns.py
check_fixed_subcubes.py
check_folded_lists.py
check_formula_products.py
check_frame_lists.py
check_fresh_controls.py
check_grid_correction.py
check_hidden_edges.py
check_implicit_folds.py
check_increasing_walks.py
check_independent_batches.py
check_layers.py
check_lists.py
check_local_matrix.py
check_multipliers.py
check_observable_cuts.py
check_offset_dictionary.py
check_omit_coordinates.py
check_one_bit_print.py
check_open_cycle.py
check_orbit_copies.py
check_packet_code.py
check_packets.py
check_parallel_graph.py
check_parity_reader.py
check_patch.py
check_path_products.py
check_phase.py
check_phase_contrasts.py
check_plain.py
check_plain_pivot.py
check_planes.py
check_point_slot.py
check_pool.py
check_positive.py
check_profile_folds.py
check_projected_rank.py
check_projection_votes.py
check_protected_rows.py
check_public_correction.py
check_quadratic_blocks.py
check_random_parity.py
check_rare_overlap.py
check_reblocking.py
check_rectangle.py
check_rectangular_transfer.py
check_redundant_frames.py
check_repeat_elimination.py
check_rescale.py
check_resilient.py
check_rooted.py
check_rounded_offset.py
check_row_compression.py
check_row_marks.py
check_selected.py
check_shift_bit.py
check_shortening.py
check_single_squares.py
check_slice_cover.py
check_slot_amplification.py
check_slot_batching.py
check_small_bank.py
check_sorted_mixture.py
check_sparse_shifts.py
check_square.py
check_sweep_path.py
check_timed_sweeps.py
check_transfer.py
check_translated_votes.py
check_triangle_reader.py
check_triple_translation.py
check_tuple_margin.py
check_twin_sums.py
check_two_charts.py
check_two_ends.py
check_unit_phase.py
check_universal_graph.py
check_vanishing.py
check_vanishing_rate.py
check_visible_rank.py
check_volume_votes.py
check_window_bit.py
check_xor_recursion.py
common-affine.md
compact-parity-results.json
compact-parity.md
counter-bit.md
counter-product.md
counter-recursion.md
counters-results.json
cubic-updates-results.json
cut-free-lists-results.json
cut-free-lists.md
direct-small.md
direction-sweeps-results.json
direction-sweeps.md
encoded-batch-results.json
encoded-batch.md
erased-results.json
erased-translation.md
erasure-comparison.md
erasure-counters.md
erasure-results.json
exact-probes-results.json
exact-probes.md
finite-questions-results.json
finite-questions.md
five-labels-results.json
five-labels.md
fixed-columns-results.json
fixed-columns.md
fixed-subcubes-results.json
fixed-subcubes.md
folded-lists-results.json
folded-lists.md
formula-products-results.json
formula-products.md
four-stream.md
frame-lists-results.json
frame-lists.md
fresh-controls-results.json
fresh-controls.md
graph-parity.md
grid-correction-results.json
grid-correction.md
grid-translation.md
hamming-pairs.md
hidden-edges-results.json
hidden-edges.md
implicit-folds-results.json
implicit-folds.md
increasing-walks-results.json
increasing-walks.md
independent-batches-results.json
independent-batches.md
joint-slices.md
layers-results.json
list-reduction.md
list-results.json
local-matrix-results.json
local-matrix.md
meeting-lists.md
multipliers-results.json
observable-cuts-results.json
observable-cuts.md
offset-dictionary-results.json
offset-dictionary.md
omit-coordinates-results.json
omit-coordinates.md
one-bit-print-results.json
one-bit-print.md
one-sided-sweep.md
open-cycle-results.json
open-cycle.md
orbit-copies-results.json
orbit-copies.md
packet-code-results.json
packet-code.md
packet-labels.md
packet-tags.md
packets-results.json
paired-probes.md
parallel-graph-results.json
parallel-graph.md
parity-reader-results.json
parity-reader.md
patch-certificate.md
patch-results.json
path-products-results.json
path-products.md
phase-contrasts-results.json
phase-contrasts.md
phase-results.json
phase.md
plain-linear.md
plain-pivot-results.json
plain-pivot.md
plain-results.json
planes-results.json
planes.md
point-slot.md
pool-results.json
positive-results.json
positive-slot.md
profile-folds-results.json
profile-folds.md
projected-rank-results.json
projected-translation-rank.md
projection-votes-results.json
projection-votes.md
protected-rows-results.json
protected-rows.md
public-correction-results.json
quadratic-blocks-results.json
quadratic-blocks.md
random-parity-results.json
random-parity.md
random-slices.md
rare-overlap-results.json
rare-overlap.md
reblocking-results.json
reblocking.md
rectangle-results.json
rectangle.md
rectangular-transfer-results.json
rectangular-transfer.md
redundant-frames-results.json
redundant-frames.md
repeat-elimination-results.json
rescale-results.json
rescale.md
resilient-results.json
resilient-shares.md
review-q9-q11/abstaining-audit.md
review-q9-q11/abstaining-checkpoint.md
review-q9-q11/affine-residual-checkpoint.md
review-q9-q11/affine-residual.md
review-q9-q11/all-sweeps-checkpoint.md
review-q9-q11/all-sweeps.md
review-q9-q11/average-audit.md
review-q9-q11/average-checkpoint.md
review-q9-q11/balanced.md
review-q9-q11/banks.md
review-q9-q11/batch.md
review-q9-q11/batches-audit.md
review-q9-q11/batches-checkpoint.md
review-q9-q11/binary-phase.md
review-q9-q11/cancel-fields-checkpoint.md
review-q9-q11/cancel-fields.md
review-q9-q11/chunks.md
review-q9-q11/compose.md
review-q9-q11/counter-bit.md
review-q9-q11/crossing.md
review-q9-q11/cylinders.md
review-q9-q11/dag-products.md
review-q9-q11/ends-checkpoint.md
review-q9-q11/ends.md
review-q9-q11/erasure.md
review-q9-q11/five-bp.md
review-q9-q11/five-checkpoint.md
review-q9-q11/fold-forest-checkpoint.md
review-q9-q11/fold-forest.md
review-q9-q11/from-source-checkpoint.md
review-q9-q11/from-source.md
review-q9-q11/frontiers.md
review-q9-q11/gauge-algebra.md
review-q9-q11/general-hash-checkpoint.md
review-q9-q11/general-hash.md
review-q9-q11/group-tags-checkpoint.md
review-q9-q11/group-tags.md
review-q9-q11/half-turn.md
review-q9-q11/halfway.md
review-q9-q11/i1-checkpoint.md
review-q9-q11/i1-histograms.md
review-q9-q11/joint-bases-checkpoint.md
review-q9-q11/joint-bases.md
review-q9-q11/joint-many-checkpoint.md
review-q9-q11/joint-many.md
review-q9-q11/layers.md
review-q9-q11/lines.md
review-q9-q11/local-path.md
review-q9-q11/margin-checkpoint.md
review-q9-q11/margin.md
review-q9-q11/menu-checkpoint.md
review-q9-q11/menu-directions.md
review-q9-q11/mix-checkpoint.md
review-q9-q11/mix-paths.md
review-q9-q11/no-wrap.md
review-q9-q11/open-audit.md
review-q9-q11/open-checkpoint.md
review-q9-q11/outer.md
review-q9-q11/packets.md
review-q9-q11/paired-audit.md
review-q9-q11/paired-checkpoint.md
review-q9-q11/parallel.md
review-q9-q11/parity-checkpoint.md
review-q9-q11/parity.md
review-q9-q11/partial-slices-checkpoint.md
review-q9-q11/partial-slices.md
review-q9-q11/patch.md
review-q9-q11/phase.md
review-q9-q11/plain-checkpoint.md
review-q9-q11/plain-iid.md
review-q9-q11/plain-pivot-checkpoint.md
review-q9-q11/plain-pivot.md
review-q9-q11/plain.md
review-q9-q11/planes.md
review-q9-q11/pooled-slices.md
review-q9-q11/pools-banks.md
review-q9-q11/pools-checkpoint.md
review-q9-q11/probes-checkpoint.md
review-q9-q11/probes.md
review-q9-q11/publish-checkpoint.md
review-q9-q11/publish.md
review-q9-q11/random-parity-checkpoint.md
review-q9-q11/random-parity.md
review-q9-q11/rectangle.md
review-q9-q11/rectangular.md
review-q9-q11/reference-checkpoint.md
review-q9-q11/reference.md
review-q9-q11/relay-atlas-checkpoint.md
review-q9-q11/relay-atlas.md
review-q9-q11/relays.md
review-q9-q11/report.md
review-q9-q11/resilient.md
review-q9-q11/rooted.md
review-q9-q11/rounded-offset-checkpoint.md
review-q9-q11/rounded-offset.md
review-q9-q11/rounded-votes-checkpoint.md
review-q9-q11/rounded-votes.md
review-q9-q11/row-certificates-checkpoint.md
review-q9-q11/row-certificates.md
review-q9-q11/row-marks-checkpoint.md
review-q9-q11/row-marks.md
review-q9-q11/selected.md
review-q9-q11/shell-votes-checkpoint.md
review-q9-q11/shell-votes.md
review-q9-q11/shuffle.md
review-q9-q11/slices-audit.md
review-q9-q11/slices-checkpoint.md
review-q9-q11/slot-boost.md
review-q9-q11/spreading-rows-checkpoint.md
review-q9-q11/spreading-rows.md
review-q9-q11/square.md
review-q9-q11/squares-checkpoint.md
review-q9-q11/squares.md
review-q9-q11/sweep-parity-checkpoint.md
review-q9-q11/sweep-parity.md
review-q9-q11/tags.md
review-q9-q11/trajectory-checkpoint.md
review-q9-q11/trajectory.md
review-q9-q11/transfer-checkpoint.md
review-q9-q11/transfer.md
review-q9-q11/twin-audit.md
review-q9-q11/twin-checkpoint.md
review-q9-q11/two-column-shift-checkpoint.md
review-q9-q11/two-column-shift.md
review-q9-q11/union-ports-checkpoint.md
review-q9-q11/union-ports.md
review-q9-q11/unit-phase-checkpoint.md
review-q9-q11/unit-phase.md
review-q9-q11/vanishing-rate-checkpoint.md
review-q9-q11/vanishing-rate.md
review-q9-q11/vanishing.md
review-q9-q11/visible.md
review-q9-q11/weak.md
review-q9-q11/weighted-parity-checkpoint.md
review-q9-q11/weighted-parity.md
review-q9-q11/xor-checkpoint.md
review-q9-q11/xor.md
rooted-results.json
rooted-types.md
rounded-offset-results.json
rounded-offset.md
row-certificates.md
row-compression-results.json
row-compression.md
row-marks-results.json
row-marks.md
row-transfer.md
selected-results.json
selected-views.md
shift-bit-results.json
shift-bit.md
shortening-results.json
shortening.md
shuffled-code.md
single-squares-results.json
single-squares.md
slice-cap.md
slice-cover-results.json
slot-amplification-results.json
slot-amplification.md
slot-batching-results.json
slot-batching.md
slot-results.json
small-bank-results.json
small-bank.md
sorted-mixture-results.json
sorted-mixture.md
sparse-shifts-results.json
sparse-shifts.md
sparse-transfer.md
square-results.json
square-switch.md
sweep-path-results.json
threshold-layers.md
timed-sweeps-results.json
timed-sweeps.md
transfer-results.json
translated-votes-results.json
translation-rank.md
triangle-reader-results.json
triangle-reader.md
triple-translation-results.json
triple-translation.md
tuple-margin-results.json
tuple-margin.md
twin-sums-results.json
twin-sums.md
two-charts-results.json
two-charts.md
two-column-shift.md
two-ends-results.json
two-ends.md
two-list.md
unit-phase-results.json
unit-phase.md
universal-graph-results.json
universal-graph.md
vanishing-cover.md
vanishing-rate-results.json
vanishing-rate.md
vanishing-results.json
visible-rank-results.json
visible-rank.md
volume-votes-results.json
volume-votes.md
weak-reversible.md
weighted-parity.md
weighted-sweeps.md
window-bit-results.json
window-bit.md
window-cosets.md
xor-amplify.md
xor-recursion-results.json
xor-recursion.md
xor-translation.md
```
