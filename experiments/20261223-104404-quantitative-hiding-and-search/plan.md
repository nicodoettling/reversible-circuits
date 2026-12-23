# Quantitative hiding and search

Started on 23 December 2026 at 10:43:52 UTC. Original two-hour budget extended by the user to eight hours total, then by another eight hours at 17:50 UTC. The new end is 24 December 2026 at 02:43:52 UTC.
Base 2fd03c2d382715024983f6dbe1bc3a86f889259d. The question is a
security proof for Assumption B. The historical heat-bath problem
is a different question.

Use the stationary law on full positive Toffoli words. At even n at
least 26 physical wires, d=n choose(n-1,2), M=2n^4+5, T=M^3.
Controls are unordered and all three wires distinct. Rightmost acts
first on all inputs. Draw X iid uniform. An ordinary attempt holds
with probability one half, else chooses one of M-3 nonwrapping
windows uniformly and independently redraws an ordered equal-product
quadruple including self. The observer sees X, an independent uniform
window index I, and the full result of T attempts from X or from the
extra unconditional redraw at I. Target a gap at most 2^(-n^gamma)
for one positive gamma against every polynomial-size nonuniform
classical circuit for all sufficiently large even widths.

## Proof objectives

Seek a reduction from an independently specified assumption to
this exact game. Consider worst-case and average-case reductions,
and search tasks using quantum states or ordinary samples. Track
every loss in advantage, time, circuit size, advice, copies and
the sampling model. Seek techniques preserving small biases at
polynomial size. Compare to the earlier large-length inversion
and decision results. Use well-defined finite checks on identities
and probability comparisons. No inference of asymptotic security
from computational examples. No investigation of attacks on
deployed schemes. No change to production samplers.

## Reproduction

The report will record commands, versions, parameters and seed policy
for each diagnostic. All material hypotheses and limitations accompany
the arguments. A review claim will be separate from a finite check.
## First reduction

Use a secret binary vector and hide the parity of each query by
the order of two exchangeable candidates. Prove a one-shot squared
success bound by phase kickback. For the other direction interpolate
in a sparse substitution probability, charging all first derivatives
to one ordinary record and keeping oracle simulation at polynomial
sizes. Check a one-state version using an orthogonal family of
verification targets, with four-wise independence. Seek a worst-case
formulation and a separation of the extra quantum access from plain
witness hardness. Test exact expansions, independence requirements
and edge cases on small distributions.
## Classical instance with a classical answer

Use an exact compiler, a hidden seed and an independently shifted
table of tapes. The sufficiency proof must use only correctness.
Verify the converse under quantum B, a quantitative doubling generator
and the paper's compiler proof, by changing one address at a time
inside an obfuscated program. Track the domain size, size of advice,
one-wayness on *any* preimage, and whether extra access remains.
Check the construction on toy tables, including repeated tags,
a degenerate expander, address order and the auxiliary input mode.
Explore worst-case consequences and the relation to the public
crypto-notes results. External claims are not assumed as verified proofs.
## Simultaneous erasure at the actual horizon

Partition into consecutive quadruples with up to three leftovers.
Condition on each block product. Seek a simulation of the terminal
word reading only a sublinear number of the initial representatives.
Use a prefix of exactly w floor(n^(2/5)) nonhold proposals, analyze
it by conditioning independent Poisson clocks on their total. In a
regular local region transport labels by shuffles and change the
permutation at the first contact of two tracked labels. Check that
several such changes are bijections of the tape and that simultaneous
changes on disjoint label sets agree. Use an exit-time bound and
spatial concentration. Check exceptional boundary windows and finite
time. Derive consequences for high-weight parities, linear codes,
quantum side information and the proposed signed transfer from
independent search. Check small finite schedules exhaustively
and use exact arithmetic for the drift inequality.
### Refinement

Use dyadic epochs of w h nonhold proposals up to h of order n².
Use an online representation of the walk by independent permutations
of product classes. Keep uncertain order choices symbolic until a
wire conflict or complete coalescence. Upper bound the pending slots
by a set measurable from the true permutation tapes, independent of
the current iid word. For the next epoch bound a first conflict for
one tagged slot with a moving version of the earlier vacancy argument.
Seek an O(M log(n)/n) adaptive reveal count with exponentially small
failure. Verify the one-wire-overlap permutation law, control of
unread data and actual histories, and the triangular maps in the
coupling on toy examples. This replaces the first static-cone plan
if all dependencies check out.
## Smooth conditional min-entropy of an ordinary iid word

Reverse a stationary path and consider its final short part. Compare
the physical process on that part with a pure shuffle of distinct
slot labels using the actual uniform permutation components. Track
failed labels by the vacancy estimate. Upper bound maximal
concentration in the ideal shuffle by censoring to small intervals.
Include the sparse exceptional paths, finite horizon, repeated gates,
and disclosure of multisets and products. Test the elementary
majorization argument and compression counts on small examples.
## A stronger bound from a recursion on spatial intervals

Try to prove a bound on the exponential moment of positive information
density for an entire product layer. Include counts of the Poisson
clocks to allow an exact return to the original lazy T. Use the small
mean from stationary entropy at duration sqrt(length), a constant
number of independent intervals with cross-boundary corrections,
and a separate estimate for large and small values of the information
density. Check the marginal law used for charging corrections.
Seek a square-root size loss in the ordinary worst-case and average
search reductions. Test moment recursions on finite abstract channels.
## Stronger moment estimate by disclosing crossing updates

For each interval of an ambient line, observe the full terminal
word, public schedule and the old and new quadruples at crossings
of its two ends. Posteriors then factor over separated intervals.
Telescope conditional mutual information for that interval alone,
charging O(log d) per observed crossing. Use finite propagation of
local records to factor exponential moments by spatial colors and
a time proportional to the interval length. Target a subpolynomial
moment scale and transfer search under every fixed positive stretched
exponent. Check all conditioning assumptions and finite calculations.
## Explicit reduction to a one-way function and the linked Max-Cut note

Encode the ranks of the original iid representatives by uniform
binary strings in the relevant residue classes. Release the products,
an independent random binary matrix, the masked rank string and an
arbitrary one-way image of the masking secret. Use the same native
walk and one extra redraw experiment, including the schedule. Seek a
quantitative multi-record result. Prove a one-shot quantum inversion
bound by Fourier sampling on the matrix and the mask. Obtain a
classical inversion bound by isolating one row and a list of heavy
Fourier coefficients. Check the nonuniform quantitative statement
of crypto-notes 79, Theorem 7.2(a). Track why original plaintext
exposure is outside the result. Test exact matrix coefficients and
dyadic sampling costs on finite toy channels.
## Worst-case witness version

Replace the one-way image by a unique verifier instance. Use a finite
minimax argument with verified search and affine isolation to obtain a
single possibly unsamplable law with a quantitative guarantee against
all smaller circuits. Give pointwise and average implications, an
explicit width cost and a control using the same display opened in
full. Test why the unencoded comparison remains necessary for iO.
## Permutable keys

Use only the one transformed key interface. Derive a statistical
lower bound and a generator from ability to hide positive Toffolis
by controlled swaps on a logical slice, charging every physical gate.
Check the converse with the precise support limitation of note 127,
decomposability, quantitative expansion, and the manuscript compiler.
Distinguish a fixed pair of exposed factors from a single sampler on
all gate lists. Check small anchored flips and orientation projections.
## One common sampler for all comparisons

Give a sufficient two-program distributional simulation lemma for
the point-swap family of note 127. Use fixed disjoint independent
keys at cuts and a common link compiler. Prove an explicit bound for
four-step physical edges by interpolating on constant-length middle
products. Show a restricted unconditional construction with triangular
quadratic masks, and an entropy obstruction to extending independent
statistical masks to all cancellable pair rewrites.
## Strength of the auxiliary two-program condition

Prove a converse for an *augmented* transformed key using a quantitative
generator, perfectly correct iO and one base point-swap family. Generate
responses only at validated interpolation queries. Check deterministic
offsets for a single call per side, puncturing with literal replies,
the quantifier over outer keys, size dependencies and total error.
This is a calibration of the goal, separate from a construction for
the unmodified point-swap family. Test the finite wiring and the
joint law on small permutation domains.
## Full B from short disclosures

Seek a reduction at the actual fixed horizon from the gap with all
initial ranks public to correlations with only a sparse subset. Use
an independent small initial Poisson interval and a deconvolution
of the binomial count. Invert a product of simultaneous redraws on
one disjoint layer. Analyze the resulting signed measure over words
of proposal starts modulo commutations on disjoint supports. Bound
total absolute mass of large components by a subcritical cluster
sum and prove positivity componentwise on the others. Extend the
locality moment proof to a fixed spatially clustered prefix via
Hellinger distance along stationary paths. Use the resulting
positive factorization and moment estimate to control high
orthogonal degrees of the conditional density. Verify the smallest
cases for count recurrence, cluster weight formula and elementary
expansion with rational arithmetic. Track every exponent in going
from the original game to one bit of plaintext information.
## Single-pair and two-pair consequences of sparse disclosure

Investigate whether the native comparison is equivalent to changing
a hidden retention probability in a fully randomized layer. Also
compare sharing a hidden start, sharing rank choices and sharing
only the *locations* of private disjoint redraws in two independent
experiments. Use the sparse projection theorem to remove public
initial representatives from the two-sample criterion or use
the actual stationary input words while removing all hints about
the locations. Track the precision when the expected number of
retained positions or reused choices is at most one. Test the
identities of the two variances, the role of the common phase,
the spectral attenuation and the difference between exactly one
retention and a random count of mean one. Seek a useful connection
to the independent encoded-orders result.
## Statistical approximation by small sets of coordinates

Use the positive factorization and likelihood estimate to approximate
the full joint law in absolute mass by a signed law of low degree in
the representatives. Prove that every sufficiently independent choice
of private redraw locations fools every full list observation, even
without computational limits. Extend to fixed choice vectors in the
two-candidate setting using swap symmetry and to high-weight linear
functions. Construct a compact deterministic expansion of fresh coins
by polynomial evaluation over a binary field. Compare using independent
field-polynomial seeds in several records with reusing one seed twice.
Test the exact small-field marginals and the signed identities.
## Worst-case SAT and the exact equivalence experiment

Use the project's comparison for connected short prefixes first on
a worst-case 3-CNF inside an ordinary shorter walk, then on the
path-verifier formula of the original equivalence problem. Show that
a decision gap for the original distribution would give a worst-case
SAT algorithm under B. Repeat the final decision trial outside the
calls to B, allowing a larger worst-case circuit and only polynomial
test size in both uses of B. Give a standalone version using iO of
the predicate of being a tape for an obfuscated zero circuit. Compare
with Komargodski et al. Observation 2.1 and Lemma A.1. Check size
translation for exact uniform inputs, almost-everywhere nonuniform
SAT bounds, the quantum circuit model, and the unaltered relation
for finding any path. Test the direct conditional expectations and
the two layers of quantification on toy finite channels.
## Removing the extra quantum-generator input under worst-case SAT

Seek a quantum reduction from any quantitative classical function
one-way against quantum circuits at polynomial size to a quantitative
doubling generator at polynomial size. Use the next-block approach of
Haitner, Reingold and Vadhan, Theorems 4.1 and 5.1. Supply a complete
proof for this precision. For the next random linear bit use quantum
Fourier inversion with a uniform guess of the prefix followed by an
exact sum over all possible preimages. For the extractor use staggered
independent groups, one current block at each offset, without
computing the sizes of the fibers. Check that the input and output
lengths permit actual stretch including all public randomness.
Use the result with quantitative inversion of the ordinary endpoint
map from the preceding proof. Test the one-shot bound, conditional
entropy gain and column accounting on finite examples.
## Closing the quantum implications

Combine the new quantum expansion proof with the manuscript's actual
equivalence experiment, explicitly using a generator range formula
at the smaller width. Determine whether the existence of *any*
quantitative quantum one-way function is the precise extra condition
over quantum B. Compare to one-wayness of the ordinary endpoint
map and to the public function with an obfuscated program. Track
which implications require the Boolean compiler and whether any
need the worst-case SAT premise.
## Audit of the Boolean and direct word inputs

Check the calculus used by the paper's two word constructions.
Try a different implementation of the comparison path by reversible
thresholds on input assignments. The local update at threshold r
must append the full assignment test on the right, with a path of
polynomial length and at most quadratic peak. Test the order of the
commutators, explicit variable cases and carry recursion. Seek
quadratic length for multiple outputs without concatenating
independent guards. Adapt to the direct clause-product word in
the equivalence sampler. Verify on all states for small circuits
including dirty registers and zero selectors. Retain the exact
distinction between the path used in the proof and what the
compiler constructs.
## Linear length while preserving local derivations

The quadratic threshold proof motivates a stronger test. Use one
commutator around a forward and reverse chain of bounded controlled
additions on dirty wires. Derive a balanced cut without invoking
any transform at its own length. The extra conjugator must be
removed locally. Prove the peak stays linear even for a carry
through all bits, with no accumulation of waiting words. Check
the literal group identities, the full register transformations,
mixed targets and bounded nonlinear clause atoms under all relevant
selectors. Keep the earlier proof separately, as it uses the
unchanged direct word from the manuscript. A shorter direct word
would be a new option for the sampler.
## Worst-case SAT at the same circuit-size budget

Test the exact quantifiers for an if and only if. Use circuit SAT
of fixed total binary length bound a, randomized or quantum
polynomial-size circuits and worst-case margin over one half.
Translate failure of that assumption to the original equivalence
comparison by direct verification of unequal products, including
padding for every a. Conversely incorporate the inner/outer
comparison without repetition by centering at the midpoint. Test
whether existence of any quantum witness-search lower bound of
the corresponding precision suffices via isolation and one Fourier
measurement. Include the distinction between worst-case SAT search
and ordinary path search, and the difference between average input
and worst-case guarantees. Check small finite distributions,
isolation and calibration.
## Time direction from two words

Try to replace the mark by time reversal of one stationary channel
that preserves the entire permutation. Use a single deterministic
involution J on words. Select a window, an exterior slot, and a
rank reflection from bits of the permutation evaluated on the
all-ones input. Condition the reflection on a target in the
exterior slot. Compare (JX,Y) and (X,JY) with (X,Y) an ordinary
pair. The test receives just the two words. Require unbiased
recovery of every marked representative, including fixed points
of J and accidental ties. Bound the exact loss at the original
polynomial budget. Test the permutation symmetry and all support
conditions for restricted finite models, including correlations
between the trigger targets and the affected quadruples. Check
the number of differing targets with a proof based on isolated
updates. This is a separate question from the T versus T+1
unmarked clock.
## A single exposed position and one exterior bit

Use an independent word of raw gates as a reference. Supply the
products and uncovered letters, the marked candidate pair, the
entire terminal and one deterministic bit indicating whether
any exterior block in the same phase matches its reference
quadruple. No matching position or count is provided. Try to
recover sparse tests by inversion of the no-hit average on just
their coordinates. Seek a version with a fixed majority of hidden
binary choices, using elementary Fourier coefficients including
the even modes. Check degenerate layers, class singletons, ties
and exact recurrences. Distinguish the question with no exterior
bit and all other representatives hidden.
## No exterior transcript and a slight tilt of private orders

Eliminate the random reference and answer from the public
interface. Keep the product record and one candidate pair.
Choose private representatives in the other blocks independently
given the products, tilting one deterministically specified
quadruple per window by a factor 1 minus epsilon. Take epsilon
equal to 2 raised to minus the squared ceiling of log2 n.
Build the template from the public all-ones image only.
Under one simultaneous wire permutation, prove near independence
of the pulled-back template on small collections of slots even
when conditioned on every wire appearing in those slots. Then
transfer the no-match inversion with an elementary product
expansion. Verify the extractor after fixing coordinates,
the dependence of the pulled-back gates on a relabeling,
and tilted kernels including singletons. State explicitly
why setting the tilt to zero requires another argument.
## Stationarity after erasing an entire disjoint layer

A stronger direct proof may avoid any tilt. Let A redraw all
blocks of a disjoint layer conditionally at their products.
For the ordinary stationary endpoint law mu compare A mu and
K A mu, with K acting on the displayed initial list only.
No original representative or update mark is included.
Assume this one-step invariance for all four phases. Use a
common reference averaged over a short range of walk lengths.
A variance telescoping argument should permit an adaptively
chosen number of steps before each projection of the test
away from the range of A. Track L2 contraction, signed
simulation cost, discarded means and the absolute tails
under the true law. Use the exponential moment on private
blocks only after handling growth of the test on the exceptional
event. Transfer back to the original T by finite negative-binomial
interpolation. Seek a genuine one-block version with arbitrary
adjacent exterior letters of total bounded length. Test each
operator inequality and time shift on small reversible models.
## Time evolution of the resampled law

Replace stationarity with agreement of nu_t K and nu_(t+1)
where nu_t is the joint law after resampling a disjoint layer.
Telescoping the variance backwards using the moving reference
should cost no more than the stationary case. A single ordinary
transition can introduce nonuniformity on at most two neighboring
blocks of the layer. The difference therefore pairs only with
the constant, singleton and adjacent-pair projections of the test
conditional on the block products and terminal word. Compare
these projected tests on the true law before and after the
step. At most four literal representatives, covered by two
neighboring pairs, should suffice. Seek an exact constant
sparse-equivalence theorem and clean conditional-law assumptions.
Verify each algebraic projection on small heterogeneous product
spaces, including a noncommuting transition.
## Retaining less initial order

Group consecutive four-slot blocks into packets of b letters,
a multiple of four. For each packet using pairwise disjoint
supports reveal only its unordered gates, and otherwise retain
the old four-slot products. Ask for the same four-choice bound
using packets. Check the visibility of packet changes under
the four-slot redraws, the variance inequality for a uniform
shuffle, and the change in the likelihood theorem used by the
moving-reference argument. Track the allowable packet length,
including a growing polynomial power given a sufficient gap
exponent. Measure the number of hidden orderings directly under
the iid law. Verify exact small projection and variance comparisons,
without changing any production sampler.
## Quantum access to a fixed table

Compare coherent queries that use the same public-format encoding
twice with queries that change its short random seed at each address
on each call. Keep all raw records fixed. Target the two stationary
laws of the quantum note or the four-block parity comparison.
Bound the fresh case for arbitrary entanglement by a trace-norm
estimate and classical adaptive sampling. Test the multiplier in
the presence of repeated addresses and multiple valid outputs.
Track the precision and circuit cost of the reverse implication.
Determine which form follows from an ordinary search assumption.
Use deterministic small-field enumerations only.
## Keep the products at both ends

Use the single partition into consecutive four-letter blocks and
one last letter. The target is a compression of both endpoints of
the original iid stationary pair, with a publicly chosen lag between
T and T + n^5. Change only two neighboring product fields in the
first compressed word, either by refreshing both at their joint
local component or by filling representatives and attempting one
specified crossing. Check sufficiency for B at exactly T using
the symmetric endpoint evolution and a likelihood bound at both
endpoints. In particular the terminal update no longer commutes
with the compression. Test local component sizes, the weighted
law of product decompositions, conditional likelihood and the
two-endpoint variance argument. Test the necessity of starting
interpolation with a first-word comparison.
### Fixed time refinement

Avoid the extra public lag. Choose a delayed test with small
conditional variance and restore the original time in expectation
by extrapolating at squared integer nodes. Bound the total absolute
interpolation coefficients, propagation of late centered terms
under the true law and the rare-event loss. Compare shifted binomial
laws directly, including zero support at the edge. Restrict the
packet exponent if needed. No extra time index in the final game.
## Can two-letter changes alone control the full four-slot walk?

Keep the exact native channel, products and iid root. For a test gap
on two-slot identity replacements or commuting interchanges, try to
bound every four-slot one using spare equal pairs from the random word.
Compare the same gaps after one additional ordinary step, exploiting
the opposite endpoint for implementing the time change. Take mixed
differences over filler in the three gaps between target letters.
Keep track of conditioning and congestion and of a sufficient supply
of pairs. Test the classification of disjoint-support products on
twelve wires, enough for every possible support of a four-letter
word. Check length-four identities separately if needed for the
stronger square-only question. Use deterministic full binary action,
with optional exact preliminary filters and no random sampling.
## One square choice

Remove even the commuting-order premise. Use the same native
fixed-time game as above. Write the three-gap identity in raw
four-letter averages with the identity average retained.
Compare insertions into a pair of existing squares to obtain an
additive identity at a cut. Try to make its remaining differences
vanish using two words that share a three-gate suffix and each
have unique four-gate factorization. Prove uniqueness symbolically
for distinct-wire chains, including the control order, and check
the correspondence between the cuts and the padded contexts.
Test the formulas formally without imposing commutation anywhere.
Aim for a square-only proof independent of the twelve-wire
classification, with fixed disjoint alternatives and undisclosed
gathering history.
## A single cut of two product descriptions

Combine the two-sided product theorem and square moves. Start with
a fixed cut between adjacent four-letter products, including the
boundary before the final singleton. Insert one of the two prescribed
repeated gates across this cut, then redraw every group at its
product. Use exactly the ordinary lag. Show that square hiding at
these cuts controls the resampled full law using an aligned change
and a gate on disjoint wires. Check every alignment and the last
singleton. Identify exactly which permutation keys are shifted by
the change. Separate correctness, pseudorandomness and the task of
protecting the distribution of the published records.
## A hard-core bit with a sparse or dense direction

Take n candidate bits at actual adjacent repeated pairs in an
ordinary iid initial word. Use disjoint pairs beginning at odd
slots, selecting a uniform subset among the repeated ones. Test
equivalence of hiding their whole vector to B, including endpoints
and the rare low-count case. Apply the established signed
approximation to obtain statistical bounds on high-weight parities
and random linear sketches. Then use an independent uniform k-bit
secret s and a quantitative one-way image f(s). Expose a uniform
matrix A and the additive mask of the candidate vector by As.
Test the Goldreich--Levin direction A-transpose h as h changes from
dense to sparse. Keep all other distributions identical. Track the
exact exceptional Fourier term and whether recovering the secret
itself remains hard without B. Test identities on small binary
channels and the degree change from four letters to pairs. State
the first unproved step with exact order of quantifiers.
## Precision needed in the hard-core experiment

For the same n choices use a local coupling up to a Poisson time
of order n^(2/5). Separate active sites, check initial disjointness
and the probability of a joint window before boundary information
can enter. Bound the total number of possible dependencies of the
actual terminal list on the bits. Use this estimate to compare the
advantage at p=n^(-1+eta) with the mass (1-p)^n of the blank
choice before conditioning it away. Track the difference between
a polynomial and a stretched-exponential factor at this scale.
Test exact small probability identities and the meeting calculation.
## Independent samples of hidden linear bits

Make the search problem more standard. Use independent instances
of the single fixed square experiment. Each instance carries the
bit a_i dot s of one common uniform secret at an independent
uniform public address a_i. Give f(s) as ordinary input. Estimate
the loss in any-preimage search directly, and in prediction at
the XOR of t of the addresses, with one ordinary hard-core bit
test and exact expansion. Try to prove a dichotomy between
subpolynomial t and t growing as a fixed power. Couple the
fixed gate names by following two empty positions on a stationary
iid background until they share an update. Check that the argument
preserves the full public starting context and the exact schedule.
No signed density approximation or compiler assumption in this route.
Use the stationary entropy increment to control squared posterior
bias at cost d, averaging over a repeated name before using wire
symmetry. Check whether L2 orthogonality permits n^5 trials. In a
single walk, try to combine that moment with smooth conditional
min-entropy for the selected names. Measure the error at the
probability of a nonempty sparse subset normalized by (1-p)^n.
## Time comparison

Ask whether one can replace B by the unmarked decision problem
between the ordinary pair at T and at 2T. Use the same alphabet,
schedule law and stationary initial list in both arms. Track the
exact simulation cost at each advantage. Separate polynomial and
stretched-exponential test sizes, including the corresponding
consequence for the compiler. Explore the projection inequality
for tests that process each endpoint separately, with bounded
communication or a supplied center. Check small finite symmetric
kernels, boundary time, noncommuting updates and joint test costs.
## Conditional variance by paths at a fixed lag

Use a stationary window of length T along one ordinary path of
length 2T. Slide its endpoints together, paying only the
two endpoint energies at lag T. Test how far this suffices for
the conditional variance bound, including symmetric scores,
scores smoothed at both ends, and scores of conditional mean
zero on both marginals. Avoid fixed-root routes through atypical
intermediate pairs. Verify on exact short heat-bath trajectories.
## Reaching a specified terminal pattern

Test a geometric sufficient condition for the one-sided estimate
using paths that enforce any fixed number of prescribed raw terminal
letters. Handle overlapping and adjacent positions by matching
specified slots with free slots before inserting squares. Use a
common exceptional set independent of the public root. Check the
operator bound for the transition restricted off the target and
the bad set. Only the argument using the unmarked time hypothesis
should transfer the resulting estimate to the original unsmoothed
one-step energy. No inference from bounded-width scores to all tests.
## Time scales and conditional path overlap

At the same T, measure disagreement of two independent endings
of length l after the same T-l prefix. Compare l with floor(l/2)
down to the range controlled by actual laziness. Seek only a
polynomial relative inequality at each scale, with additive
stretched-exponential error. Test the proposal on noncommuting
finite heat baths. A second target is a sufficient geometric
condition on the overlap of two posterior distributions on the
middle state. Check when an independent resampled bridge route
can be used, with its precise change of measure. Treat any
distributional comparability that remains as open.

For the bounded-pattern result, also allow a small positive
power of n edits at once if the pattern can be reached from
a typical endpoint by that many edits. Check the dependence
of the exponent and distinguish repeated names from arbitrary
raw prescribed slots.
## A coupling from the likelihood ratio and a common continuation

Test a statistical implication of two purely probabilistic premises.
Use the joint law of three consecutive samples spaced by L ordinary
attempts, and the overlap of two L-step rows on pairs spaced by
four blocks. Couple walks from a pair having a common L-step
subdistribution. Try to bound the mass that loses this property in
one coupled transition by the two exceptional probabilities. Only
the individual marginal laws must remain stationary. Check the
bound exactly on finite noncommuting heat baths, a path and
disconnected examples. Record the consequence for possible
hypotheses under the manuscript's statistical collapse argument.
Separate L near T, a polynomial extension of the horizon and a
stretched-exponential extension, with an explicit cost at each.
Also test what ordinary one-root endpoint probabilities suffice
for the likelihood bound without involving any efficiently computed
test.
## Selective prediction on three ordinary snapshots

Ask how much weaker than full middle-snapshot indistinguishability
one can take the second premise alongside the unmarked time
comparison. Use a test that can abstain on a path or a permutation
of it. Quantify the required conditional accuracy and probability
of giving an answer separately. Test the quantum realization of a
nonnegative square, and isolate the precise class for which
classical B implies this selective guarantee. Check exact finite
laws and the zero-probability boundary. Keep the two auxiliary
experiments on the original sampler and classical samples.
## Hiding a position

Erase the two equal letters from the displayed input, retaining
the iid exterior in order, and withhold the gap. Recover a marked
comparison from a binary character of the insertion position
computed using wire symmetry. Test also the stronger conjecture
that the position of one fixed repeated name alone is enough.
Compare proposal sums under square slides. For a finite symbolic
check use a left boundary and words of length eight that reduce
to the empty word by adjacent cancellations, keeping all square
names. Work modulo a prime. Treat heat-bath averages at abstract
products as separate unknowns except for proved unique words.
A rank deficit only refutes sufficiency of this restricted system
over that field. Any positive certificate requires exact lifting
and accounting for the availability of spare names. Check the
boundary identity including all terms depending on the name
that changes.
The restricted calculation has produced a short integer certificate.
Verify it without rank computations, retaining all names of moved
squares. Use a seven-square arrangement with a root and two arms
of three steps. Check a second unique four-letter word having
two gates with the same controls. Test the conversion with
disjoint labels, the reverse orientations and the iid probability
argument. For an exact search experiment score the guessed gap
itself and never give its location as input. For binary prediction
also check the balanced parity of a gap-pair index multiplied by
a bit computed from the public exterior. Account for the event
of too few distinct gate targets and the loss for conditioning on
each pattern of names in the rest of the proof.
## Swapping two gates on six disjoint wires

Use only the hidden order of two adjacent disjoint positive
Toffolis in an iid context. Compare one extra ordinary proposal
at the two initial lists. Every window containing both swapped
letters has identical law. Supply six nearby mutually disjoint
letters as needed so that all but one of the remaining terms
can be handled using only disjoint swaps. Test the exceptional
window for two square names separately. Select the six helpers
by gathering isolated labels among a short sublist on the
longer side. Prove an exponentially small error and verify the
boundary and the conditioning cost when the public exterior is
reconstructed. For search, insert one fixed gate into a region
of gates avoiding its wires. Check the probability loss against
an ordinary random position and uniform choice of the region.
## Uniform interleavings consistent with all wire lists

For an iid initial word record the order of its gate occurrences
on each wire. Use the conditional uniform law on words with the
same record. Prove that fresh uniform resampling of that order
in a displayed stationary pair is equivalent to B via the fixed
disjoint swap. Supply the precise polynomial sampler and check
the external path coupling proof. Also partition into blocks,
retaining the record within each block. Seek a total variation
estimate for the original walk averaged over iid roots, a sharp
main term for the number of hidden order bits, and a bound on
the information about order still carried by the terminal.
Check repeated labels, incomparable neighbors, singleton blocks,
shifted partitions and noncommuting finite examples. Do not infer
uniformity among all words of a product from the conditional law.
## Smooth conditional min-entropy with only linear loss

Work within length-n blocks. Assign each event to the largest
dyadic interval in which its support is disjoint from all other
gates of that interval. Reveal the slot groups and their multisets,
with a size cutoff on small groups. Verify uniform independent
permutations conditional on this record. Bound entropy loss by the
mean depth of first isolation. For smooth min-entropy apply a
direct random-transposition entropy bound on the groups, paying
for intervening adjacent swaps under the unconditioned iid law.
Use the local mean estimate with revealed crossings and just one
spatial subdivision for the tail. Account for pair boundaries,
the terminal and public schedule, and test factorial ranking and
the complement information in a binary representation. Specify
which conclusions use the disjoint-swap proof.
## Clock and an edit of one wire record

Compare the order of two neighboring wire records given a remote
record. Starting from an original pair at time T, reinterleave
one end uniformly and apply one ordinary step. Release its two
wire records in random order together with the remote one.
Test whether this and the clock premise suffice for B. Work with
the whole word and no marked gates. Prove a relative entropy bound
for efficient scores stable along long continuations, including
events much rarer than inverse polynomial. Check both orientations
of Bayes reversal, the half hold and possible zero rows. Transfer
to wire fibers via their internal variance inequality. To remove
transition details from the public observation, decompose a
conditioned edge into polynomially many collapsed partial orders.
Sample among them to stretched precision by capped unbiased count
estimates and rejection. Check multiplicities when gates repeat,
including changes in the set of affected wires. No collapse of
complexity classes may be inferred from computational comparisons.
## Removing the unmarked clock premise

Use wire orders in two offset partitions of length n. Put
\(L=\lceil n^{11}\rceil\). Seek a sufficient three-record
direction condition over times \(T-L\) through \(T\), or at
the single time \(T-L\) if the remote word stays ordered.
Prove the corresponding necessary condition shifted to the
interval starting at T. Follow an efficient test backwards
from T as a martingale. Transfer its squared norm by averaging
the relative path bound, with terminal norm in the main term.
Check repeated centering, the reverse kernel, average over
locations without conditioning on a named representative,
and changes of time in the reference law. Enumerate small
conditional fibers with an exceptional block at a boundary.
Check the martingale norm inequality and contraction on
examples with zero probabilities. Preserve the distinction
between a short interval and a single exact time.
## A longer backward shift for lazy symmetric kernels

Bound finite differences by differentiating the continuous
semigroup in a complex sector and separating the discrete
factor explicitly via its generating function. Keep the
dimension loss at a square root of the logarithm in the time
scale. Test that the normalized shift reaches \(n^{10-\eta}\)
for any fixed \(0<\eta<1\). Apply the bound to the short
interval argument for block lengths \(n^{1-\eta}\), removing
the time margin when the remote list is fully ordered and
using a short range of public times otherwise. Verify the
complex scalar estimates, exact finite difference coefficients,
the near-zero spectrum, and both directions of the reductions.
## Both endpoints compressed at one exact lag

Keep the same wire order record of length \(n^{1-\alpha}\)
blocks on each word at the exact original lag. Assume only
computational stationarity after both words are reinterleaved,
or derive this from the three-record direction premise.
Work at one reference law. Choose a future extrapolation with
one dominant coefficient to preserve means while contracting
the reference norm. Apply the reverse-path estimates to sums
of actual squared norms over a shrinking band of times. Transfer
very small positive tests at the original reference to later
ones via the half hold and analytic interpolation. Check that
the early and late exponents allow both the Newton error and
coefficient growth. Verify the interpolation and summation
identities at small sizes, keeping all shifted path lengths and
both coordinate choices. The public game has no time interval.
## A fixed cut between two types of records

Use a periodic four-slot field that stores only a product
and a long block that stores per-wire orders. Apply the
one-time transfer criterion for the joint conditional law.
Ask only whether two fixed disjoint Toffolis straddling a
field boundary were swapped before drawing the representatives.
Withhold both true interleavings. Try to move every prescribed
four-letter edit onto a four-slot field by swaps on disjoint
supports. To avoid a density cost exponential in the block
length, fix the support component touching the two potential
edits in a short neighborhood, bound its upper tail by
connected subsets, and keep the order of the rest unchanged.
Check both ends, unfinished fields, support changes, reconstruction
of exterior data and intermediate comparison costs. Test the
routing and record calculations on finite words.
## Conditional uniform sampling for compact words by sparse inputs

Set a new explicit target for a sampler. For an n-wire positive
Toffoli word of prescribed length k, draw uniformly among all
length-k representatives of its product on all physical inputs.
Use a certificate based on the action on inputs of weights two
and three. Prove the tests force the multiset and the needed
precedences. Verify the qualifying event for iid \(k=o(n)\)
and the relationship to the incidence forest of supports.
Produce both an exact expected-polynomial sampler and a strict
polynomial sampler at arbitrary exponentially small variation.
Check all minimal widths, k zero, odd k, repeats, noncommutation
and the distinction from a global identity sampler. Enumerate
native products for small widths to compare with the complete
set of representatives, test the exact residual mixture, and
identify conservative rejections. Compare the resulting
conditional samplers to the B assumption for compressed fields.
## Beyond the first product certificate

Allow distinct gates to share two wires. Require any set of two,
three or four gate positions to use at least twice as many wires
as positions. Recover single and repeated control pairs from the
action on weight-two inputs, including the case in which a
second gate fires. Prove that a different word with the same
light images cannot insert an unused control, repeat a wrong
pair, use a different first target or reverse a dependency.
Handle third gates with a fresh target in the order tests.
Check every full product in named small alphabets including
alternative words violating the support condition. Seek an
iid success range beyond linear length. Distinguish the success
event of this new certificate from that of the earlier one.
## Exact global positive-Toffoli identity sampling

The target in this part is uniform on every ordered length-m
identity list over all positive Toffolis on n physical wires.
The rightmost gate acts first. Attempt a direct rejection
sampler for \(m\le c\sqrt n\) with an absolute constant.
Select a primary pair for every distinct control and classify
gates targeting a control wire as active. Compress residual
target names by recurrence. Prove that every identity has a
unique accepted encoding and bound total proposal cost with
an exponential verification charge in the number of active
controls. Test explicit identity counts including empty and
odd cases, reversible symbol conventions, equality of all
bit functions, and exact multiplicities of proposal encodings.
Assess whether the sampler extends beyond the first scale.
## Beyond the square-root range for global identities

Seek an absolute linear interval \(m\le c n\) for the exact global
positive-Toffoli identity law. Keep execution and all conventions
above. Decompose by connected components of the gate supports.
Classify the components on the most wires. Count their orders by
a weighted chord diagram recursion and a tree computation for
logarithmic lengths. Cover all remaining components by uniform
descriptions with bounded total weight at the assembly parameter.
Compare the assembly to genuine global identities by inserting
pairs and at most one fixed odd relation. Include the cost of
checking every input and of rare rejected components. Verify
the structural lemma, chord counts, maximum support, correctness
of integer proposal multiplicities and assembly counts on small
alphabets and explicitly named test trees. Track any changes of
regime and the distinction from a security result for B.
## Adaptive product records at both ends

For the original experiment of plan page one, group the slots
into quadruples and a leftover single gate. Build balanced trees
of consecutive quadruples with root lengths of order
\(n^{1-\alpha}\) for \(0<\alpha<1\). Retain the product of a node
when the support certificate succeeds, and split a failed node,
stopping always at a quadruple. Derive a single swap formulation
using just these products at both ends, with the original duration,
a uniform public cell cut and an exterior pruning independent of
the hidden bit. Check the deterministic record projection, failed
ancestors and conditioning, the transfer variance constant and
a stretched probability bound on the number of exceptions. Test
both invariance at cell products and exterior determinacy on small
alphabets including failed roots and a change of pruning.
## Coupling histories at one common endpoint

Compare B to honest marginal tests of two auxiliary valid histories
from a public stationary marked pair. Construct explicit length-T
tapes meeting exactly, with an ordinary exposed prefix and suffix
of combined length at most \(n^{10-\alpha}\). Check the cost of the
duration shift, conditional density of the whole tape, stationarity
and feasibility of reversed attempts. Then allow arbitrary tests
of complete histories. Derive a finite minimax formula, a condition
on collisions of two recognizable sets, a fallback using sampling
conditional on one endpoint, and an interpolation consequence for
two disjoint NP sets. Separate matching with a fixed input law from
matching with a computationally close law. Verify small walks,
rectangle counts, tied arms, endpoints without a witness in the
opposite arm, and constraints involving polynomial test budgets.
Distinguish an independent proof of B from conditional evidence.
## Free reduction and a single hidden pattern

Seek a decision formulation of B with no preliminary parallel
redraw, nested verifier or smaller walk. Erase adjacent equal
letters to obtain the unique reduced list in the free product
of involutions. Sample a uniform word at that list by conditional
tree counts. Show B equivalent to hiding a fresh full realization
at fixed reduced list. Normalize the rare nested subwords with
a short inverse description, and use invertible local edits on
the flattened interleavings. Bound the exact loss at the original
stretched precision even for a shorter word with a fixed identity
prefix inserted. Check free path counts, conditional uniformity,
all simple tile permutations and canonical gaps on small words,
along with exceptional gaps and the inverse maps.

For the unequal law prepend a direct word toggling one target
at a single hidden uniform pattern with two additional positive
guards. Try to prove that hiding equality on this distribution is
equivalent to B plus the small-margin worst-case SAT assumption,
without an extra hardness assumption for a generator. Isolate a
witness, pad all variables, shift every bit by a uniform mask
and compare acceptance using two independent trials. Check the
word path on unique and zero cases, the lack of sign cancellation
on multiple-survivor cases, exact pattern action and exponents.
Keep both circuit models and all sample conditioning explicit.
## Independent comparison at the same pair of physical permutations

Keep the semantic distribution of the single-pattern equality
problem, including the conditional first word and uniform pattern.
Replace the actual source for the ordinary terminal walk by a word
for a shifted Boolean verifier with zero or one witness. Derive
security directly from the ordinary quantitative hard-core bit
of an injective function. Separately use a worst-case SAT circuit
lower bound and a common distribution of unique verifiers, naming
the sampling limitation. Permit public disclosure of every piece
of the construction that can be simulated from the hard-core
instance. Identify which two substitutions would restore the
actual syntax and prove their equivalence to the missing security
condition where valid. Check all tiny masks, guard assignments,
zero and unique witnesses, and exact prediction-to-search formulas.
## A transformed key with a precomputed inverse circuit

Construct an output-permutable key on the full physical domain
for the whole family of pattern changes by extending an ordinary
point swap on a shorter register. Include a fresh independent strong
PRP if strong base-oracle security is desired. In both forward and
inverse evaluators implement a common reversible factor, with its
forward list visible and an ordinary walk used for its inverse list.
Compare an inverse written using the orientation visible in the
transformed key with a fixed inverse prepared once at key generation
using the original orientation. Check exact correctness including
dirty spectators, chosen pattern, the one-key guarantee and the
necessary and sufficient premises. Do not equate this switch with
an arbitrary Toffoli family, unrestricted key reuse, or the native
walk assumption by itself. Verify finite orientation identities,
the support count, a restoration of the single-square test, and
hidden balanced correlations under skewed orientation distributions.
## Time regularity via two relative entropies

For a fixed event on both endpoints, tilt an ordinary path by
its acceptance probability. Compare the entropy of this law
with the forward walk and the same law read backward, retaining
the initial point as a parameter. Test a relative finite difference
bound for all finite symmetric lazy kernels. Check the edge
inequality, entropy chain rules, absorbing states, tiny positive
probabilities and endpoint functions depending on both words.
Use the result to extend the unconditional suffix estimate in
the scale comparison and to quantify the earlier lag range given
the unmarked time premise. No independent proof of that premise
is presumed.
## Follow-up to the overlap criterion

Use the last L reverse costs in the new event inequality. Given
a stretched-exponential tail for the midpoint likelihood ratio at
two blocks with polynomial threshold C, try to transfer high overlap
from two blocks to four by data processing and relative time
continuity. If this succeeds at long polynomial L, apply the
overlap coupling to obtain statistical hiding at a polynomial
horizon. Keep the L dependence explicit and test the short-cycle
exception, including lag one. Check small kernels for the marginal
triple, the retained entropy cost, the two-lag overlap inequality
and the transfer estimate. Assess the meaning for an independent
computational proof of B.
## Is the polynomial threshold essential?

Construct a family of projections on iid ternary words in which
adjacent two-letter redraws preserve the first nonzero label of
the block. Only a separate last-symbol redraw can change the
first nonzero label of the whole word. Check that long runs
give a likelihood ratio bounded by a slightly superpolynomial
C yet no polynomial duration has stretched statistical hiding.
Prove the comparison in this general local model only. The
symbols are not a reversible group presentation. Verify row sums,
symmetry, classes, path counts, Dirichlet energies and the
rare-event contribution by finite enumeration.
## Selective confidence without assuming clock security

At a block duration b use three consecutive stationary snapshots
and conceal whether the first two have been exchanged. Compare
one response event in both directions. Center a terminal score
at its two-block conditional mean, then compare it with twice
its one-block conditional expectation. Assess the exact ratios
of two nonnegative squared scores and use overlap of martingale
increments to amplify to a full marked comparison. Distinguish
the original fixed T and the existence of some polynomial lag,
the quantum test and the restricted measurement for classical
test means. Try shared-label parallel repetition to turn a fixed
confidence threshold into a near-certainty threshold. Check
rational constants, ties, equal roots and schedules, rates and
the boundary from a nearly trivial score.
## A common answer for two possible prefixes

Use two independent stationary prefixes of length 2b starting
at the same public iid root. Ask for one answer Y before the
verifier privately chooses a prefix. Compare the optimum acceptance
with the ordinary independent b-step continuation of one prefix.
First permit any answer and an unbounded strategy depending on
the verifier. Then require honest prefixes, a single efficient
universal prover and two valid b-step paths to its answer up to
rare explicit failure. Prove a one-sided reduction using a
randomized classical payoff before martingale amplification.
Derive a converse at a polynomial duration by compressing both
prefix paths via actual null attempts and proving uniform room
for a fresh continuation. Compare to a version with three
prefixes at equal durations. Check payoff normalization, finite
optimization, the recurrence and the disjoint-window assertion.
Record which histories may be revealed.
## Statistical common answers under partial observation

Try an unconditional theorem at b=M² using complete honest
prefixes and history-dependent terminal observations. Use
fixed-size classes of gates as colors, each query revealing
one color. Require that all consistent pairs of answer transcripts
have iid probability at least a stated inverse polynomial.
Try to include adaptive binary decision trees of logarithmic
depth. Obtain relative concentration of each atom at exact
polynomial lag from almost every stationary root using a bound
on entropy for a rare class of roots, random interleavings of
wire-disjoint components, and a count of the exceptional
marked components. Construct an efficient common terminal via
a signed combination of three distributions, checking sampling
without exact counting. Verify all small interleavings, small
history-dependent observations, cancellations, variance
comparisons, and the allowed exponents.
## Exact repeated-gate observations

Test conditional concentration of the probability of a given
named adjacent square at a given location in the full terminal
word. Compare the square-root of the density at different
locations by sliding the repeat and compare different names via
one compulsory redraw. Count costs on stationary edges in a
short interval. Combine with the unlabelled fixed-time estimate.
Examine common answers when each verifier chooses a position
privately and gets either the exact repeated gate or a symbol
for inequality. Test small path and energy identities, exposure
of the full selected prefix and realization of the signs on
overlapping adjacent pairs. Record the larger block lag if the
bound falls short of M².
## Security consequences at ordinary negligible error

Investigate the single hidden first letter test A in the separate
mask construction. Determine whether the constant action can be
iterated for one exposed key, and whether Note 115 on unrestricted
gates transfers to positive Toffolis on the subset of strings they
can move. Prove an explicit comparison if possible. Test all inputs
on small widths for the positive translations, sparse corrections
and orientation flips. Check the precise size and correctness
conditions of Note 33 and whether the compiler only needs ordinary
negligible error for this conclusion. Keep these questions separate
from an independent sufficient condition for the full-exposure B.
## Optimal spectral order for the permutation action

Strengthen the comparison to Θ(1/n²) by translating the action
on a random guarded subcube using a uniform commuting group of
controlled additions. Test simultaneous coverage of every triple
of active states, a constant decomposition into layers of disjoint
cycles, and the negative spectral edge for nonlazy steps. Check
whether the same proof works with any fixed number of positive
controls at least two. This tests bounded oracle observations of
the original mask length, with the original full-list security
problem kept separate. Test exact finite predicates by enumeration.
## Predict one gate from product records

Restrict each endpoint to products of fields of length three or
four. Keep exactly three fields of length three and move these
past the others, one at a time. Try predicting only whether the
initial letter in a four-field touching a three-field equals
T(1,2 → 3), with its true conditional prior subtracted. No
supplementary information about the initial orders or tilted
draws. Check whether the resulting calibration bound implies
the full marked assumption B via the product proof, allowing
short fields, and transport any missing boundary redraw by
commuting an isolated neighboring gate. Test the moving-cut
identity with unequal fiber sizes, the cover of all starts and
the boundary transport including its reversal on all choices
in a small toy. Distinguish the fixed four-field grid question
from the moving grid.
## Forecasts with long wire records

Start with the fixed wire-trace partition of records.pdf on both
words. Reach a layout containing any desired four-slot product
field by moving one gate at a time through adjacent cuts. Test
whether calibration just for one gate, conditional on one edge
of a field, identifies every required distribution on the path.
Check conditional extension counts with repeated names,
overlapping and disjoint gates, and all boundary cases for
the layout generator.
## Exact gate guessing

Convert the single-gate calibration test to guessing the actual
private gate, uniform on all feasible names, against the baseline
one over their number. Keep both records visible, with no supplied
candidates. Also test a balanced yes/no prediction using conditional
selection without changing the order probabilities in generation.
Verify prior lower bounds, factors of two and exact conditional
search identities on finite examples with unequal weights.
## Time transfer at linear block size

Try a short initial series of centered signed averages in the
stationary reference law. Keep the actual mean square bounded
by summing the norm of the centering terms at the reference and
using the relative time estimate on squares. Once the reference
square is exponentially small, propagate it backwards over a
larger time margin and use only ordinary stochastic powers in
the true-law contractions. Check interpolation constants, the
two time scales, and the algebra for an exactly computable lazy
symmetric chain. Goal: attain length n wire records at exactly T,
or better if the accuracy exponent is large enough.
## Removing the interleaving cuts

Try to prove rapid relaxation of swaps inside a typical full wire
record and transfer at the original time. First study the graph
joining each event to its first later and last earlier contact.
Use an adaptive coloring argument to control all graph cuts. Then
transfer adjacent derivatives along those contacts with only
quadratic loss. Check the three-slot identities and transport
formulas on small dependency graphs. Finally separate the two
accuracy parameters needed for the reference and the actual law,
since the latter includes unbounded square-root densities.
Check the full proof including exceptional words, without
asserting any unconditional indistinguishability.
## Closeout

The user requested conclusion and push at 17:52 UTC on 23 December,
superseding the extended budget. Close with the whole-record proof,
the current open security gap, and verification of the delivered files.
