# Distance, proof search and decisions

Start 22 December 2026 12:54 UTC at 2fd03c2d382715024983f6dbe1bc3a86f889259d.
The user's new two-hour research brief is separate from the historical
heat-bath run in GOAL_SPEC. The pre-existing manuscript and research
directories remain in place. This is a proof investigation, not a sampler
change or a test of a deployed cryptosystem.

## Model and scope

Positive Toffoli gates with unordered controls and distinct wires act on
all bit strings, rightmost gate first. For even n at least 26 use
M = 2 n^4 + 5, T = M^3. Begin with independent uniform letters. Each
attempt holds with probability 1/2, else redraws a uniform nonwrapping
window of length four uniformly at its current product, including self.
Release both full endpoint lists after T attempts. Search requests *any*
legal path of at most T edits. B additionally shows an independent uniform
window and compares the presence of a forced initial redraw at that window.
Nonuniform classical circuits with polynomial size in n, and advice fixed
before the challenge. Other distributions and rates require explicit labels.

## Proof objectives and checks

1. Strengthen existence of connected identity prefixes remaining more
   than 4T apart after every common suffix. Track all-length versus
   infinitely-often claims, resources and auxiliary premises.
2. Seek a sufficient hypothesis for hardness of ordinary path search with
   no B in the premises. Check whether sampling starts, lag, public data
   and probability of success match. Distinguish inversion and proof search.
3. Examine transfer from search to decision for two full endpoints.
   Track new observations, sample sizes, promise gaps and changes to
   the verifier. Isolate a missing lemma if a transfer remains open.
4. Check reductions on finite exact examples, including small widths,
   holds, exceptional sizes and probability normalization. A finite check
   can refute an identity, never prove an asymptotic hardness claim.

Risk factors include confusing long distances with hard search on short
instances, counting one honest tape instead of all certificates, rare
events overwhelming quantitative claims and auxiliary hardness that
already entails B. Record unsuccessful routes and conditional status.
No random seeds are needed for deterministic controls.

## First proof target after reading the previous reductions

Use Boolean constraints of bounded arity and fresh, acyclic binary gate
definitions. Try to compile short, locally checked refutations to four-gate
paths using a polynomial clean-work condition in the *function*, while
checking the identities on all states. Instantiate a disjoint pair using
one fixed-weight binary dual LPN hypothesis. Check whether a planted
inconsistent system can have short explicit refutations and the other
system can have a planted low-weight error. For the distance version
multiply both by an independent hard contradiction. Explicitly compare
the resulting true branch with the law of the unmodified stationary walk.
The aim is a security reduction only, without any decoding algorithms.

Finite checks will cover the local constraint rules, small gate identities,
small instances of the joint sampling laws and black-box probability
losses. Exact commands, ranges, seed policy and files will be recorded
in the report.

## Further proof target

If ordinary pair search is hard, use a generator derived from that
one-way function to ask what decision guarantee is unconditional at
the level of a changed sampler. Test a dichotomy according to the
frequency of small proofs of nonmembership in the generator's range.
An arbitrary helping suffix can be taken to its inverse at polynomial
padding cost. Keep existence, samplability and efficient production of
a particular proof distinct. No change to a paper or earlier experiment.
## Additional native decision target

Separate provers with polynomially checked paths from Boolean recognizers
that can never accept a negative. Then relax the latter condition to
soundness averaged over a pair of legal variants of the first word.
Try to decompose any resulting score into an ordinary recognizer and
a signed local prediction. Retain the exact ordinary endpoint law,
including its original lag. Check which implications require a
negative distribution from outside the walk. Compare the worst-case
bounded-path promise with the canonical pair for the local proof rules
and quantify the costs of a finite worst-to-average argument.
## Amplification target

Investigate an auxiliary kernel L with a known polynomial comparison of
Dirichlet forms to the native K. Try to extrapolate verification success
on K^T from positive simulations containing at least one hidden occurrence
of L. Randomize the time of insertion in each block. Test whether a bound
on the operator norm of the entrywise absolute error survives products
without an exponential state-count factor. Check noncommuting examples,
short path budgets and the cost of signed coefficients. Keep distinct the
one-sided event needed for search and a general decision test.
## Robustness and boundary checks

The comparison now uses positive common mass and one auxiliary occurrence.
Test exact small noncommuting kernels, pointwise domination, residual powers,
bounded support, projection products, rank involutions and the deletion
argument for adversarial paths. Check the plausibility of low layer
counts by classifying four-letter products modulo cancellation of equal
pairs and adjacent commuting gates. Enumerate equality patterns of wire
incidences, including initial and final words on different wire names.
Check thresholds against density and the number of allowed exclusions.
No inference about the original long-time hardness from a finite example.
## Connecting the signed comparison to B

For an antisymmetric test on two versions of the first word, applying
the involution reverses its sign. Test whether the alternating expansion
can therefore be sampled as a single distribution, with no count or
subset exposed. Replace the first inserted auxiliary pair by a negative
one. Track the cost of normalization and show which extra assumptions
are needed for a false-only orientation experiment to address B. Check
the identity on noncommuting finite matrices, including fixed points,
and distinguish the necessary accuracy from a trivial diluted gap.
## Public-key alternative for the planted branch

Test a security composition using one-bit public-key encryption as a
black box. The proof obligation is to derive disjoint openings by
short local deductions from the sampler's private correctness data.
Use exact correctness for all public opening coins, with negligible
changes to an ideal key distribution explicitly charged. Keep uniform
published security, nonuniform assumptions and precision separate.
Only the private correctness argument and new Toffoli security
implication are in scope.
## Exact embedding by rearranging the update order

Test whether a short process on a subinterval can be realized as the first
part of the genuine T attempts by examining their window locations from
the end. Keep every attempt touching the current interval. Enlarge it by
three slots per exposed side at each boundary hit. Check the conditional
law of the omitted attempts and whether counts alone suffice to reproduce
it. Verify consequences for search, two-sided decision with an explicit
sampler, and the marked local comparison. Check fixed-time truncation and
ensure padding in the auxiliary task is explicit. Enumerate small schedules
including holds, both edges, ties and overlapping windows. No inference
of local hardness from the embedding.
## Implementing the overlap as an efficient negative sampler

Try to replace the existential adjusted negative law by a rejection
sampler. Check whether efficient flags selecting the same subprobability
of a single block suffice. The distinguished flag can use the challenge
endpoints and public simulation coins only. Earlier ordinary blocks
can be generated backwards from the first challenge word. Verify
normalization, path budgets, the cost of default and the exact missing
estimate. No efficient likelihood-ratio calculation is presumed.
## Converse for the unchanged equivalence experiment

Ask whether any two efficiently sampled ensembles with inverse-polynomial
statistical separation and stretched-exponential computational closeness
suffice with B for the paper's original smaller-walk equivalence law.
Try to derive an auxiliary pair of almost opposite 3-CNF truth values
using independent repetitions and random affine tests of preimage sets.
The reduction must use only polynomial overhead in size, even for
stretched-exponential accuracy. Use the auxiliary comparison only in
the proof at the smaller width. Check whether the paper's sampler
then gives the converse as well. Test the counting and moment bounds
on finite probability spaces. Do not equate ordinary negligible security
with the quantitative assumption.
## Strengthen the joint-law counterexample

Test whether both one-word marginals can remain exactly unchanged
while a polynomial statistic distinguishes with exponentially small
error. Use a linear number of separate inversion parities. The first
word must already be fixed before the terminal simulation. Only
terminal redraws with no subsequent interference may be changed.
Verify the finite probability symmetry including the rare defaults.
This tests the scope of a distribution-free inference and leaves
the prescribed decision law alone.
## Amplifying failure on independent spatial intervals

Replace the single backwards scan by a fixed number of the first
local requests in each of many disjoint blocks. Use a protected interior
to ensure every selected operation commutes past all earlier omitted
ones. Check the precise public side information needed to reconstruct
the omitted schedule. Prove a finite bound on full success using the
set of local challenges seldom solved after random embedding. Check
that an extracted path may use arbitrary ambient slots and that a
local proof of Boolean disagreement being impossible follows. Test
small histories and enumerate success events, including failure
concentrated in a small set of roots.
## Removing the public schedule from the amplified assumption

Combine the independent-coordinate success estimate with the hidden
insertion lemma. Use a tensor product of independent ordinary walks
on shorter slot intervals. Verify the quadratic bound for its
possibly overlapping wire sets and preserve the original search
budget using the nonhold tail. Test whether a single average overlap
with short planted words suffices. For length below the point where
adjacent pairs are abundant, extract gates repeated across a run of
commuting letters. Check tensor bounds and the extraction rule on
finite kernels and explicit words.
## Quantitative overlap and its limits

Compare the product of shorter ordinary pairs to a single uniformly
placed planted coordinate. Check the first common coordinate bound
pointwise, including zero support and full overlap. Track explicitly
whether preserving the computational advantage in the resulting
one-sided bound also buys a single indistinguishable law at the same
precision. Quantify the permissible walk times, the generator support
restriction and a positive overlap benchmark with bounded density.
## Robust connection as a substitute for constructing a coupling

For the ordinary and planted laws with a common public root, replace
a simultaneous matching by one surviving path after arbitrary
small deletions. Bound the deleted word mass with heat-kernel entropy,
and bound endpoint deletions by a randomized threshold. Check both
directions of the resulting comparison on finite examples. Track
whether a vanishing relative increase in time suffices.
## Distance needed in the implication from B

Estimate the distance of an ordinary endpoint from any fixed start by
a Chebyshev expansion of the lazy kernel. Check whether a positive
fraction of suffixes with separation above twice that radius supplies
the quantitative sampler pair. Remove arbitrary left and right
padding at additive cost by making each context and its inverse from
fixed pairs, then replaying the whole given path in place. Check the
cost, the condition on prefix length and the distinction between
existence of a shorter path and actually finding it.
