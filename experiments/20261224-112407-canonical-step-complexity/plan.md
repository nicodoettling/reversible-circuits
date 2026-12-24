# One canonical step and the complexity of the prediction problem

The requested run started 24 December 2026 at 11:23:28 UTC. The eight-hour
budget ends at 19:23:28 UTC. Base commit 8772fa6603d446f1e4d009fa31aace190d821bcc.
This is a security proof and complexity study of the current Assumption B.
The older GOAL_SPEC targets a separate transposition sampling run.

## Distributions

For even n ≥ 26 take the ordinary positive Toffolis with distinct wires
and unordered controls. Products act rightmost first. Let M = 2 n^4 + 5
and T = M^3. An attempt K holds with probability 1/2. Otherwise choose a
uniform nonwrapping window of length four and redraw uniformly among all
four-letter representatives of the same product, including self. Use an
iid uniform word X of length M and Y from X by T ordinary attempts. B asks
for stretched-exponentially small detection advantage on the full
descriptions X, Y and a uniform mark when an extra compulsory redraw is
secretly made at the mark before the T attempts.

The one-step question uses the complete record of ordered gate names
on each wire. Independently of X,Y given the old record A, uniformly
resample Z at A, then apply one K to obtain Z'. Given the remote record
of Y and the randomly ordered records of Z,Z', predict the ordering.
For each fixed positive security exponent the resource is every
nonuniform polynomial circuit size eventually, with exponents allowed
to decrease in reductions. The main target is a security implication
from an independently motivated problem or a worst-case lower bound.
Do not infer average prediction hardness from exact arithmetic.

## Initial tests

1. Study the complexity of the exact one-step kernel on records and
of the posterior probability at the original T separately. Seek
reductions from standard counting problems using valid positive
Toffoli words. Try a rational interpolation with one free predecessor
chain per vertex, then recover counts by reversibility. Check small
posets with and without comparable pairs, repetition, markers, padding,
and exact four-slot recomputation on very small alphabets.
2. Seek a worst-case to average-case theorem. Preserve the label,
sample distribution, advantage and circuit sizes. Separate exact
inference and prediction on average and state any loss explicitly.
3. Investigate independent sources of computational security, describing
the first missing implication. Keep experimental and proof claims
separate. Reproducible tests, scripts, raw outputs and commands will
be listed in the report. No production sampler change is planned.
## Native posterior

Aim to remove the optional binary report. Use positive Toffolis with
unique targets and no target used as control for data, and a disjoint
chain of padding gates. Prove that the actual update on this sector
exactly permutes four positions with a fixed relative order for padding.
Compare two encodings differing by one precedence relation. Read
conditional transition probabilities up to a common scale using only
legal near edges. Check the scale across the two encodings via common
terminal events. Try to prove strict separation by following two
labels up to their first joint update. Test the four-slot rule,
scaffold counts, reachability, and posterior reconstruction on small
instances. Do not equate exact posterior hardness with classifying
typical triples.
## Precision of the native posterior

Improve the exact-inference result to the scale of the security
error. Use a spacing argument for the shuffle on m genuine labels
with a large number of padding slots. Bound terminal probabilities
and antisymmetric differences uniformly by guiding at most one label
to an adjacent one, then using a reflected return. Seek a total
loss exp(-poly(m) log n). Make m small relative to width to fit any
fixed stretched-exponential precision. Test the constants, timing,
killed transition symmetry and stable fraction decoding independently.
## Average inference with a randomized observation

Leave the exact marginal of the ordinary public triple unchanged.
With probability 1-delta retain it and append uniform tables. Otherwise
resample the visible triple independently and produce weak reports
of the original triple as tables. The observer never sees the mode.
Check the precise decision loss by ignoring tables in one direction
and postprocessing in the other. Seek robust worst-case to average-case
interpolation for approximating the direction posterior. A new point
is to use the leading ratio at a known valid target along a single line
and a regularized rational fit, avoiding any assumption on exact bit
complexity of sums over record fibers. Test worst-case erroneous entries
and transfer of the leading coefficient. Assess how fine the error is
relative to the sample length.
## A fixed decision threshold

Try PP completeness of the optimal order choice at threshold 1/2
when all observations are original independent triples. Hide which
trial's order is requested under a fixed geometric prior. Prove the
prediction comparison without conditional sampling, and prove that
a two-label instance provides a computable nonzero calibration.
Check exact signed dyadic coverage including the missing trial weight,
the promise comparison and the orientation of ties. Keep the unmodified
single-triple threshold question separate.
## Single-triple majority at the original 1/2 threshold

Try to eliminate the list entirely using a short active segment of
the original walk with a long rigid suffix. In the segment let two
distinguished gates move freely in the physical dynamics, but keep
their wire comparisons with other labels visible. Compare two
terminal posets whose counts differ only for one outstanding label.
Separate the positive leading eigenfunction on pairs of probe
positions from all other modes by a polynomial gap, and use the
full native time to force exact sign agreement when the counts are
unequal. Test the gate realization at all boundary types, exchange
of names in the initial sets, the positional count identity, and
finite killed matrices. Separately test a wire-realizable family of
posets for comparing extension ratios to arbitrarily fine thresholds.
Use a common size, rational interpolation and growth by one maximal
element to address unrestricted counting. This does not aim at
bounded-error promise margins or prediction at a random triple.
### Improving to the promised margin on a single triple

Use a chain of freely interleavable padding between the last collector
and the barrier. Its length ell minus the short core lets the two probes
move at the stretched precision scale. The number of other labels with
unconstrained positions remains fixed. For the chain killed at joint
proposals, project to the two positions and compare stationary mass to
a rectangle where the probes are separated. Compare the remaining order
inside this rectangle by ordinary extension mixing. Check the scale
M ell^2, congestion, tail periodicity, the fixed threshold and the
probability of the observation on both sides of the comparison.
## From oracle reductions to a single ordinary comparison

Seek a many-one reduction for PP to the better-answer question on
one native triple. First express the number of specified independent
sets as a linear combination of extension counts by isolating one
pole with a universal predecessor chain and one chain per edge.
Then express a whole count as a rational formula of extension ratios
with no adaptive oracle replies. Finally try to realize arithmetic
of small differences of ratios by combining systems on disjoint
controls. Test the new formula for two systems with a common tail,
its derivative bounds, and the pole extraction. Check the effect
on samplable hard input distributions and the separate question
of labels sampled from the actual walk.
## Controlling the actual order label on a designed law

Strengthen a sign comparison to a signal proportional to a specified
difference of two circuit counts, with scale independent of the
circuits at each size. Normalize denominators in the counting formula
using estimates of extension numbers followed by truncated geometric
series. Give an independent polynomial-time approximation argument.
Fix the early probe ranks by adding guards on all data controls
and derive explicit spectral factors. Compute the scale to high
relative accuracy via a one-position matrix. Try a security reduction
for the actual stochastic label conditional on a designed law of
supported triples, normalized by the available statistical advantage.
Use ordinary hard samples as a source and separately test the
worst-case SAT consequence. Assess the exact distributional and
quantitative differences from Assumption B. Verify formulas for
guarded positions, scale, normalization and advantage on small cases.
## Is the difficulty already present at one ordinary attempt?

Replace the remote lag by one while keeping the ordinary near step on
complete records. Construct exact conditional probabilities by forcing
the late update to include four specific items, and compare them to the
relative order of two incomparable items of a single record. Check all
terms of the counting formula directly. Test extension to extra forced
groups. Conversely, for a bounded lag, sum over possible touched slots
and contract the contiguous pieces. Count the resulting possible
untouched lists by linear extensions of a combined initial and final
order. Prove a relative approximation scheme with a polynomial dependence
on inverse precision for constant lag, checking overlaps, adjacent pieces,
repeated names and new contacts. Distinguish the longer-lag upper bound
with postselection.
## Cost of a black-box reduction for the true iid law

Assess whether a worst-case decision reduction using an arbitrary
oracle with small order prediction advantage can work with only
polynomially many queries. Use a randomized table whose entries are
weakly aligned with the optimal order. Prove concentration from
an explicit bound on the mass of one observation. Compare classical
adaptive queries to an unbiased table, and derive the quantum
analogue by the polynomial method. Check whether a limited
independence version covers efficient predictors under an
additional promise. State how this interacts with the manuscript's
statistical implication and the distinction between bounded error
and low success witness search. This is a general proof constraint,
with no assumption that a computational attack exists.
## Direct use of the native direction game in the compiler

Can one use the canonical direction assumption itself without the
prior technical transfer back to the marked original word? Change
the release by inserting the original word between iid pads, then
resampling a compatible list from its entire record, performing the
ordinary remote walk and releasing the terminal record with the pads.
Attempt the chosen-edit reduction by recovering the ordered fine edge
given the two near records, including the proposal location. Preserve
exact correctness and quantify every conditioning loss.

Use this route also for a statistical lower bound on the actual iid
prediction optimum from limits on nondeterministic verification of
circuit unsatisfiability, avoiding dependence on the full comparison
chain in the earlier whole-record result. Assess exactly which
worst-case input lengths are involved. Test time zero, equal coarse
records, repeated letters, multiple locations, ties and finite-tape
errors. Keep proof assumptions separate from the asymptotic security
hypothesis.
## A single relation on a canonical representative

Test the possibility of deleting all order information between
commuting unequal gates. In the temporary calculus for the linear
encoder, isolate exactly which instances of the four-slot rule
are used. Try to generate them from a single orbit under renaming.
If several relators are needed, test a fixed tuple on disjoint
supports with padding in the compiler. Ensure compatibility with
the actual near-step law, source and terminal representation,
and eventual direction of the security implication. Check the
needed conservation of length and explicit paths, including
orientation, padding parity, wire overlap and multiplicity.
For conditional sampling of proposals with this dependence
relation, check that the assignment of event cuts remains
polynomial. Revisit worst-case complexity for the resulting
one-step game including the possibility of an exact PP comparison
on a short trajectory. Distinguish any new hypothesis sufficient
for iO from a proof for B or a theorem about its standard iid law.
### Two endpoint records and one fixed square

Use a palindromic partition of M into blocks of lengths 1 to 4
with a positive density of disjoint four-slots in either parity.
A record keeps only each block's permutation. Select a uniform
odd-numbered seam, insert gg or hh uniformly across it with
g,h a fixed disjoint pair, and sample an independent compatible
list for the initial record. Compare the remote record from the
reference start with the one from the other start. Give only the
reference and remote records. Test whether the private seam can
be recovered in the proof by reversible mixing of disjoint switches
on the blocks of the reference. Then use squares from iid exterior
slots to align an arbitrary four-position edit. Check the variance
criterion for hidden block products, the palindromic boundary
layout, the distinction between resampling one representative and
iterating a projected kernel, the exact stationary weights and
all time and size losses. Verify with a small product model,
all local cases or exhaustive reduced layouts.
## Certifying inaccessible information in an ordinary trajectory

Use the stationary pair at distance t+1 and the genuine first
transition as a supervised label. Identify B at the original lag
with negligible improvement in expected conditional log score,
including partial control of any polynomial number of initial steps.
Compare the unrestricted improvement with the entropy derivative of
the ordinary walk. Under a separate one-wayness premise on the
project's full proof sampler, use the relative entropy chain rule to
lower-bound the shortfall of efficient predictions over a sequence
of lags. Distinguish the effect of knowing only an efficient weak
predictor, the level of precision, and the particular time required
by B. Check finite Markov examples, including zero support, lazy
transitions, plateaus, competing baseline predictions and complete
trajectories. Use only theoretical security reductions. Look for an
explicit robust worst-case form via the earlier proof-system
transfer and any routes to restricting the range of lags.

Also compare the information bound with a relative success game
under completely independent uniform targets. A single controlled
transition followed by an honest walk gives a concrete test of
whether the rare success benchmark is exactly calibrated. Track
the costs for longer controlled prefixes and the difference
between a relative guarantee and ordinary one-wayness.
## Retaining the exact iid law in the short-lag comparison

Look for a worst-case to average-case reduction from arbitrary PP
instances to the ordinary one-step wire experiment with a positive
remote lag shorter than n to a fixed small power. The target is a
lower bound on expected regret against an optimal order predictor
under the true observation law, without an auxiliary report.
Insert only a short prescribed prefix in the proof and keep all
remaining letters iid. A collector following all relevant data,
and markers on their wires, should make interleavings neutral
for the ratio calculation. For more than one attempt force each
of four times the lag many special occurrences to be touched,
using the invariant of the product before an untouched position.
Check repeated names in the arbitrary tail, extra realizations of
four products, conditional filling probabilities, and the final
probability loss in the reduction. Try exact small examples with
all tails over a reduced alphabet. Distinguish the relative
precision and lag of this result from Assumption B.
## A full-duration forecast under the genuine iid law

Consider a uniformly chosen contiguous interval with its wire
record and the entire exterior public. Ask whether its last
gate has a fixed name. Supplying the true terminal after T
attempts gives a one-bit forecast. Compare the gain over
conditional resampling to Assumption B. Also test the separate
claim that absolute prediction near the optimum remains hard
under a worst-case lower bound, even with the whole terminal.

For that second statement, place a protected interval first with
one collector per data gate, followed by a rigid tail of polynomial
length. Before exterior proposals can reach its left end, the
interior should mix by linear-extension comparison. Prove a
uniform variation bound for every suffix by conditioning on which
attempts belong to the interior. Check that the schedule does not
leak the order and that crossing windows preserve the tail. Compare
the resulting error against the PP sign margin before accounting
for the probability of the entire prescribed prefix. Keep the
forecast benchmark and the computational resampling comparison
strictly separate.
## A full-duration one-bit comparison with a common distribution

Use a single marked ordinary redraw, with two candidate windows
ordered according to which of two disjoint gates occurs first
in a separate visible wire record. This representation preserves
the product and uses only the actual iid start and one compulsory
move. Check the equivalence via an interval of length one. For
high-quality prediction, encode all comparison instances of one
size as orders of a single multiset of commuting data. Separate
the active events from a pool of unused gates by a marker waiting
for the two probes. Employ the protected prefix from last.pdf to
obtain one common conditional distribution at the actual duration.
Try to retain one fixed informative observation for all inputs of
the source size using a union bound weighted by the true available
advantage. For the case of small statistical advantage, use the
common-prefix release argument to obtain certificates of
unsatisfiability at that same size. This should avoid an external
quantitative lower bound. Audit carefully how much hardness can
be attributed to an auxiliary ordering convention and distinguish
this direction experiment from the earlier unmodified whole-record
game. Verify the common-multiset construction, equal-product
involution and probability inequalities.
## A hard subset of the genuine one-step experiment from path search

Strengthen the log-score shortfall to computational prediction
hardness on a common subset of observations. Given accurate
posteriors for B or a pair of legal quadruples, check whether a
forecast of the actual first move follows by stabilizing the odds
against the no-redraw likelihood. Use laziness to charge exceptional
endpoints by a summable sequence in the lag. Seek one or many
particular lags and one fixed window and two fixed quadruples for
which any polynomial-size likelihood estimator has inverse-polynomial
error on the actual iid exterior and terminal.

Use a weighted threshold version of the hard-core lemma to obtain
one event depending only on the observation, of appreciable mass
in each arm, such that conditional distributions are statistically
separated yet hard to distinguish. Track losing the threshold by
normalization, quantify coefficients and use the small atom bound
to get a deterministic subset. Compare an efficient variant with
different acceptance rules for the two branches. Check how
one-wayness of the proof sampler, robust worst-case proof search,
or stronger quantitative premises affect the lag and security
exponents. Test small kernels for the summable exceptional
probability, proposal odds, entropy shortfall and conditional TV
calculation. This is a security implication. A single hidden subset
at one lag would still leave the entire input distribution at T open.
## A hard set and search reduction on genuine complete wire records

Compare a genuine first transition and one independent redraw
from the same window and exterior to two redraws from a fresh
compatible representative. The input consists of the starting,
two next and one terminal wire records. In the honest branch the
starting record and spare next record are exchangeable. Check
equivalence with B and the single-time order theorem.

A projected trajectory need not be Markov. Instead compute the
law of the two proposed records conditional only on the current
and final records, then use these one-step conditional kernels
successively. Test whether all pair marginals and the final record
are preserved. Bound the number of neighboring records and the
average tail of the conditional odds. Prove a search-to-decision
reduction from the existence of accurate estimators, using efficient
samples of compatible words and proposal witnesses. Preserve
support, the degree bound, short proof accounting, small atoms,
and a route from the project's earlier search hardness premise.
Check on a genuinely non-Markov projection and with rare edges.
## Return to the unmodified three-record order problem

Test a reduction directly for the original complete-record order
posterior at successive lags. At target lag t use the posterior
as a Barker acceptance probability on the ordinary projected
one-step kernel. The input pair at distance t+1 and the desired
pair at distance t have an explicit unit transport given by one
genuine first transition. Use both stationary edge marginals
and the polynomial number of one-step outcomes to discard rare
edges. Compare the remaining flow to reversible conductances
using the summable lag bound from subset.pdf. A Dirichlet bound
for a smoothed test could suffice for this particular change of
initial law, without a mixing-time estimate. Account for all
approximation errors using a bounded-density part of the current
law and handle the last constant number of steps by a direct
certificate argument. Quantify the proof budget and the precise
one-wayness premise. Test on non-Markov projections with repeated
holds, skewed transition probabilities and changing supports.
## Keep the actual posterior when passing to decisions

The common hard subset for one triple has different probabilities
under the two orders. Test whether a fair chronological comparison
on two independent observations removes this problem. Generate one
example from each order and display them in random order. The
better prediction is a comparison of the two posterior probabilities.
Use pairwise comparison regret to recover posterior accuracy with
polynomial losses on the actual iid single-triple law. An alternative
proof may use conditional variances and a collection of predictors
to calibrate on cells. Aim for two theorems.

* One invariant event of inverse polynomial mass with exactly equal
retention under the two hypotheses and inverse polynomial pointwise
signal. In particular ask if two records can be used as auxiliary
examples without distorting any of the actual likelihood ratios.
* One event decidable at polynomial size for each polynomial
adversary budget and each inverse polynomial gap, with the original
joint experiment conditioned on this event, retaining an inverse
polynomial statistical gap on average. Track the cost of the
selector versus the size of the tests and the quantum case.

Check that the unconditional two-example game is equivalent to
one at the same lag by simulating independent preprocessing and a
single exchange. Test with small distributions including atoms,
ties, near-extreme posterior, and noisy comparison decisions.
Distinguish a result about two independent ordinary draws from
the one-sample and whole-law questions still open.
## A single experiment at a hidden cut of the ordinary walk

Rather than using one estimator for each time, select a uniform
time in the same T-step trajectory, hide it, and compare the
record there to a single fresh ordinary move given the record.
For the original wire records take the remaining time uniformly
from zero through T. For a Markov observation use zero through
T minus one. The range endpoints ensure that the denominators
and terminal conditions in the proposed proofs are exact.

1. For the actual projected trajectory, sum the genuine successive
record flows. Compare to the Barker chain from the mixed order
probability by a quadratic bound. Try to bound mean hitting of
equal records from the actual endpoints at T by solving the
Poisson equation, without requiring global mixing. Include
tiny proposal probabilities and actual path lengths.
2. For full words and for a Markov walk choosing a fresh list
in the current fiber at every step, the mixed posterior should
specify a directed routing of the unit flow itself. Try to
obtain a path within the original time limit by first arrival.
Check lag zero, failure on pairs at exact distance T, and total
error at queries from the genuine occupation law. For the latter
Markov variant count paths in projected steps.
3. For the actual projected path test the corresponding statement
when a score predicts whether the first move is genuine or a
conditionally fresh neighbor. Distinguish the changed score
from the actual chronological order. Quantify all margins,
any earlier-search dependency, and the difference from hiding
at T. Check finite Markov graphs with lazy transitions, repeated
records, unreachable pairs, and left/right endpoint conventions.
## A worst-case proof problem and inverse polynomial margins

Use the canonical disjoint NP pair for Extended Frege. Its
two promises are a bounded refutation and a satisfying assignment.
Check the translation via the project's guarded word theorem.
Map the promises to a short legal path and unequal products.
Seek a randomized worst-case reduction using just order signs
with inverse polynomial margin, not precise estimates. Use
ordinary full words and also the canonical representative under
global wire renaming. These are Markov observations. Keep the
non-Markov wire-list case separate.

Test two lag conventions. First use an exact short duration t.
An arrival away from the destination must use at least one
nontrivial proposal. Bound how often all proposals in a distant
connected component can cancel by erasing that component from
the history. Compare the chance that the last proposal was
nontrivial by moving final holds to before the preceding change.
Try to derive an increasing neighbor in likelihood whose support
is near the actual discrepancy. Track errors at unpromised
comparisons over polynomially many queries, including endpoints
outside the promise. Second use the hidden uniform cut of a full
T-trajectory. Bound the total long-time tail at a typical suffix
by a diagonal heat kernel estimate.

For average case keep the actual iid start and estimate regret
at the margin only. A complete terminal word with one short
prescribed prefix costs a controlled probability. The aim is
to transfer to adaptive queries of sufficient likelihood at
that terminal, paying once for the conditional average error.
Quantify possible hard sets with symmetric retention, the
probability loss in width, and any dependence on assuming
hardness at every large length. Test finite kernels, including
the conditional path bounds, and explicitly separate this
from the desired hiding at a deterministic long lag T.
## Small blocks without a Markov assumption

Replace wire renaming by the full wire record on each block
of a deterministic partition. A uniformly compatible word
is a product of independent linear extensions. Only the near
proposal resamples this word. Keep the actual remote dynamics.
Track the connected component of proposals touching one
differing block. Try to move the first record-changing proposal
in that component to the front by removing earlier ones there.
The missing initial representatives can be summed in reverse
since a fixed-window redraw has column sums one. Use the local
fiber sizes to compare an arrival with its stationary mean.

At longer times bound the chance of hitting a typical terminal
record from any initial word by watching the first changes
across fresh block boundaries. Every such change needs another
contact with those blocks. Track the cost of the terminal
record multiplicity on all adaptive questions. Verify the
compression identity directly on a non-Markov example.
Also derive, under an independent nonuniform proof hypothesis,
a hard event with unchanged posterior and explicit mass at
the required stretched-exponential scale. Control the circuit
cost by a logarithmic dependence on inverse density.
## Return to the unmodified model at exactly T, without any special time

Try to prove a worst-case reduction to accurate average posterior
estimation for the original single triple of whole wire records.
Take a hard unsatisfiable constraint system J whose local refutation
size exceeds every relevant polynomial in n. Take an independent
canonical proof-pair problem C at a larger scale, either admitting
a short proof or satisfiable. Consider a path of polynomial-size
guarded words for C together with a restriction of J. Interpolate
over the binary assignment tree of J. Each node describes one
small partial-assignment cube. Its compiled conditional toggle
splits into the product of those of its two children by the
short local algebra in the 22 December theorem. At a leaf some
constraint is falsified. A depth-first traversal keeps only a
polynomial number of small words at once. Check every temporary
step, including intermediate words, to ensure the following.

* The starting word and the last compiled conjunction are joined
by a known path of at most 2 to the power O(number of J variables)
times polynomial length. Every individual intermediate word has
a prefix of one common small polynomial length and a known
four-slot edit to the next.
* When C has a short proof, every intermediate word admits a
short connection to the reference word, independently of J and
of the suffix. This proof need not be known to the reduction.
* If C is satisfiable, any short path for the last word would
supply a forbidden refutation of J even when additional wires
and a common suffix are allowed. The two terminal supports
at duration T would therefore be disjoint.

Draw an iid suffix, run the actual T-step walk from the reference,
and use exactly this terminal record at every comparison. The
positive branch admits a simultaneous lower bound on likelihoods
via path padding and binomial laziness. In the other branch at
least the last likelihood vanishes. Test whether all likelihoods
are bounded below relative to that at the reference. The likelihood
ratios telescope along the known path. Stop at the first tiny
ratio before any unsupported queries are needed. Check integrability
under the true observation law at this exact T using the following
fact for whole wire records. Given the prefix, its removal from
a record leaves exactly the suffix record. For any prescribed
prefix of length l the number of compatible words is between the
suffix fiber size and M to the power l times that size. The
stationary probability of the visible edge includes all such
suffix representatives. Charge estimation errors once per query,
allow nonuniform advice on the short hard J and account for
every resource and error exponent.

A second goal is to reduce from ordinary near-optimal decisions
on two independent same-time trials to sufficiently accurate
log odds. For arbitrary source input laws use the distribution
of the queried triples up to a likelihood floor. Its density
relative to the true iid law can be exponentially large but has
a bound with an exponent smaller than the accuracy exponent.
Pair regret controls comparison on this distribution. Advise
comparison examples, calibrate on a bounded log scale and
use minimax for worst-case inputs. Check if this yields hard
events with the unchanged conditional order, what strength of
source hardness is needed, and whether a single pure order sign
suffices. Distinguish impossibility of near-optimal success from
the desired upper bound on prediction advantage.

Explicitly test a small interpolation tree, conditional suffix
counts, binomial change of length and stopping the product on
both sides of a tiny threshold. Verify that already-zero
denominators beyond that threshold are never used.
## The scores of the marked B game and the genuine ordering decision

Apply the cumulative posterior argument to the exact marked B
distributions. Adjacent words at a prescribed marked window have
the same compulsory law. Compare each unforced word to this common
law using the original marked observer twice. Check the coverage
at the first tiny likelihood and the use of unmodified hidden labels.
Include the full-word chronological edge as an intermediate case.

For both marked and order games at T, use two independent trials
with opposite labels in random order. Control ranking error by
estimating clipped log odds under an arbitrary query law, which
can depend on a minimax distribution over canonical-pair inputs.
Use advice for reference comparisons, with explicit costs in the
resolution on the clipped log scale. Check how laziness and
a uniform lower bound on transition probabilities allow ordinary
polynomial margins under the second hardness premise. Record
all nonuniformity and the exact missing step for unconditional
prediction. Test clipping, threshold crossing, shifted pair
comparisons, and the selector mass with rational controls.
## A sufficient statistical sampling question for Assumption B itself

Take one marked observation V from a fair mixture of the unforced
and the forced experiments. Try to sample just one further
observation from the conditional law under two independent trials
of the same hidden label. The sampler sees V without the label,
the first observation must be preserved, and accuracy is measured
by total variation of the joint pair. This has no quantification
over efficient distinguishers.

Test whether the exact-time reduction for the marked odds implies
B itself under this sampling condition and independent hypotheses
on the worst-case canonical proof pair and on refutation sizes.
Track subexponential precision via conditional repetition only on
the actual marked queries, where the odds have polynomial floors.
Ensure the all-large-width and infinitely-often premises are
separated. Check possible weakening to a noisy common bit, a
separate output channel, and tests for simple sampling rules.
Compute the exact independent-resampling error, the loss from
ignoring the original window and the condition for iterated
rerandomization of a noisy bit channel. Do not equate this open
sampling problem with the proof of its security implications.
## Explicit sources for the separation premise

For the unmodified marked experiment and the complete record game,
connect the source of worst-case hardness in `native.pdf` and
`second.pdf` to (i) one-way functions admitting short proofs of
injectivity, (ii) perfectly correct public-key bit encryption with
short correctness proofs, and (iii) the existing black-box fixed-weight
binary assumption from the Dec 22 note. Track size loss and the
quantifiers on the original widths. Use only the positive security
hypotheses and the project's existing implication. These comparisons
do not establish the separate lower bound on refutation lengths or
the new sampling condition.
## Two unconditional output laws in place of a supplied challenge

Try to weaken the same-label conditional sampling condition
by using only two aggregate distributional calculations.
In an observation (X,j,Y) keep the frame consisting of j,
the exterior of X, the marked product, and Y. Under the forced
law the missing initial quadruple is uniform. Center any
candidate output law within this frame. Test the mean shift
from the actual unforced distribution, and the second moment
of two separate outputs given one forced observation. In
both cases erase the supplied input from the comparison.

Check the variance calculation via the posterior collision
probability. Keep full endpoints at exactly T, quantify
allowed error and relative signal size, and test the gap
between this criterion and pointwise joint simulation
on an explicit finite family of channels. This is purely
a sufficient condition and should be reported as open
for the actual walk unless verified there.
## Testing the output comparison on product-preserving operations

Establish a quantitative lower bound on min-entropy of the physical
permutation computed by an iid word at the exact even widths of
B. Test whether operations coming from wire interleavings, actual
longer rewrites or related transformations can suffice for the
two-output theorem. Work first with min-entropy and signed product
supports rather than presupposing which statistics are measurable.
Check simple singleton control signatures at weight-two inputs
for small words. This tests a proposed proof mechanism only.
## Priority result for the original iid experiment at T

Use reversibility to regard the marked update as the last
operation. Sort the first q equal doublets to the beginning
of the word, preserving the order of the other letters. Use
positivity of K^T to test for a return to the subset of words
beginning with q equal doublets, at almost every such sorted
word. Check the exact partition of the iid law by deleting
these pairs with their gate names retained. Reconstruct the
original iid law as a mixture of two possible starting words
in the same rewrite component, at their correct weights.

Strengthen the proof-complexity reduction to single-root
forecasts of the last marked window in an honest trajectory,
with arbitrary advice depending on the root. Keep the actual
terminal and the original forced-redraw comparison. Attempt
to remove random suffix advice by a simultaneous bound over all
source instances. Test the one-gate conditional version via
chain rule. Check the single-root and two-root decompositions,
positive-semidefinite recurrence estimate, remote-end marking
and local window posterior on exact small alphabets and small
genuine Toffoli windows. Distinguish the rare sorted root from
the ordinary iid root in every conclusion.
## Coupling one last step to one first step

Fix the actual iid starting word and mark (x,i). Obtain the
nearby word u by moving q equal pairs to the front. From u run
T steps and then one ordinary attempt. Show these two successive
words in random order. For the same hidden bit, independently run
the original marked B experiment from x at i. Ask for the output
terminal alone given x,i and the displayed pair. Test sufficiency
of conditional simulation via a local order-odds estimate. Consider
the weaker condition on two generated outputs involving the
antisymmetric part of the simulator under exchange of its inputs.

Test whether a simulator that only sends a short message from the
supplied pair to the output-generation step can satisfy this
criterion, even with public coins and arbitrary decoding. Keep
the original labels and the exact joint law, including ties,
and track size separately from precision. Check the calculations
on actual small heat-bath trajectories and a finite response
table with shared randomness. Verify the elementary postselection
description separately from any claim of efficient sampling.
## Statistical support restrictions for the two sampling questions

For the unconditioned marked sampler, test whether an operation
that only changes the product by wire names, short prescribed
actions or short masks could meet even the two-output estimates.
Use a min-entropy bound for an iid product based on single control
pairs. For a version conditional on a whole connected component,
test the distinct restriction that two independent outputs on
one supplied example are always within polynomial rewrite distance.
Use the known hard-prefix paths and count repeated suffixes in each
component. Verify product revelation on two active wires,
control-intersection variances, doublet reconstruction and an
abstract finite path for the signed-distance calculation.
Distinguish both obstructions from the nearby fixed starts of
`companion.pdf`.
## Certifying that an order is impossible

For one ordinary triple of global wire records at T, compare
the support question (one order impossible) against the promise
that the less likely order has inverse-polynomial posterior.
Test for a coNP upper bound and a reduction from the canonical
proof pair. Preserve the actual time, threshold of possibility
and observation format. Encapsulate an arbitrary four-slot
substitution using cancelling pairs on two common control wires
so that every compatible interleaving stays within a bounded
neighborhood of a chosen representative. Check reachability
and the inverse-polynomial odds bound separately. Distinguish
a list reduction with off-promise questions from a many-one
reduction on a single input. Include the marked bit case
with all letters revealed.

Verify reconstructions for representative edits including
different targets on both sides, identical letters and new
wires. Use an exact partial order computation to bound
linear extension positions and distances. Check the numerical
laziness and posterior formulas on small full kernels.
## Retaining complete wire records at one fixed remote record

Replace the supplied full-word edge in `companion.pdf` with an
ordinary one-step record comparison conditional on a single
remote wire record c. Take c from the sorted word, and prove a
positive-semidefinite recurrence estimate after averaging over
its entire fiber. Examine whether the rare query density
comparison holds for all promised inputs in one fixed row of
the original record experiment.

Handle possibly tiny likelihood ratios with two independent
mechanisms. In one, take a pair of honest observations at
the same c, one of each order, and hide their assignment.
Use nonuniform calibration examples in a grid of occupied
log-likelihood intervals. In the other, retain a single
edge and release a small integer furnishing a dyadic prior.
Do not claim the extra integer is part of the unmodified
game. Use the actual original B distribution as the target
in both cases. Also test what the comparison proof gives
for near-optimal decisions conditional on c without a
sampler. Enumerate small exact record quotients and extreme
likelihood ratios independently.
## One extra yes/no report at a fixed slot of the wire game

Preserve a single ordinary fair-order trial with the original
three whole records. For the other near record draw an independent
uniform representative. Report whether both the true initial
word and this additional representative target the last wire
at slot 2q-1. This bit is symmetric and independent of the order
given the near records before the remote record is supplied.
Discarding it must recover the original triple exactly.

Test whether the marker-pair construction in `certainty.pdf`
and the projected fixed-root proof in `anchored.pdf` let this
one bit replace the previous calibration inputs. Use only a
single honest attempt. Track support, the conditional order
posterior, the polynomial bound on adjacent score ratios,
the quantitative separation costs and communication obstruction.
Verify the event and the law on a finite nontrivial wire projection.
Check the equivalence to B of the actual decision game with
this report separately from the stronger simulation condition.
## Keep both marginal experiments exactly as originally stated

Draw an iid word x. Split the disjoint doublets into equal and
unequal lists. Interleave those two lists uniformly without
changing their internal orders, leaving the last singleton
unchanged. Let c be the resulting complete wire record. Prove
that c has its exact original marginal and fixes the same
permutation. Generate one genuine single-step wire-record
trial at c, and couple its private orientation to the original
B terminal from x at an independent mark. Require supplying
only that terminal given the displayed public data.

Test whether the position report of `slot.pdf` can be omitted
by installing enough cancelling pairs to use every wire in a
short suffix of the constructed prefix. Track the cost in
statistical precision explicitly. Compare how one additional
symmetric bit changes that cost. Confirm the stationary
interleaving construction on odd and even cases, the separation
of the hidden orders at the barrier, pair-support identities
and the exact half-variation equation. Do not silently identify
matching both marginal experiments with conditional independence
of their public observations.
## Retain exact marginals with a lower precision cost

In an alternative coupling keep the original iid marginal of
both experiments, one fair bit independent of both starting
words jointly, one unmodified triple, and one output y. Try
to compensate for very skewed likelihoods by correlating the
near lazy coin on a small event with the private bit. Derive
that event from the two starting data, with no additional report.
Use a partition of the gate alphabet and independent name
choices in equal doublets. Verify that enough biases occur
for a single fixed remote record and useful tests on the
other start, even for an arbitrary set of weak test gaps that
depends on all gates. Use the fixed-record lemma to test
whether the remaining simulation cost can be stretched
exponential in a small power of n.

Check shared permutation, gate-count decoding after all
interleavings, row and column fairness, exact branch laws,
calibration of extreme ratios, and the role of ties. Compare
the resulting condition with independent lazy coins. Track
any change to the joint experiment explicitly.
## A constant-error route for the original B

Test the following conditional argument. For typical pairs
of words u,v connected by a single ordinary walk of 2 k b
attempts, ask for a map of an independent hard promise
problem to one terminal word. On label zero its output
should hit every set of mass 90 percent under the ordinary
b-step walk at u with probability at least 60 percent. On
label one use v. Allow a nonuniform map for each pair but
require one bound on size. Require no estimation of tiny
posterior probabilities, no theorem about the sizes of
refutations, and no advice about which input is given.

Use the conditional means and variances of a real score,
applied after a common suffix at any point in an honest
trajectory. Compare k blocks of martingale variance with
the next single block. Test exact constants, integer
rounding, distribution of pairs under reverse histories,
and the return to the marked first step. Try independent
average and worst-case sources. Check the effect of replacing
almost all pairs by graphs of examples, and whether a
statistical analogue violates the known complexity barrier.
Use deterministic tiny reversible projection kernels,
small positive Toffolis, extreme scores and scalar
recurrence tests. Keep all extra assumptions explicit.
## Statistical Difference and a necessary restriction on a source

For the fixed-pair map of `cover.pdf`, if two rows have
variation near one, try to convert all promised instances
to ordinary Statistical Difference by advice consisting
of a single pair and its map. Normalize domination counts
via a new flag. Use a constant odd number of outputs of
the map, mixing in a random majority of samples of a
reference row. Check numerical thresholds, disjoint rows,
finite randomness errors, and the distinction between an
average source and a worst-case input map. Quantify how
often such separated rows must occur independently of
the map under the refutation-size premise. Apply the
verified theorem on Statistical Difference only to
uniform reductions, and give the precise nonuniform
conclusion otherwise.
## Return to proof tapes at inverse-polynomial endpoint overlap

For the long interval to one block comparison of `cover.pdf`,
fix two ordinary starts u,v from the stationary 2 k b walk.
Use a *fixed* independent generator with a stretched bias
bound against polynomial-size circuits. Permit an efficient
permutation of the random tape depending on u,v. Ask only
that the terminal law from u with the changed generator
tape overlap the ordinary row at v by an inverse polynomial.
Try a proof by transferring two score moments, with no
exponential size tests. Check whether enough edges with
this property would give the original B, including the
mark and time, and record the precise scales.

For this question independently check the unrestricted
permutation benchmark. Can one pack the right number of
seeds into each output fiber using ordinary short paths
and removing holds? Test random affine permutations and a
short universal mixing family as controls. Distinguish
pointer circuits of polynomial size, unrestricted assignments
of exponentially many strings, average overlap, and
approximation to the whole likelihood. Check conditional
limitations of an NP-oracle-secure version, if applicable,
and keep the exact construction assumptions independent
of a computational test on the walk.
## Keep just the complete wire record in the new sufficient conditions

First prove a fixed-time statement for ordinary walks.
At each deterministic time t well above n^10, including
the original T, try to bound the distance of each row
to a uniform interleaving given the entire wire record,
except on stretched-exponentially few iid starting words.
Test an arbitrary tilted set of starting words by averaging
over earlier cut points with their correct distributions.
Control the shift of those distributions by a decay of
total variation per unit time from initial relative
entropy. Separate the use of the previous whole-record
curvature estimate, including its rare event term.
Use the result for the endpoint map from `cover.pdf`.

For generator outputs, consider an independent ordinary
continuation after the changed part. Test whether a random
length and an efficiently checkable bound on contact graph
failure suffice to lift projected overlap to full overlap.
Do not infer computationally hidden interleavings from
inverse-polynomial statistical accuracy. Check the entropy
identities for tilted starts, the exact source of each
error, and stationary examples in small chains.
## Test uniform claims about classes of tape changes

Can an arbitrary fixed quantitative generator be used in a proof
restricted to affine tape changes, or to a predetermined size
bound for all forward circuits? Try a reversible injective
encoding of a secure generator with extra public uniform bits
and a fixed highly independent polynomial. Determine whether
every short map at that predetermined size can be made to have
almost unchanged *output law*, without regard to the size of
a test on that output. Verify the nonuniform and efficiency
quantifiers. Test a separate noncomputable-law version for
the assertion about generators considered only as measures.
Do not infer any obstruction at unrestricted polynomial size
from a construction depending on the polynomial. Check
small exact laws under reversible masks and limited-independence
moment calculations.
## Compare differences of measures directly

For the original marked B at M cubed, study the same stationary
pairs as in [cover](cover.pdf). Replace a map for all large sets
and the measure-preserving tape permutation by linear combinations
of differences of output laws. Permit a common arbitrary law that
cancels, randomized advice distributions and signed coefficients.
Try two norms. In total variation, characterize the condition by
single-call reductions from a worst-case decision via arbitrary
accurate statistical separators. Check the quantifier over mixtures
on promised instances, the complexity of oracle precision, and
the attainable complexity class for the worst-case source. With
a weighted squared norm, look for a quantitative dual that only
requires a pseudorandomness gap against polynomial size. Check
the connection to overlap and to routing on actual tapes, exceptional
mass and small finite spaces including missing support. Keep both
the coefficient and the depth of amplification explicit. Use
deterministic rational checks for calibration and sharpness.
## A single worst-case decision problem for the original B

Try to eliminate the separate conjecture about existence
of a map by making the input itself one randomized
circuit of fixed polynomial size. On a stationary pair
of public starting words it should sample the appropriate
ordinary endpoint law within constant error except on
a specified small fraction of pairs. Classify the
decision with a promised separated pair in the input.
Prove a quantitative oracle reduction from worst-case
decision to any predictor on the iid B distribution
at exactly its prescribed lag. Check whether a uniform
reduction suffices, how many examples it uses from the
unknown sampler, and how to remove the designated pair.
Check that the yes and no sides are meaningful without
appealing to B itself. Test variance recurrences and
decision constants on exact small chains, including
a reducible one. Distinguish promising independent
hardness assumptions from the walk-specific statement.
## What the worst-case lower bound itself would imply

For the sampler-code problem, try sampling a small public
list of easy pairs with their own classifiers, and take a
union bound over all possible input codes to test whether
the worst-case premise implies pointwise hardness at almost
every pair. Compare to a weaker oracle model with arbitrary
tables of randomized answers and nonadaptive classical
addresses. Try to prove a converse by moving a tenth of each
answer law, minimax on all statistical scores, and an
averaged threshold estimate. Distinguish replies of a
table from efficient generation and from exposing code.

At widths with enough statistically separated pairs, examine
whether one fixed pair yields polynomial-size samplers with
statistical separation and stretched-exponential computational
indistinguishability. Give quantitative direct amplification
for both classical and quantum tests on classical samples.
Relate this to the project route to the equivalence decision.
Check the constants, finite support trimming, sampling lists
and parity products on small exact laws.
## Keep the worst-case reduction polynomial even for small bias

For the unmodified B pair and time, replace the sampler's
constant variation guarantee by a bound on how much the
correct reference mass may be reweighted. Allow a small
integrated excess and study the full range of factors.
Try weighting the revealed block by a truncated geometric
law and comparing two runs of a test so that a weak gap
gives a worst-case decision advantage of order its square
divided by a polynomial. Check the positions of private
time, exact distribution of all test inputs under an honest
reply, how to handle effect of the public mark and arbitrary
reply laws, and which unbounded-error class is relevant.
Use exact test kernels for the weighted telescoping and
direct score computation. Distinguish the new premise from
the bounded-error one.
## Retain only canonical records at all interfaces of the worst-case sampler

Try inserting independent shorter walks before presenting
both addresses to the promised sampler. Use uniform compatible
representatives for each reference law in the definition
of its answer and give out one full terminal record. Prove
a bound for passing between the original and modified laws
for each start separately, with small exceptional fraction.
Do not assume commutation of resampling with the walk.
Check the joint distribution of projected addresses and
the two one-row error terms on a small noncommuting example.
## Beyond membership in statistical zero knowledge

For the specific restricted sampler problem, examine whether
the remaining open assumption can be supported by a general
result on statistical comparisons or a reduction from an
independent problem. Look for necessary structural properties
of the restricted problem and explicit forms of statistical
simulation that do not mention efficient tests of the walk.
Prioritize the full marked B at the original time. Distinguish
a code-level worst-case premise and a response-only premise.
Keep positive conclusions separate from conditional
implications, and retain obstructions to proposed reductions.
## Small bias using only complete wire records at one fixed lag

Try a signed expansion of a short ordinary segment minus
the same segment with two record fillings. A rowwise variation
estimate may control a power of this difference under the
uniform start even when it fails for a very small set of
individual starts. Put all previous signed terms after the
unknown reply, so the input address is an ordinary pair of
records. Test the shift to one public lag by the project
relative-time theorem, keeping all exponents explicit. The
target remains original marked B at T. Require higher
accuracy of the new sampler. Check small kernels without
commutation, signed order, normalization, endpoint labels,
and the two-call success bound.

Study the promise complexity of the corresponding worst-case
decision. Try a symmetrized experiment at both orders of one
or several well separated pairs, to remove dependence of the
reference entropy on the side. Check whether a fixed entropy
estimate about the two references allows a reduction to
Entropy Approximation in each direction of the decision.
Track what changes with advice, the size of the public
list and the meaning of statistical separation at each width.
## Compare the new promise to complete decision problems

Prove or rule out completeness of selecting an endpoint
law when the two reference circuits can be arbitrary.
Check exactly whether the public pair and many-address
promise can be imposed after symmetrization. For a weaker
test, take two generated laws with an inverse-polynomial
correlation difference against every highly accurate
statistical classifier of two given references. Attempt
to express this decision as one Entropy Difference
instance by a common denominator and a symmetric binary
channel. Track the different role of the two opposite
reductions. Test small finite laws with arbitrary
contamination including zero reference mass, and use
stated completeness theorems only after checking classes,
orientation and thresholds. Identify what the resulting
open map must preserve for original B.
## Test whether a relativizing argument can supply the missing map

Study a purely classical oracle model of the proposed
implication. Allow even the input codes of the worst-case
decision to use oracle gates, while the reference law and
the walk stay fixed. Can arbitrary independent statistical
comparison hardness, including two-sided noninteractive
proofs, and a length-doubling generator coexist with easy
decision at separated references? Use independent random
tables and a conditional transcript union bound over
nonuniform circuits. If relevant distinguish actual B from
this oracle comparison via the project's separate statistical
lower bound. Check finite table conditionals, public proof
simulation, adaptive revelation bounds and exact constants.
This is a test of possible proof methods for the new
conditional security theorem, with no claims about
unrelativized lower bounds.
## Keep the original duration and use one prediction

For the unmodified stationary triple, give a worst-case sampler
a pair of records whose spacing may be any polynomial integer
at least one. Generate a third word from the original update
so that either near record and this third record have exactly
the desired law. Check independence of the dummy side despite
its dependence on the two near records. Derive a single-call
reduction with linear loss and the signed conditions it uses.
Check a version with unequal ordinary prefix lengths totaling
a fixed separation, applied to the signed expansion of a
shorter continuation. Track the role of the supplied pair,
list, answer-independent advice and special case of no
eligible pairs. Compare access to the code, response-only
access and samples carrying generation coins. Test exact
probabilities on small stationary heat baths with noncommuting
projections and both unobservable and unchanged updates.
## Statistical randomized encodings and a program with no input

Use the SRE definition for promise problems of Agrawal,
Ishai, Khurana and Paskin-Cherniavsky and of Applebaum
and Raykov. A decision about a sampling program has two
fixed simulators. Test if ordinary bounded-error worst-case
hardness can give **original B**, with a uniform simulator,
no advice and no extra program inputs. Work out the exact
scale of description length required. Include the case of
very small distance by qualifying the widths and giving
a statistical alternative. Distinguish length-preserving
reductions to a fixed pair from merely having some SRE.
For a natural trajectory version consider which endpoint
of a complete stationary walk supplied a final fresh
continuation. Check whether a local marker and the whole
intermediate path can both be omitted. Verify on exact
small heat baths including null events, collapsed fibers,
nonuniform redraw sizes, one-step and long trajectories.
Test whether general SRE hardness alone would suffice by
a relative construction using two disjoint fixed simulator
ranges and an independent uniform encoding permutation at
each index. In contrast with a new pair of distributions
at every instance, the two ranges must be shared across
an entire input length. Bound the information gained by
a nonuniform sequence of cross-instance queries. Retain
the distinction between fixed program decision and B, and
between ordinary and strengthened eligibility.
## Statistical randomized encoding at the natural length

Try to replace the length expansion by generation of a rare
input pair to the conditional decision, using a long path
through logarithmic-size formulas with exponential refutation
lower bounds. Verify that every endpoint support at the
chosen time is disjoint for any shared suffix, also after
record resampling, and that amplifying these rare edges
preserves the small sampler error from the original iid pair.
Avoid hardwired input-dependent advice by asking for a
uniform source of systems hitting a hard one with probability
at least inverse exponential in their number of variables.
Keep the proof premise separate from the implication to B.
Test the mixture calculations with finite stationary kernels,
quotients, repeated path positions and both endpoint choices.
## Can original B imply the worst-case program bound in return?

Address the converse for a circuit printing a whole triple on
fair coins, with no supplied input. Seek a positive security
proof under a quantitative lossy-function hypothesis and the
project path compiler. In the actual construction require the
law at one fixed program description to be statistically close
on fresh coins. In the security proof alone, try an
indistinguishable change of the domain into a small image, then
a hybrid through just those outputs. A bit chosen by each
program must stay hidden even given all code and the ability
to choose its tapes. Derive a puncturable family at enlarged
parameters directly from a quantitative lossy key by two
independent affine extractions. Track the separation of the
two security parameters. Check exact correctness of the
intermediate programs, collision bounds for the extractor,
simultaneous use of a public seed, nonuniform image indexing,
an empty eligibility set and an almost-disjoint planted
alternative. Explicitly identify where the converse uses iO,
so it is not misread as an independent security proof of B.
## Removing the cryptographic auxiliary hypothesis in the converse

Replace the key and puncturable-family setup hypotheses by a single
worst-case lower bound, against bounded error, for high Shannon entropy
versus very small support of classical sampler programs. Use nonuniform
minimax only to prove existence of hard description distributions. Keep
the tapes inside each program polynomial. Prove that independent setup
descriptions can be hardwired in all reductions, even if they cannot be
sampled efficiently. Track which direction of the equivalence uses the
project compiler, whether the two orders still use the original walk,
and the change needed to the program tolerance with Shannon entropy.
Test large atoms in the high case, very uneven small images,
conditioning, hybrid budgets, the tolerance and empty promises. Compare
the premises with the published Lossy and Entropy Approximation problems.
Do not infer hardness just from membership in NISZK.
## A disjoint NP pair for the original experiment

Seek a decision input with a short, sound certificate for either
answer and a uniform verifier, without having to verify a variation
distance. Use the project's local Boolean deductions with extension
variables. Ask which one of two specified constant-word observations
can ever be printed. Require both a tape and a short proof excluding
the other observation. On an ordinary part of the tape require a
proof of a prescribed sampling form. Use an explicit short strong
seeded extractor on a certified injective map even given a short
hash of its output. Check that the proof works for arbitrary masks
on the hash and seed. For the converse, hide a reserved output with
a range test, and switch to a small image on which the short hash is
one-to-one. Track the multiplicity of seeds. Compare with the
canonical short-refutation pair. Verify that every deterministic
realization of the project's compiler has a polynomial-size proof
of correct evaluation. Check degenerate and noninjective examples,
overlapping seed sets, affine collisions, both orders of the
exceptional output, honesty of normal tapes, and perfect disjointness
even if the original distributions coincide. The target is the
original marked game or the original order of three records. No
additional information goes to the test in B.
## A worst-case equivalence problem with swap symmetry

Seek a version without exceptional tapes. Give a circuit selecting
a triple of reversible descriptions on input r. Require true
equivalence versus inequivalence and short certificates on a fixed
tape. On fair tapes require the ordinary one-step experiment in the
first case and only exchangeability of the near pair in the second.
Check both full words and all-wire records, averaging the test on
the actual output and its swap. Seek a converse using the earlier
average-equivalence theorem, the implication from E to a SAT size
lower bound via image hashing, and the program lifting results.
Consider which versions have statistical randomized encodings and
which give genuinely disjoint NP sets. Check their precision budgets,
the endpoint support on every binary tape including fallback, query
access to a program rather than random samples, and the distinction
between ordinary and stretched precision. Test exact exchangeability
with nontrivial conditional projections and the one-sample solver
in small cases.
## Quantitative basis of the equivalence theorem

Check whether the familiar lossy-function hypothesis used earlier
already gives the small-bias SAT bound from the December 23 note,
without assuming subexponential-sized security. Give a clear
separation between a security statement about the auxiliary
functions and a security statement about the original walk. For
the syntactic version, consider the option of using any fixed
polynomial-time sound certificate of injectivity. Verify that
the two actual NP sets remain disjoint. Check the power losses
when the SAT lengths are arbitrary and the lossy-key reference
is parameterized differently.
## Distance, middle position, and the same worst-case problem

Find out whether the one-step order test can be replaced by
a single ordinary long-spacing order test, without supplying any
addresses, trajectories, or conditional programs. Couple two near
records to one common distant record and enumerate a polynomial
list of possible local alterations. Try a statistic multiplied by
a fresh terminal comparison to make the expectation nonnegative
at every pair. Use this to relax the equal-case promise in the
controlled equivalence problem. Check whether the law of the pair
can be unknown, reweighted or drawn at a random spacing, whether
positive order strength can depend on the pair, and how the
test behaves when records are all identical. Verify by a finite
enumeration with hidden interleavings. Distinguish the raw and
refilled middle of a stationary trajectory.
## Three equally spaced snapshots and a permutation-invariant alternative

At spacing T, compare the ordinary word trajectory with independent
T-step continuations from a single unobserved iid root. Check the
converse from arbitrary symmetric laws with three observed samples,
the obstruction to using only two, and an adaptive version in which
the next starting point can be chosen from earlier outputs. For
worst-case equivalence, seek a completely symmetric negative class
with three pairwise different permutations for every control.
Use a common root for three independent unequal continuations, with
checking of differences using private pattern supports. Handle
simultaneous failures and collisions by a fixed valid fallback.
Test the likelihoods and tree identities in finite stationary
models and check cancellation of the common word in the exact
permutations. Keep the experiment in B unmodified.
## Streamlining the equivalence direction

Use the manuscript's Boolean path theorem on a circuit and a
zero circuit, concatenate the compiled list with the reversed
zero list and explicitly cancel. Try iterating one operation with
no preliminary refresh, using the earlier two-width argument
only as a template. The selected negative law may change because
the objective is the original B and the symmetric triple promise,
not replication of a fixed old unequal sampler. Check all
binary-tape defaults and both directions with small SAT bias.
Audit the manuscript's earlier middle-snapshot proposition
alongside its extension, with a precise comparison of constants.
Recheck aligned-pair deletion, marked tests and the inverse of
the common factor by exact finite enumeration.
## Three actual records with no refill

Keep the middle of the trajectory in its original interleaving
and show only three entire wire records at 0, T and 2T+j. Choose
j publicly uniform from zero to any small fixed power of n. Aim
for the exact B resources in both directions. First recover the
ordinary full-word clock by a signed reconstruction using the
interleaving estimate and a finite-difference estimate with
the sector parameter adjusted to the order of the difference.
Then use the full clock and the raw fixed-time triple to control
a score at the hidden middle. Test the fixed-time claim separately
and identify precisely what is still required. Include exact
matrix checks for noncommuting projections and the extrapolation
and sign identities. No assumption of Markovian records.
## One bit of the last word at fixed times

Can a single extra bit of the terminal interleaving remove
the public time adjustment? Use an independent random subset
of the bits describing a few slot ranks, then test whether
the order of the names of the physical wires already supplies
the subset through symmetry. The parity must be a fixed
function of one word, with the seed recoverable from the
record, and the data queried must be invariant under all wire
renamings. Check collisions for target and control profiles,
the small-bias cost for masks at growing order, record updates
from overlapping queried windows, and exact Fourier
reconstruction of a delayed record experiment. Include an
explicit withheld conclusion about zero extra bits.
## One actual step and a statistic only on ties

Replace the first lag by one real step of the original walk,
keeping the terminal exactly T more attempts away. On ties of
the two near records, the true local edge is invisible. Ask
whether a single randomized test of the first displayed word
on such ties suffices. Use the chain restricted to that record,
rejecting exits, then query one ordinary exit after a random
number of internal moves. Derive a telescoping identity for
the difference between the real order and the refilled law.
Check the subtraction on small kernels, including exits and
holds, and check the slot used to select a candidate neighbor.
## A pair of disjoint NP sets under one ordinary generator hypothesis

For a fixed stretched-gap length-doubling generator, use its output
to feed the tape of the original full-word or record experiment
through an invertible linear change of coordinates and a triangular
permutation. Try an exact equivalence between B and a worst-case
small-bias lower bound on two disjoint NP sets. A single input is a
positive Toffoli word at short rewrite distance from a compiled
selector with known interface. Use the actual word path to certify
the history. Check correctness at every input and every selector,
including generator collisions. For the reverse direction, try a
linear map separating distinct generator outputs on a few prefix
bits, followed by a puncturable mask at this prefix. Separate the
two security scales, including auxiliary information at each step.
Check whether the same proof gives explicit hard average samplers
and how far it is from an independent justification of B. Avoid
invoking lossy functions or the general program promise in this
new comparison. Verify small changes of coordinates, repeated
seeds, the puncturing schedule, a positive path and a fallback.
## Allow the solver to choose the public circuit before the word

Remove the independent cryptographic generator by considering
a family of disjoint NP sets indexed by an arbitrary public
circuit F. A private smaller circuit h supplies a mask for the
tape F(r) XOR h(r). Ask for a worst-case lower bound for every
public F. The proposed forward proof chooses a limited-independence
F for a fixed order test that simultaneously approximates the
two answers for every private h. Check dimensions in that order.
For the converse use the two-width sampler from the manuscript
compiler plus small-bias SAT hardness. Try constructing the
needed mask directly from two efficient samplers with disjoint
supports by typical sets and two independent hash functions.
Track all losses in both directions. Check if either auxiliary
quantity is needed and distinguish hardness for every fixed F
from hardness at only one unknown F. Inspect worst-case and
average-case quantifiers, including admissible parameter changes.
## A single public choice independent of any particular generator

Try fixing one algorithm for the public circuit, with unconditional
equivalence between the average hardness of disjoint samplable laws
supported on this fixed pair and the public-choice theorem. Use a
universal expansion that works whenever any two efficiently sampled
classical distributions have inverse-polynomial statistical distance
and stretched-small computational gap. Check overlapping supports
by constructing an entropy gap with a hidden sampler label. Preserve
polynomial size without assuming monotonic seed lengths. Verify the
quantifier about the fixed pair and keep its lone worst-case lower
bound separate from hardness of sampling distributions. Explore
connections to standard quantitative one-way function hypotheses
through security proofs and precisely stated literature results.
## Unconditional evidence for the worst-case pair

For the proposed public choice and fixed versions, seek actual
worst-case lower bounds in restricted circuit classes. Use an
explicit common convention for how a compiled selector chooses
the output type. Try conjugating one literal gate by controlled
wire swaps and reducing by actual four-slot slides. More generally
try an embedded constant-input evaluation within the guarded
evaluator, and check if it gives a projection of every small
circuit value problem into the promised words. Keep the two
template circuits equivalent on all required input wires, with
polynomial-size paths and uniform layout. Verify that B to release
still uses the same external compiler guarantee. State the precise
scope of any result against constant depth, small formulas or few
queries separately from general B and from the iid average law.
## Short refutations and feasible interpolation

Relate the two public-circuit word families to a standard interpolation question. Encode each witness by a CNF with only the proposed word shared. Use redundant positive paths and a negative disagreement input from the zero-control evaluation, then exhibit an explicit polynomial-size local refutation with extension variables for the conjunction of the two verifiers. Check which variables can be shared. Also give a direct refutation of the disagreement formula for typical equal words, and audit the distinction between that canonical pair restriction and the full pair. Check finite truth-table substitutions, local implication sizes, and the witness transport to each side. Seek a direct statement about average interpolation on ordinary samples and quantify exactly the independent hypothesis that would remain.
## Two unmarked full words

For the average interpolation statement seek a simpler selector of disjoint windows using three target names in far separated slots. The two outside any proposed redraw determine an event that forces the selection independent of the window's contents. Use wire renaming only to give that event a uniform positive weight, without reliance on a high-weight product. Check the bias loss and the use of reverse draws when the selector depends on slots that may also have been redrawn. Consider expressing the task using one concatenated word, with short path to fixed identity or explicit disagreement on a state.
## One fixed representation of every snapshot

Replace the randomized auxiliary observation on a tie by the same function of each of the three individual words, with no change to the original trajectory. Use the independent rank of physical names to pick a short seed. Try a polynomial-size table circuit obtained from limited independence to approximate every conditional walk statistic. Keep nonuniform advice, efficiently sampled public setup and fully uniform construction distinct. Investigate combining the tie statistic with the deterministic parity for the long spacing, using the same representation. Check both kinds of ties and the influence of the fixed ordering of labels in the generator. Preserve all trials. Test finite rank counts and conditional projection sums. Seek an auxiliary-free statement for the complete wire record if possible.
## Uniform implementation and idempotence

Use derandomized squaring on the fixed-record dynamics, with involutive generators given by reflections of each equal-product list. Prove an L2 approximation on every single record class from the operator norm of the resulting seed walk. Implement small-bias seeds by an explicit elementary finite-field construction. The wire-name rank can now supply all choices. Use the same rule for equal spacing by splitting the rank into two branches. Encode its extra bit by choosing one of the lexicographically extreme interleavings. Force both representatives to be fixed points and bound the exceptional probability from the iid law. Test per-record errors, inactive holds, tied positions, and occurrence consistency of the sorting rule.
## Worst-case complexity of this same uninterrupted problem

Recheck the PP reduction with conditional edge weights rather than independent fillings. The swap of the two probes must map the first fiber to the second bijectively and reverse all edge weights. Seek a fixed-threshold many-one PP-completeness statement at stretched separation for both the raw records and the deterministic single representation. Let the representation be the least word throughout a record with failed role profiles. All instances in the old reduction have inactive wires. Test the swap symmetry and positive projection on every small admissible edge, with unequal conditional probabilities.
## Remove the separate SAT margin hypothesis in the converse

Use the robustly-often formalism of Fortnow and Santhanam. Suppose one can solve circuit SAT with a tiny success bias at infinitely many large bounds for each positive exponent. Test support overlap of perfectly correct releases by a SAT predicate. Try to show that under B every pair of equivalent circuits has short equality certificates on arbitrarily long polynomial intervals of lengths, with one and the same verifier. Strengthen this if possible to statistical closeness on the intervals via conditional hashing with advice for one pair. Deduce exactly what noncontainment, or what concrete proof length hypothesis, suffices to make the public-circuit equivalence hold for B alone. Keep the two logical directions distinct. Audit quantifier order, padding and the uniformity of the NP verifier.
## Connecting the results on the same canonical representation

Combine the new deterministic individual-word map with the public choice theorem and the interpolation verifiers. Check that the proof paths between compiled endpoint words and the sampler outputs are bounded at the correct physical widths, that the type-one law stays exactly symmetric, and that positive paths on every sampler tape can include conversion to both representatives. Give an exact quantitative sufficient version with a finite-field polynomial as a public choice and test the order of the quantifiers. Write one front-door summary explaining which statements are conditional and precisely what is open.
## Rare extra information

Thin the deterministic representation by reserving an initial range of wire name ranks of mass 2^(-ceil(log2 n)^2). Outside that range, send the least representative throughout the entire class. Verify that even the conditional order scores with this selection use only a sub-stretched factor, that idempotence holds, and that both spacings still work. Quantify the statistical distance from raw triples and isolate the part that prevents simply dropping the bit. Investigate how the conclusion depends on the security precision.
## An assumption just about ordinary Boolean circuit descriptions

Eliminate the compiled program, its rewrite radius, and the specified unequal sampler from the statement of a sufficient lower bound. Keep only the fair-tape one-step sampler for the actual experiment. Ask for the type of a Boolean circuit given the promise of one of two short extended resolution proofs. The second side may use any bounded description independent of the last public coin, followed by a swap controlled by that coin, with a disagreement at the all-zero control. Check a public polynomial choice works simultaneously for the entire second class. For the converse prove polynomial extended resolution derivations that the actual released readout agrees with the sampler program on every control, using symbolic evaluations through the guarded reversible compiler. Keep proof size budgets independent of the small masks. Test the arbitrary negative class, disagreement witness, and symbolic readout gates.
## A single public list at each size

Can the Boolean promise use just one public polynomial per width without assuming a generator? Use the moment bound only on a test with maximal order gap for a specified size exponent. It can be selected in polynomial space for each fixed exponent by exhaustive enumeration. Index the bad coefficient lists for this one test, accounting for finite precision and the space to decode. Check a fixed public string selected by a universal space bound, independent of the walk, and the alternative of sampling the public sequence once for all widths. Test the latter without independence between widths. Distinguish public advice and a promise on a supplied string from efficient generation or an unconditional standard NP pair on strings with no promise.
## Meaning of an easy public function

Identify the Boolean promise for the zero polynomial or a public function that the private mask can evaluate with room to spare. Test both directions against deciding whether two representatives come from endpoints connected by at most T rewrites or compute different permutations. Require every supported transition to occur for some tape. State the precise consequence of transferring hardness from the zero list to the prescribed list, without assuming the transfer.
## Size of the first output range

Bound the number of controls giving any one initial record in a positive program at the prescribed public list, simultaneously over private masks. Use a bound on the number of words with a given complete record, independence at distinct controls and the public index argument. Include rounding and both the single and extreme representatives.
