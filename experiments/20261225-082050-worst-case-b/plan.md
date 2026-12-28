# Can a worst-case lower bound support Assumption B?

25 December 2026. Start 08:20:35 UTC. Budget two hours, with an intermediate summary after one hour. Base commit `33810ef56aab5bf147e8f9d96dc4f1376206af8e`. This is a separate user-requested investigation of Question 53.34. The historical heat-bath goal does not specify the computational problem here.

## Target and scope

Take even n at least 26, M=2n^4+5 slots, T=M^3. An ordinary positive Toffoli gate on three distinct wires has unordered controls. Act rightmost first. K holds with probability 1/2, otherwise replaces a uniform nonwrapping window of length four uniformly among all quadruples with its old product, including self. Use iid uniform initial gates. Expose both complete lists and the independent uniform location. Compare the terminal after T ordinary attempts with the terminal after an additional compulsory initial redraw there followed by T attempts. Keep exactly this law. Use nonuniform classical polynomial-size tests with common stretched precision, working also at ordinary negligible precision where explicitly stated.

## Obligations

- Classify the short-path versus disagreement problem using the canonical pair for Extended Frege. Verify both directions at actual width and length, padding, certificates and quantifiers. Check which statements follow from the December 22 guarded-path arguments and which require new ingredients.
- Seek a positive worst-case to average-case implication from a standard, independently formulated worst-case question. A class containment, a lower bound for an estimator, or a conditional converse assuming B does not establish such an implication. Distinguish the comparison to a worst-case to average-case theorem from the specific lattice problem.
- Try to discharge the public-coefficient obligation, or to replace it by a fixed natural problem. Retain the gap to full B explicitly, and check if any proposed worst-case hypothesis builds the tested distribution into its definition.
- Validate finite arithmetic and pathological cases in short deterministic scripts with JSONL outputs. No sampler changes, no fresh empirical security claims. Document exact command, tool versions, proof dependencies, scoped claims and remaining obligations in report.md. Preserve the prior run and main paper.
## Check of the exchange theorem

Test the worst-case reduction on toy gate lists, independent of the lower width imposed in B. Check all assignments for small multiplication words, disjoint suffix reversal versus arbitrary suffixes, the two-symbol coding of an input literal, exact edit products and the budget arithmetic. The checks are deterministic and do not test B empirically. A single failure rejects the affected finite identity and requires a proof correction. A pass cannot certify the imported guarded compiler.
## Two truth tables and sensitivity to an oracle answer

For the marked forced-redraw sampler, test the proposed balanced coin under every quadruple in a small width and verify support preservation, the identity for the residual bit, involutive matching on repeated and distinct names, and a disjoint window with twelve wires. Separately test the stopped transcript argument for adaptive oracle probes against an exact small family with limited independence. All runs are deterministic. These are arithmetic checks on finite inputs, not evidence for a circuit lower bound. Keep the two oracle interventions private to the reduction, outside B.
## Explicit lists

Test the variance identities behind the reduction to decoding one of two explicit lists of endpoints. On a lazy finite chain verify the marked lower bound and two-branch variance expression directly. On small binary rows enumerate offsets and all corrections and compare the bad fraction with the union calculation. Check the corruption margin and the finite coefficients in the weighted recurrence. Toy lengths test only these arguments, with no inference about computational hardness.
## Query and single-input descriptions

For the random-access problem, enumerate the hidden pairs used to give a balanced table and bound the loss for adaptive queries. Check the concentration and space costs symbolically and the finite numerical margins on powers of two. For the one-circuit formulation verify the two relabeling involutions on complete small rows and disjoint quadruples. Check recovery of the code in the approximate and partial table versions including concentrated errors, the affine restriction calculation and simultaneous indexing of widths. The robust-interval conclusion is tested on its inequalities for a grid of exponent choices. No stochastic experiments.
## Image size and polynomial witnesses

Check explicitly the field product estimate in the linear forms problem and the classical coefficient calculation in the generator implication. For the new reduction involving the Lossy problem test the direct three-term score, the number of images modulo exchange, conditional balance of the independent sign, the common-random-string protocol, the switching of the two branches, and boundary cases where a range loss in a fresh coordinate would invalidate the proof. Use exact arithmetic on small maps. Use only a classical circuit model with worst-case advantage. Inspect both directions and the quantifiers on the image exponent. Do not infer hardness for the restricted instances from the class upper bound.
## Relativization and the remaining transfer

Study the transfer beyond evaluators. Consider a relativized instance class in which the circuit and solver both have oracle gates. Keep all physical rows, terminal times and legal trajectory computations ordinary without any oracle gates. Test the adaptive conditioning arguments against small finite oracles and a finite sequence of hidden labels. Distinguish a barrier to a reduction valid in every such world from any unrelativized assertion. Consider refinements which would reduce the number or strength of auxiliary worst-case assumptions. Aim for a positive restricted theorem with clear scope if the full transfer is obstructed.
## Statistical complexity with a variable input circuit

Test a cycle of length five with two choices of one internal data vertex, repeated to make the identity. Add one commuting gate on a separate edge controlled by the same enable bit. Check the order, joins, every representative of the short windows on the small active set, and exact position dynamics, including non-wrapping boundaries. Test the variation identities for changing two input laws or encoding the choice only by physical names. Distinguish the unrestricted statistical question when the input sampler varies from efficient advantage on the fixed law in B. Check precisely where one can recover the latter or prove containment but no hardness transfer.
## Ordered gates and a full compact circuit

Check the ordered placement densities, missing events, squared conditional gaps and exact cover by greedy waiting. Separately test the short path that expands adjacent equal pairs into a contiguous circuit followed by the reverse of another circuit. Check decryption whenever the supplied state witnesses disagreement. Test the conditional centering argument with all Boolean functions on a small fiber, including completely unrelated replacement distributions. Distinguish security of the explicit witness encryption construction from the general primitive. Account for the loss in prescribing the whole compact computation in an active prefix.
## Supports, path length and proofs

Study when the messages in the compact construction admit a common observation. Compare this with the Extended Frege canonical pair and extraction of a refutation. Check whether ordinary near pairs can be kept exactly as in the original experiment. Preserve the distinction between support and probability mass. Test the hold budget and the path expansion transformations on finite lists before considering quantitative lower bounds. If the sampler is rounded to binary coins, demand positive mass on every legal choice.
## Limits of uniform oracle reductions

Determine which complexity class could have a black-box reduction that transfers a polynomial distinguishing gap to worst-case decision with linear loss for every response table. Account for the magnitude of the optimal statistical gap, the private oracle randomness and the representation of the output. Test the identities needed to handle regularization, signed queries and the adaptive likelihood expansion. Separate implications at inverse-polynomial gaps from implications at the actual stretched gap.
## A length-preserving worst-case problem

Compare B with the PERM promise for explicit circuits. Try to impose no restrictions on permutations and one combinatorial condition on the smaller image. Check exact balance on finite tables, the one-call reduction for all admitted small images, adaptive requests to a map exposing only observations, and a relativized obstruction with ordinary unrestricted two-to-one maps. Distinguish access to the full input, to a function value, and to an observation of that value.
## Raw access to a permutation value

Use the finite linear program over balanced half-images to compare all raw-value scores to the best approximate score on public records. Derive the exact dual and check integrality through a sorting argument. Track the loss from several queries and the dependence on the advantage. Test the dual against enumeration of every balanced half-image in small instances. The model prioritizes the original full record, with a precise comparison to what is learned from one additional tape.
## Adaptive calls with small signed bias

Consider a fixed public sign channel with known positive bias theta. Ask for the worst-case margin divided by theta. Test whether a small perturbation of a uniform permutation value and a fractional balanced half-image recover a history score at polynomial cost even for a stretched-small margin. Check the conditional centering identities pointwise and for all Boolean score functions on a small sample. State any change of margin, observation or hypothesis explicitly.
## Conditional agreement in the physical chain

Investigate whether B itself rules out history scores that can see the full hold pattern and a small set of transition choices. Use the actual lazy law. Check independence of idle coins and control of the nonlazy self mass on typical words. Test coefficient domination with integer binomial weights, the cost of adaptive forced self choices and the two starting laws. Specify precisely which representation of a choice is exposed and which order of conditional means is used.
## Long initial and final pieces

Use the causal dependence of overlapping attempted windows to reorder a short part of an ordinary history. Test the ordering exactly, preservation of products and path probabilities, erasure of an independent hold to absorb a compulsory redraw, and the bound on preimages. Apply the earlier symmetric-chain time estimate at the unmodified B length. Separate the use of sparse middle reads and the case where the score can see entire long pieces at the boundaries.
## Polynomial loss for boundary observations

Try random interleaving in a longer initial portion. Keep the connected set of early windows meeting the mark, and postpone only this set. Enumerate the ratio between old and new placements, and check the linear signed correction to balanced fractional images with small finite tables. The aim is to retain ordinary stretched precision without a small normalization of the success margin.
