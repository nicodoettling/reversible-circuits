# Public circuits with balanced images

Research interval begins at 10:38:21 UTC on 25 December 2026. Base commit `33810ef56aab5bf147e8f9d96dc4f1376206af8e`. This is a separate investigation requested for Assumption B. The historical explicit-transposition mixing goal is separate. All claims in this directory are for review.

## Target

The object is the sampler-defined stationary full-list comparison of Section 53. Positive Toffoli gates have a target and two distinct unordered controls on distinct wires. Products act rightmost first. At even n at least 26 use M=2n^4+5 iid uniform gates and a uniform independent location I in the M−3 nonwrapping windows of four gates. A redraw is uniform among four-gate lists with the old product including self. Compare T=M^3 attempts of the kernel holding with probability 1/2 and otherwise redrawing at a new independent uniform location with the same continuation after a compulsory redraw at I. Both lists and I are public. Use the fixed binary implementation and sign in the previous permutation note. The goal is the full-description promise with the original constant sign bias. The solver is a nonuniform classical randomized circuit of polynomial size in n. Keep a single positive stretched exponent across all budgets. Separate all changes in bias, access, size, quantifiers or implementation.

## Questions

1. Can one give a combinatorial specification of hard candidates independent of computing the sampler's output? Determine how much cancellation between the two labels an exactly balanced half-image must contain.
2. Seek a sufficient hardness statement for a natural subfamily with the full description public. Distinguish reductions from additional hypotheses, and avoid using B or its compiler to justify B. Check what remains even with separate generic cryptographic primitives.
3. Verify arithmetic, small promise tables and limiting cases by deterministic enumeration where useful. No sampler changes or empirical security claims. A counterexample rejects the corresponding identity. A pass establishes only the finite calculation.
4. Save scripts, exact commands, raw JSONL records, a proof note, dependencies, limitations and a verdict. Preserve the manuscript and all prior work.

## Explicit targets for the first two arguments

* Fix a balanced image shared by all NO circuits. Try to lift indistinguishability of one raw sample to a lower bound for full circuit descriptions via an independent permutation-versus-small-image premise. Check the three XOR updates on all small inputs, the boundary reindexing at a sparse set of images, and extraction of an additional bit from exact pairs.
* Use a separate worst-case membership problem with two equal classes and a public bijective sampler for the class of any point. Seek a direct reduction requiring neither an oracle nor prior obfuscation. Verify both promises pointwise and include the off-promise cases in the averaging calculation.
* For a benchmark with two genuine projections on a uniform state, use a rare flag enabling a full redraw. Test the hidden-class counts, conditioning on compulsory moves and the rank grouping for rare schedules. This is a new benchmark only. No such flag or sampler is assumed for the physical Toffoli system.

## Real tape counts

In the actual binary Toffoli sampler, seek polynomial-time permutations of the random tapes matching identical records on at least their first half. Test small labeled decks and actual four-gate product classes including self. Use a short prefix with a small connected interval around the mark. Distinguish the volume of a matched prefix from hiding a preimage bit. Check whether exact equality at the final time is weaker than equality at the prefix when the remaining suffix uses fresh ordinary ranks.

## A second experiment with the same positive Toffolis

Seek a comparison that keeps the original X, mark and first redraw and uses exactly T legal four-slot attempts. Permit dependence across attempts in at most the first 8(M−3) places. Require the exact single-transition law after averaging an iid start in the ideal model, conditional on the public mark and label. For the finite-tape version require integer sign balance even on the remainder strings. Prove which independence claims are changed and exhibit the remaining transfer problem. Verify the elementary schedule and conditional distribution identities on small alphabets.

## Sparsity and independently chosen locations

Reduce the size of the correlated intervention. Compare a phase interval of k adjacent disjoint four-gate windows with the unmodified schedule. In one version preserve the exact stationary pair at each time. In a separate version require all hold and location fields iid and count the exceptional ranks. Check the first two sweeps against small schedules, exact occupancy recurrences, the binary exceptional row budget and finite density costs. A coupling of nearby tapes does not establish a bound on the final distinguishing gap.

## Beyond one fixed half-image

Consider the whole family of allowed doubles, with an arbitrary implementation for each. Compare public-code hardness with predicting the image membership of one uniform string when given a guaranteed NO description. Require one predictor across all descriptions at a fixed size. Try to sample one boundary of the small-image hybrid uniformly in polynomial time. Use an independent distribution of regular length-preserving lossy maps for this purpose and check whether it can also supply the private trees. Check the averaging identities with repeated inputs, different images and a code-dependent test. Avoid assuming a minimax argument preserves the size of randomized circuits at stretched precision.


## Isolating dependence at the insertion

Target the same legal attempts, iid start, uniform independent mark, T ordinary steps and terminal-only output. First make the reference insertion lazy with probability 1/8 independent of everything, which multiplies the true gap by exactly 1/8. Permit the insertion to share randomness with the continuation while preserving both the initial transition law and the whole ordinary trajectory law, conditional on the mark. Test whether full public-code hardness and a statistical signal at the unaugmented terminal can coexist. Require exact tape balance including arithmetic remainders. Check the early event, the delayed final ranks, the parity encoding from the terminal alone and all four preimage classes of two-bit permutations on a finite model. This changes the law at the join and cannot be substituted into the Boolean compiler.


## Complementary enumerations for the actual walk

Use the original unbiased tape inputs and sign rule. Test a public triple of injective enumerations of sets of size half the ambient space. Two partition the ambient space and the third repeats one of those two ranges, with an independent indexing. Only the first range must be balanced. Seek a direct reduction preserving both promises, explicit unique witnesses on both sides, a reverse at fixed and varying partitions, and a model with a common public oracle under a strong size version of the single-raw-sample criterion. Keep the distinction between ordinary circuits and the common oracle. Check all tiny triples, both orientations and the implications of sampling one point. 


## Encoding an aggregate balance

On the original binary tape map, reserve unused polynomial padding as in the definition. Seek a construction from an ordinary sampler of a bit B and an exactly uniform physical tape U, where B has unbiased signs conditional on each record in its zero branch. Permit extra garbage indexed by a forward permutation and test hiding with the garbage omitted. Require publication of a complete code using every bit, preserve integer counts and show what computing the conditional bit bias from U would imply. Test all small permutations, both input labels, hidden masks and an explicit example where each individual summand fails.


## Checking the promise versus solving the promised decision

Use only the original Markov law and the original modulo tape realization. Classify exact verification of the signed image counts when the map is already known two-to-one. Seek unconditional reductions that retain separate balance at either endpoint and the correct projected tape marginals. Test whether a uniform constant amount of trajectory mass can carry an arbitrary signed counting gap. Check a normalized distributional version with explicit conditional sampling and spell out why none of these verification reductions establishes hardness of valid YES versus valid NO.


## A worst-case search problem with two moves

Consider a directed, edge-colored graph obtained by renaming the binary strings. Its two moves flip the first coordinate and rotate all coordinates. Supply a named origin and both forward moves as circuits. The target is to find any short path to a named vertex. Seek a direct worst-case search reduction with a matching identity for the original signed image, a nontrivial independent lower bound in the generic classical query model, and a necessary rank condition for balance certificates made from few translations. Check all tiny presentations, arbitrary masks and the exact reduction including when the origin is fixed by rotation.


## Connecting the two table results

Keep the original tape as the vertex name. Investigate random renamings constrained to send the zero-coordinate half onto one particular balanced image. Allow both public moves at the current width and adaptive use of all raw names. Test whether strong history-score hardness gives a matching lower bound and whether the rank requirement can be met by an explicit construction. Preserve the difference between one width and an unrestricted oracle across all widths.


## Permutable permutations and a reduction over public descriptions

Consider the restricted Disjoint Images promise for one fixed pair of complementary enumerations. Allow a change of order connected to the identity through succinct forward permutations with an exponentially long sequence of neighboring swaps. Try to randomize worst-case codes by composing a fresh output-permutable PRP and releasing the composition. Compare to the experiment releasing just a reference enumeration on the same random indexing procedure. Include the case of two opposite reindexings on an unused bit. Distinguish exact correctness needed in the easy direction from code security needed for the converse. Check the cited definitions in the July 2025 source and small instances of the order decompositions.


## Removing the spare branch

Test a specific way to turn a permutation on twice as many inputs into one exact permutation on the desired inputs. Require output covariance under a reordering on the first half paired with its inverse on the second. Allow oracle calls to both directions of the permutation. Check whether a membership-only selector can enumerate a balanced subset, whether the same reasoning survives the additional inverse interface and what quantitative loss approximate equivariance permits. This examines a conversion, not the security of any published permutation scheme.


## Randomizing arbitrary orders without dropping any inputs

Fix the enclosing balanced partition, keep actual full-list B. For an unrestricted enumerator G, consider G composed with fresh reversible three-step indexing, a length-preserving auxiliary circuit A and, in a second proof, a fresh output-permutable PRP. On a small image of A a boundary can be replaced by an exact uniform sample of the same range. Compare two independent sufficient premises. One gives sampled high permutations, the other only worst-case hardness with a decomposition promise on the high side. Track the compression threshold and equal-function errors, and test the boundary law with arbitrary orderings, unequal fibers and a common inner permutation.


## Further loss thresholds

For arbitrary order, test a sequence of reversible one-bit updates initialized by a random invertible affine map. Check the collision bound at the successive addresses exactly on small cubes. For an order with small circuits in both directions, seek a proof with a single lost bit using the components of a partial permutation. Check that the component switch is an involution on function tables including the unobserved values, that every retained hybrid is implementable with a fixed polynomial layout, that the necessary side information occurs only inside the proof and that low probability conditioning is avoided.

## Coupling two displaced gates and compressing the residual decision

Keep the exact original finite sampler. Track two positions of the initial marked gates until a redraw covers both, using the same positional permutation at a touch of one position. Verify the stopped distance estimate at the two word boundaries and the coupling conditional on the independent position choices. Examine nonqualifying windows and absolute rank residues separately. Use the resulting matching predicate to seek an indexable fixed prefix containing all unmatched tapes. Test the public reduction on every small residual permutation and double, measuring whether the complete signed balance condition, the full words and the original time are preserved. Distinguish the conditional residual gap from a lower bound for full descriptions.

## A correlation of vanishing total mass

For the p=1/8 reference insertion of the earlier join experiment, test whether the trajectory marginal and initial transition marginal can both be retained when the joint law changes by only O(n^(-1/2)) in total variation. Use the two-position matching with symmetric pair-dependent activations and an extra independent estimate of failure. Track which equalities require ideal ranks, which are pointwise on the actual binary strings and which statements still require a nonstandard join. Check detailed balance on small latent permutation tables.

## Full descriptions against restricted circuit classes

On the exact original count condition use one distinguished bit routed through publicly specified layers of wire permutations. Send the designated bit to the selected output if its final wire is in the first half, and otherwise lose it. Use the actual successful tape matching as an invertible output encoding. Seek unconditional worst-case to average-case results for the full program descriptions with the product distribution on all layers, exact complexity classes for bounded and growing widths, and a quantitative bound for constant-depth AND/OR/NOT tests. Check the masks, small group compositions and the directed-forest reduction. These are restricted complexity tests. Ordinary efficient computation of a routing product is allowed in the original problem.

## Hidden coordinates and iid layers

Keep the exact physical sign and the original walk. Extend the public routing comparison to layers indexed by independent uniform names in a space with public addition and a fixed linear transformation. Require the zero half to be balanced. Seek a worst-case unique search formulation with exact uniform randomization on the entire printed code, and test compatibility of this public algebra with the current-width table criterion. Address adaptive comparisons of formal expressions with arbitrarily many roots by conditioning on the last new root in the difference. Enumerate small field embeddings, masks and finite collision events.

## How many directions can balance simultaneously?

Keep one fixed naming of the actual tapes, vary a linear functional and a choice of its zero coset. Quantify the number of eligible choices by the signed mass at the physical records. Check exact and approximate balance and the zero-gap degeneracy. Distinguish an independent choice of a random linear predicate from the specific correlated choice needed for the search reduction.

## Uniform deterministic packing

Remove the good-offset advice by enumerating a polynomial list of overlapping failure events with controlled total size. At a fixed potential failure use positional permutations on qualifying classes, relative cyclic shifts on other classes, and a stopped two-position table to rank the schedule. Place the affected words before the failure using the inverse of the auxiliary bijective updates. Test finite versions of the rank changes, history counts, and the reversible exchange with an independently indexable guaranteed-match set. Track arithmetic tails and keep all fields after the prefix unchanged.

## Two permutations at exact mixing time

Remove the vector space presentation from the public interface. For a fair choice between two permutations on s-bit names, impose exact mixing in s steps and rank two at time s−1. Determine whether recovering a single path from public start and terminal is a sufficient worst-case problem, with uniform random endpoints and no obfuscation. Check the necessity of the rank condition for the two fixed supports and test last-step recovery with small nonlinear renamings.
