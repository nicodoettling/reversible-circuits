# Static agreement as a sufficient assumption for B

The user requests a four-hour research run beginning 26 December 2026 at 13:00 UTC. Base commit 33810ef56aab5bf147e8f9d96dc4f1376206af8e. Work here concerns the later cryptographic question in the project map, separate from the historical transposition mixing goal. The three untracked 25 December experiment directories already existed. No manuscript edit or push is requested.

## Exact target

Original B on even n ≥ 26, M = 2 n⁴ + 5, T = M³. The initial word consists of iid uniform positive Toffolis with unordered controls and a third distinct target. Products act rightmost first on all states. A fresh attempt holds with probability 1/2, otherwise chooses a uniform nonwrapping window of length four and redraws uniformly among all ordered four-letter words with the same product, including self. Compare the joint law of both full words and a uniform independent mark after T such attempts to the law with one extra compulsory initial redraw at the mark. Classical nonuniform polynomial size, a common stretched exponent, all sufficiently large even widths.

## Proof objectives

1. Check the direction of every implication and isolate any missing distributional promise. Seek an established source, without assuming the desired hidden label.
2. Develop an alternative sufficient hypothesis about a single static word, recognition of sets, disjoint edges crossing cuts and noninteractive agreement. Track the profile needed by T, and distinguish unbounded tests from small circuits.
3. Prove what is possible about the new condition independently, including its scope in simplified models. Examine whether further arguments can remove any auxiliary premise. Place all conditions adjacent to their claims.
4. Only constructive security reductions and mathematical correctness checks are in scope. Use finite calculations to verify identities and certifiable finite graph bounds, with no inference about asymptotic security.

## Planned checks

- Deterministic finite graph checks of the static-to-dynamic inequalities, layer partitions and reconstruction of word products. Include tiny boundary lengths and nontrivial components. No new transposition sampler is being implemented.
- For a reproducible finite study, classify the support of the same-product four-letter relation and use the exact finite structure to assess how the compression and agreement test depend on it. Prefer symmetry reduction, explicit counts, independent replay and certified lower bounds to Monte Carlo. Add explicit parameters to the record as checks are designed.
- Possible failure modes include a wrong implication direction, counting rare classes uniformly, a reference experiment that depends on a secret bit, use of variable-time or uniform-component sampling inside a circuit, loss exponential in word length, exchange of code with oracle access, and a circular independent premise.
- Use Python 3.14.4 standard library with deterministic inputs and, for larger exhaustive finite checks if needed, g++ 15.2.0. No random seeds for deterministic enumeration. Keep small raw results, commands, limitations and a claim ledger with the report.

## One shared middle factor

Use independent positive gates A,A' and an independent product B of three gates. Two views (AB,A') and (A,BA') have common product AB A'. Conditional on a fixed product, they amount to the endpoints of a finite bipartite graph whose integer multiplicities are the numbers of ordered middle triples. To prove a bound uniform in physical width, exhaust all equality patterns of at most five gates up to wire names. For a fixed output product, the number of used but inessential wires controls multiplicity. Check whether at most three such wires occur for nonidentity, nonletter products of five, at most three for nonidentity products of four, and tabulate all exceptions separately. This enumeration tests a precise auxiliary lemma. Count labelled words independently after restoring labels. Use exact binary truth polynomials. Validate the symbolic masks independently by direct execution on all assignments at small widths. The quantity of interest is the lower bound on disagreement, with no simulation of an adversary.


## Refining the one-factor bound

Try to replace the factor n in the energy estimate by a constant. For every four-gate product with an inessential wire that is neither identity nor representable by two gates, record its type after deleting inessential arguments. For each resulting exceptional type Q and all possible overlaps of a last letter c, examine P = Qc and the reversed products, with permutations of wire names identifying equivalent cases. Use the actual incidence graph restricted to the essential wires of P plus at most one exterior wire. Test whether any essential vertices that gain neighbors linearly with width are separated by a bounded set of edges in a single component. Such a split would show the n loss may be necessary. Check cases with a triple representation separately. Also check the identity edge orbits. All tests are deterministic.


## Two shared factors

The first length with a truly shared boundary has r=2, M=9. Classify the static bipartite graph at widths 3 and 4 and its components. The base dimensions are 3^9 and 12^9 literal words. Compress by permuting all physical wire names simultaneously, correct for stabilizers, and include every product with its actual weight. Check against an independent uncompressed calculation at width 3 and exact totals and selected products at width 4. For fixed product P the pair of left labels (D1,A3) determines D2. The corresponding right keys are (A1,E2), with E1 determined. A weighted edge represents the actual number of middle triples with that pair, summed over possible A2. Derive a certified lower estimate for agreement by finite spectral or path bounds where feasible. Report any heuristic computation separately. Treat all these as short, fixed-width benchmarks only. Also seek an analytic arbitrary-length proof in the three-wire specialization.


### Certificate method

For every component with two shared triples, test the second normalized Laplacian eigenvalue against dyadic thresholds by symmetric congruence with directed integer rounding. Scale first by 2⁴², use signed 128-bit intermediate products and reduce scale on any out-of-range update. Track the absolute effect of every rounded update on the original diagonal. Use component-size batches if necessary. Degenerate cases having one vertex on either side need no elimination. Shortest path and graph diameter estimates remain fallback checks. No asymptotic conclusion follows from bounding this finite graph. Temporary orbit caches go in /tmp/static26 and can be regenerated. Use nice on the long runs.


## Growing widths and growing numbers of shared factors

Inspect four-gate relations in words whose three-wire gate supports intersect pairwise in at most one wire. Such words allow nontrivial control and target dependencies. Test a rigidity criterion using the action on two-one inputs. For all oriented-control equality patterns of length four, identify how many weight-two inputs are changed and whether those changes define four distinct positive Toffolis with pairwise intersection at most one. If so, check whether these are exactly the four given letters. Test also whether all permutations of a linear four-gate family with equal product have identical relative orders of noncommuting pairs. Any counterexample would require narrowing the combinatorial criterion. Seek an analytic bound through the order constraints and even and odd projections. This is separate from the dense physical regime in B.


## Order polytope and local comparison

The new analytic claim is a degree-dependent Poincare and entropy inequality for uniform linear extensions. It suffices to randomize disjoint swaps in a typical original wire record within the actual time budget. Independently validate the end-to-end probability ratios used in the proof. A possible strengthening would replace the numerator a + D H_a in the lower bound against one last element by D, where a is the size of the first ideal and D is maximum incomparability degree. Test all naturally ordered partial orders up to size nine and all nonempty proper ideals, using integer extension counts. Count each natural labeling once, so multiplicities of isomorphism types are immaterial for the universal test. Check the per-minimum suppression estimate on ideals and the upper and lower bounds. Use separate small-size Python enumeration of literal extensions. Treat a failed stronger example separately from the proved bound. No claim follows for general size from the finite checks. No random seed is needed.


## All window locations at the first nontrivial overlap

The two alternating lists retain four of the six starts of a nine-letter word. At widths three and four reconstruct each actual word in each orbit of a fixed total product from the short-factor table. Join the two-view components through all omitted starts, count exactly how much mass is unchanged by this aggregation, and certify a conservative Poincare bound via the weighted quotient. Test the first hypotheses on a separate uncompressed three-wire enumeration and selected four-wire fibers. Use unbounded integer or directed rounded arithmetic for spectral comparisons. Secondary goal is to verify the two-factor worst example with a separate physical permutation implementation. These are finite instances only. They are much shorter than the prescribed physical length and have no disjoint gates on four wires.


## Uniform group benchmark with exposed seeds

Prove an exact same-product benchmark using a four-period rotation of group coordinates. Gate fields themselves are iid uniform, including all sampling seeds. The single outside assumption is pseudorandomness of a public map on a uniform seed. Verify the following independently on small products, with no security inference from the calculation.

1. Rotation and the reading convention. Compare literal multiplication to tracks on binary groups and noncommutative S3. Check all single-track local fibers over the binary group and compare them to the proposed free choices. Check the simplified version as well as the three-seed version.
2. Exposed auxiliary coordinates. Conditional on the entire seed history they must lose every other dependence on their initial order after coverage. Test all minimal two-window histories on a short binary chain, including windows ending in designated positions. Verify conditional uniformity by exact deterministic distributions.
3. For ideal main refreshes in the first half, verify the uniform conditional endpoint including all actual terminal seeds after the second half. Use noncommuting products and short schedules where feasible.
4. Calculate the statistical lower bound by a finite sign-projection calculation, keeping the original powers in symbolic formulas and using small clocks for independent rational comparison. This is a correctness test of a positive security theorem on a synthetic alphabet.


## A uniform involution alphabet using ordinary encryption

Target a separate law with the same four-slot equal-product refill, public mark, both literal words, M and T. Let a gate be a reflection whose label is a two-coordinate group encryption of a bit. Independently draw a fair bit and uniform encryption coins for each position. The public key is sampled once per challenge, as in a public-key encryption game. The computation model is classical and nonuniform, with an explicit stretched-advantage variant and an ordinary negligible-advantage variant. Use the existing decisional Diffie–Hellman security hypothesis as a black box. The task is a forward security proof and correctness checks on elementary combinatorial identities. Do not infer hardness or security from finite calculations.

Check on transparent formal coordinates over small finite fields with every letter and every four-tuple that the proposed equal-product sampler is exactly uniform. Verify prefix erasure by deterministic enumerations of offset schedules, check the sign convention and verify the finite statistical formula under a tiny clock by rational arithmetic. Verify the obstruction to an exact independent letter or block encoding in the physical alphabet by a finite positive Toffoli identity. The obstruction should account for approximate iid roots and average errors in compatibility as well as exact support.


## All starts and a bound for joint tests

A new single hypothesis concerns how much the success probability of a joint word test varies among fixed programs of local product-preserving permutations compared with its largest mean drift under one unreported local update. The proof uses binomial smoothing of the number of real updates and polynomial-size randomized tests. The involution benchmark supplies a conditional proof under DDH. For the physical model, bound the absolute contraction and program-drift comparison that can actually be certified in finite examples, without suggesting security from these checks.

The previously verified comparison at width four and length nine multiplies separate constants of up to 2¹⁴. Try a stronger direct certificate. On the exact two-view incidence graph, add a sparse family of left-to-left edges from the omitted starts, keeping independent degree control inside each omitted fiber. Certify the augmented normalized gap with directed integer arithmetic. Validate the word count, component count, and mass by a separate calculation already on disk. Check the smallest nontrivial examples exactly. If fill cost is high, use one-sided thresholds, batches and deterministic caps on the number of cross edges retained per pair of components. A thinning is valid only when connectivity is preserved and every edge is justified by a literal window. Bound constants explicitly and keep any failure. No cryptographic hardness inference from this finite calculation.


## Three shared triples at length thirteen

Apply the established two-triple bounds to a genuine additional overlap. The original two lists now correspond to length thirteen. The first auxiliary observation retains the nine-letter two-list component of slots 1 through 9 and the product of slots 10 through 13. The second keeps the product of 1 through 4 and the nine-letter two-list component of 5 through 13. These updates preserve the two-list components at length thirteen. Reconstruct their exact incidence graph with the literal multiplicities. Prove a comparison from the auxiliary gap to the length thirteen two-list gap. Avoid enumerating 12¹³ literal words. Cross-check literal mass with independent prefix enumeration, including all products on three wires and two predetermined difficult products on four wires. Choose 3334930014790 and 3463796001040 from the length nine certificates. These are selected examples and do not determine a typical statistic. Use one low-priority process, conservative resource cutoffs and integer bounds where feasible. Report any difference between this quotient and the actual gap.


### Direct thirteen-letter certificate

The two selected product fibers have 120608194 and 153134583 literal words. Even their quotient by the two nine-letter relations has components with over 190000 vertices, precluding the bitset-based routine within the memory budget. Work directly with the uncompressed left and right labels of the three-factor source and integer edge multiplicities. Ground one left vertex per connected component. Use a floating conjugate-gradient solve only to propose a potential on vertices. Bound each component's normalized gap from below by verifying a strict superharmonic inequality away from the grounds in signed 128-bit integer arithmetic. An integer Rayleigh test gives a separate upper witness where possible. If the iteration budget runs out, retain only the inequalities validated by exact checks and mark all failures. Use at most one nice CPU process with a target under one GB. Use a compact toy run at n=3, verify masses against the separate prefix and suffix computation and compare all component counts. Record tallies per bin and deterministic regeneration commands.


### Sampling product fibers in addition to the selected pair

The two hardest nine-letter examples need not be representative at thirteen letters. Draw 320 independent iid positive-Toffoli roots on four wires and thirteen positions with Python 3.14.4 Random, four fixed seeds 260126, 260226, 260326 and 260426, eighty roots per seed, interleaved by sample number. Each root selects a product in the actual word-mass distribution. On each product use the new integer method on all its two-list components to estimate the frequency of a lower certificate of at least 2⁻¹⁸ and the difference from a dyadic upper witness. The sample size is designed for an iid zero-miss one-sided 95% upper fraction below one percent. The pseudorandom experiment is descriptive. Any confidence statement is contingent on the independent-draw idealization and a completed sample. Spectral estimates concern the length-thirteen two-list graph only. Do not extrapolate to growing width or to security.

Limit generation to 16 million incidence edges per product, 2.8 million vertices per side, 1600 conjugate steps per solve, and one low-priority process. Keep failures in the denominator. A separate exclusion for bad integer bounds or memory is a failure to certify. Set a wall budget of 6100 seconds for this study, including the last attempted product. Do not start a new solve after 5900 seconds. A budget-truncated set is reported as a prefix and receives no planned confidence statement. Store the observed words, product targets and exact final bounds in a compact machine-readable stream, including any exclusions. The scripts use the existing large solver with an input-size limit only for this study.


## All-state compilation and the analytic interpolation

Verify the guarded involution construction at small sizes by expanding the operations into literal positive Toffolis. Include every involution on two data bits via Boolean truth tables, the two flag settings, nonzero workspace and arbitrary borrowed wires. Test the common slice and complement on every input, the fixed equal length, and composition for all pairs. Independently check the multiple-control recursion and the interpolation identities for the exact discrete-time drift reduction. These are deterministic functional checks with no inference about computational hardness.


## Compatibility of a whole-word encoding with neighboring updates

Check a necessary identity for realizing two adjacent physical refill laws by encoding the endpoints of two source refill laws, even if a common map sees the entire source word. The source is the adjusted-bit shuffle from the reflection model. Inspect every possible separation of the two source windows. Test the five-position physical order with Hasse edges forming a four-vertex fence and one isolated point. Verify the count, conditional projections, the all-state five-gate recognition rule on twelve wires, and the polynomial mismatch. Include a parallel disjoint-block formulation if the one-window obstruction holds. The scope is compatibility of kernels. It does not concern the two terminal arms of B.


## A source that represents two physical starts exactly

Use the actual five-position physical word space V, its two partitions by equal-product refills, and the product G of symmetric groups on the connected components. Use the rotation construction with the map from the direct product of the two partition-preserving permutation groups to G given by multiplication. Prove an exact common encoder of both adjacent physical updates. Show rapid mixing for this sector via a two-card coupling of alternating uniform within-class shuffles. Retain the full DDH hypothesis only in a separate factor. Check the encoding and the conditional calculation by literal permutations for small partitions, and verify the two-card meeting law by finite enumeration. Test the scope at an intervening boundary, where the proposed fixed encoder leaves the intended segment. No assumption that the representation already embeds all physical starts.


## One random experiment as an alternative to program optimization

Test a sufficient condition that uses a single uniform waiting time below n⁹ and a fixed test of the full physical record. The two hidden bits control the marked compulsory initial refill and a final optional ordinary attempt. A separate sign depending only on the waiting time may flip the prediction. Compare the parity bias to the bias at time zero with no final attempt. Verify the four-arm identity by exact rational arithmetic on the physical three-wire, length-five law, including a nonmonotone response and an exact calibration with row-equality tests. Check a refined discrete interpolation proof that keeps almost all of the current time during each contraction step. Separate all sufficient assumptions from necessity.


## Follow-up to the sampled interval at index 128

At the 197-product prefix, product 8976537839380 (seed 260426, within-seed index 31 starting at zero) had the lowest dyadic upper certificate observed so far, 2⁻²⁴. Use this explicitly selected example for a deterministic check on how much the omission of four starts affects the two-list calculation. Reconstruct the normalized integer potential on the left list of its slow component, center by the nearest integer to the mean and set it to zero off that component. Evaluate that fixed scalar score on the complete literal 13-letter product fiber. Compute variance and the energy for each of the four partition offsets and ten single starts by exact sums grouped by observation size. Merge the two-list components using the omitted offsets and check every observed fiber size against the product of the corresponding four-gate counts. Use the prefix-suffix enumeration to check the component tally, and compare the energy of each disjoint layer with the sum of its individual projection energies. This is a finite test of the change in Dirichlet form for one score, without claiming a bound on the full spectral gap from below. Include one small three-wire example. Run the longer replay only after the sampled study exits.


## All four layers at one selected product

The preceding score is much less persistent when all offsets are active. To check a statement for *all* scores at this same fixed product, project onto the first list, choose one of the three other partitions uniformly for a full conditional resampling, then project back. On each component certify a lower bound for this compressed chain by a nonnegative integer function with uniform negative drift away from a maximum-mass ground. Use ceilings for the rational class averages in the upper direction in the certificate. Independently compare component counts from the full layers, individual windows and the chain on first-list classes. Convert via the norm of two weighted projections or the corresponding contraction. Include the same three-wire product 306. The larger job uses one low-priority process. This tests a finite graph inequality, with no cryptographic interpretation of the width-four result.


## One unconditional case at the full physical length

Use disjoint chunks of floor(n/64) letters and the connected components of their within-chunk gate support graphs. Random interleavings of the separate component subwords are legal by adjacent disjoint interchanges. Bound the mean lost log multiplicity, then examine the killed kernel on the union of large interleaving classes by a direct entropy argument. The goal is to prove drift and terminal security against tests with small accepted lists of terminal words even when the allowed list depends on the entire input word. Check the transposition entropy recurrence, exact interchange paths, fiber sizes and the norm inequality for a restricted substochastic chain in deterministic small cases. These are mathematical checks of a full-length bound, separate from the finite spectrum calculations.

