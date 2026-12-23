# A counterexample to the transport inequality

[Proof, 12 pages](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Exact checker](check.py) · [Results](results.jsonl)

**Verdict.** Reject [equation (5) of the first-contact note](../20261220-132240-first-contact-couplings/proof.pdf#page=8) for the full Toffoli walk with the stated quantitative proof generator. Keep the earlier conditional reduction as an implication. Its two premises cannot hold together. **Assumption B remains unresolved.** The proof below concerns a proposed sufficient certificate.

## Result

Use the full library of positive Toffolis with unordered controls and distinct wires, composing rightmost first. Let n be even and at least 26, M = 2 n⁴ + 5, w = M−3, T = M³. The walk holds with probability 1/2, else chooses a uniform nonwrapping window of length four and replaces it uniformly among the ordered quadruples of equal product on all states, including self. The public experiment uses an iid uniform word X, a uniform mark I and the full result of the walk with or without a compulsory extra redraw at I. There is no noise. The initial measure is not conditioned on identity.

The proposed inequality asks for a cost ratio at most 13/12 for every nonnegative system of marked edge costs. Theorem 1 proves a lower bound of 7/6 − o(1) on the supremum for every block length between M² and M³. The result requires only the quantitative accuracy of the proposed proof tapes, specifically ε = o(M^−4) against the requisite polynomial-size nonuniform circuits. It therefore includes the generator obtained under the earlier circuit hardness hypothesis using [Shaltiel and Umans, Corollary 5.8](https://users.cms.caltech.edu/~umans/papers/SU01-final.pdf). No unconditional circuit lower bound is assumed to be known.

The proof also covers capped distances, costs taking only the values zero and one, and separately the symmetry-reduced formulation. For ε = o(M^−7), varying the block lengths and multiplying exact contraction factors of the same form cannot give significant decay in at most M³ steps. These arguments preserve the original reference weights.

## Why the exact condition fails

1. Interleave a rigid periodic sequence with the three letters ABA or BAB, both representing a controlled swap. The [earlier controlled path lemma](../20261210-toffoli-local-moves/proof.md) handles the origin of the rigid sequence. Pages 3–4 prove the complete local classification here, including alternate factorizations on any number of idle wires.
2. The resulting class is closed. Its projection onto the three positions and their order has D = 2 binom(M,3) states. Each legal update resamples the covered positions uniformly, and can change order only if all three lie in the same window. Several independent sequences give exponentially large classes with the identical projection.
3. A signed harmonic sum of the distance between the outside positions has Rayleigh quotient O(1/(M³ log M)). Thus the second eigenvalue λ satisfies λ^τ = 1 − o(1) even at cubic time. The proof uses a variational upper bound on the gap and requires no finite spectral extrapolation.
4. Every allowed auxiliary marginal is within TV distance ε of the corresponding honest branch after this polynomial-size projection. Use the absolute edge gradients of a normalized projected eigenfunction as costs. The neighboring-contact branch has probability at most 6/7. The cost ratio is bounded below by

       (7/6) (λ^τ − exp(−2M) − 16 w D ε).

   In particular the stationary mass of the component cancels. Page 8 proves this using the actual no-contact law, which can move the other special letters.

## A corrected sufficient condition

[Pages 10–11](proof.pdf#page=10) cap distances at one and replace the homogeneous ratio by an additive error Ξ over all costs between zero and one. For r blocks the B gap is bounded by

    (15/16)^r + 16 Ξ + 32 ε + p,

where p is the iid mass of any omitted union of whole components. All the classes above are among components with no word beginning with 2n copies of a fixed gate. That entire exceptional set has mass at most exp(−n/4) by counting disjoint doubled letters and sliding them together legally. This conclusion needs no mixing argument.

**First open step.** Bound the additive error on the retained components at 2^(−Ω(n^α)) for some α in (0,1), using r = n. The existence of a reserve of doubled gates somewhere in a class alone gives no such estimate. The Boolean iO consequence separately uses the compiled path theorem in [Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex).

## Evidence and scope

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Four-slot classification | Proved | Full ordinary positive Toffoli library | Lemma 2 | All factor pairs at 8, 9 and 10 wires | Keep |
| Three-position projection | Proved | Closed interleaving class | Lemma 3 | 64,760 two-path projected rows | Keep |
| Gap upper bound | Proved | M ≥ 16 | Lemma 4 | Exact energies and variances, 11 lengths including boundaries | Keep |
| Simultaneous all-cost transport with accurate proof tapes | Refuted | ε = o(M^−4), M² ≤ τ ≤ M³ | Theorem 1 | Exact branch laws and rational constant checks | Reject |
| Additive replacement suffices | Proved implication | Marginal approximation and stated absolute error | Proposition 6 | Algebraic recurrence, no independent referee | Keep |
| Exceptional mass bound | Proved | Original iid word law | Proposition 7 | Binomial mean and analytic tail bound | Keep |
| Required retained transport bound and B | Unresolved | No such bound established | Page 11 | No general claim from this example | Inconclusive |

All proofs are author arguments pending independent mathematical review. No sampler implementation was changed.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Interleaving class of the native walk | Uniform conditional on that class | Preserves its prescribed product | No Hurwitz claim | Connected by interleavings and order exchange | Keep as mathematical control |
| First-contact transport condition | Sufficient certificate for the exposed stationary law | Preserves every product | No Hurwitz assumption | Ratio lower bound exceeds 13/12 asymptotically | Reject |

## Finite verification and reproduction

The checker evaluates four-slot products on all physical inputs with bit columns and a second literal evaluator. It compares all possible factorizations by exact composition of two ordered pairs. On one periodic sequence, the counts are 145 local words and 30 distinct target permutations at each tested width. With several sequences there are 171 marked local cases at each of 9 and 10 wires. Component checks use M = 4, 5, 6, 7, 8, 9, 10, 12, 16, 24 and 32. They cover 16,186 states, 490,448 directed marked nonloop edges and 4,143,616 physical input evaluations. At M = 4 the trial function is zero and its quotient is undefined. Exact branch rows are checked at (M,τ) = (4,16), (8,64) and (9,9). The optional constant examples use the explicit illustrative premise ε ≤ M^−6. A loose bound below 13/12 at a finite width is inconclusive.

Base 2fd03c2d382715024983f6dbe1bc3a86f889259d plus the two earlier untracked 20 December notes. Python 3.14.4, standard library only. Exact deterministic calculations with no seeds. PDF built with pdfTeX 1.40.28 from TeX Live 2025/Debian. Run here.

```sh
out=/tmp/reversible-1220-140948
mkdir -p "$out"
python3 -B check.py > results.jsonl
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
```
