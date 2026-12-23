# Additive transport after exceptional components

Created 2026-12-20 at 17:29 UTC. Time limit 18:25 UTC. Base revision 2fd03c2d382715024983f6dbe1bc3a86f889259d, with three earlier untracked 20 December notes. This is a standalone study of equation (9) in ../20261220-140948-transport-certificate-check/proof.tex. Its validity is a property of a proposed sufficient proof condition. No cryptographic attacks or searches for distinguishers.

## Model

Full ordinary positive Toffolis with distinct wires and two unordered controls, products rightmost first. Even n at least 26, M = 2 n^4 + 5, w = M−3, T = M³, r = n and tau = floor(T/n). Hold with probability half, otherwise choose a uniform nonwrapping window of length four and redraw uniformly given its permutation on all states, including self. The mark is independent uniform and the initial word iid uniform. The mass of a directed marked edge of fiber size c is 1/(w d^M c). Loops are discarded without conditioning. The first-contact neighboring branch has weight b_i as in the earlier notes. Retain the components containing some word beginning with 2n copies of a fixed gate. The target is their unnormalized additive transport error at costs between zero and one with path distance capped at one.

## Proof obligations

1. Give an unconditional decay bound by information loss at stationarity. Explain the quantitative gap. Seek stronger abundance and localization guarantees for doubled gates.
2. Relate additive transport to certificates in the literal rewrite graph. Identify precisely the extra approximation property of the proof tapes needed to transfer bounded reachability. Verify which version of the Shaltiel–Umans generator theorem supplies it. Do not identify standard deterministic circuit hardness with single-valued nondeterministic circuit hardness.
3. Derive a direct polynomial-space word construction for 3CNF unsatisfiability, avoiding dependence on the general Boolean compiler theorem. Only an exponential path length and polynomial peak length are needed.
4. Quantify any conditional obstruction with explicit quantifiers. Keep the original fixed-generator formulation separate from results about a stronger hypothesis or different instantiation.

## Verification

Run python3 -B check.py > results.jsonl in this directory, using the Python standard library, fixed exhaustive inputs and no random seeds. Check the algebraic identities, temporary rules and padding construction on small numbers of wires. Check all clauses on up to three variables, including repetitions, contradictory clauses, tautologies, zero assignments and inactive selectors. Use exact examples for the entropy and marked-edge calculations and the reserve counting bound. No change to sampler code. A numerical illustration must not substitute for an inequality. Check the raw record on replay and build a standalone PDF. Principal risks are silently changing the generator or the seed layout, reversing a conditional implication, counting conditional instead of original edge mass, and allowing words whose peak length is exponential.

## Further checks fixed before computation

For the localization estimate take the n^3 nearest exterior positions on the longer side, in disjoint boxes of floor(n/12) letters. Use boxes with a single doubled gate, the other letters pairwise distinct and wire-disjoint from that gate. Compare exact q = 13/12 and q' = 21/20 bounds under planting k = floor(n^(1/4)) uniformly chosen successful boxes. Check the density identity by exhaustive Bernoulli patterns in smaller controls and the local formula by literal Toffoli enumeration. Verify the elementary exponential tail estimates separately. Check a tiny reversible model for the capped transshipment step and entropy bound, including self and no-contact cases. Proof-complexity reasoning is conditional on the assumptions explicitly attached to it.
## Additional checks for the two extensions

The bounds for exchangeable boxes and alternative tape encodings concern the distribution of a proof certificate. Check a second way to prescribe successful boxes using the order statistics of independent uniform marks. Verify all success patterns by integrating polynomials over rational coefficients and confirm the conditional distribution, including k = 1, k = N and a zero-success tail. For the bijection argument check tiny binary fields by enumerating the two polynomial maps, evaluating reversibility, and comparing low-order central moments to full independence on arbitrary unequal group weights. No empirical claim about large generators or cryptographic security.
## End-to-end derivation check

Build a small literal derivation for the formula (x OR x OR x) AND (NOT x OR NOT x OR NOT x) on eight wires. Use the three factors (s+x), s, x and verify that the length-12 bracket has a path to the empty word under the temporary calculus. Use the fixed-length buffer construction to emit four-slot steps at one common padded length. Re-evaluate the full permutation of each changed window on all 256 inputs. This is a separate small test of the induction and buffer simulation.
## Additional native kernel control

Enumerate the positive three-wire Toffoli alphabet at length eight as a separate boundary test of the marked-law computation. Use the first and last possible window starts, with one disjoint start for no contact, and evaluate a directed cost averaged under common exterior redraws and edge reversal. The parameters here test the algebra only. The conjecture requires larger even widths.
