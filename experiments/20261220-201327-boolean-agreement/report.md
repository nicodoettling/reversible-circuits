# Can two observers agree on a bit?

**Verdict — keep the new implications and modular-count results for review. Inconclusive for full security.** [Proof](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Checker](check.py) · [Records](results.jsonl)

## What I would try to prove next

Use [equation (17) on pages 21–23](proof.pdf#page=21). It keeps the original polynomial-size randomized score model. From a public iid root \(Z\), run \(t=\lfloor T/n\rfloor\) steps to \(U\). Take all locations whose last overlapping redraw in this schedule occurred at that location. These windows are disjoint. Keep the root, schedule, outside letters and individual window products, denoted collectively by \(\mathcal P\). Given this information, all selected ranks are independent and uniform. For a score \(f=f(Z,U)\), put

\[
 W_t=\mathbb E\operatorname{Var}(f\mid Z),\qquad
 J_t=\mathbb E\operatorname{Var}(f\mid\mathcal P).
\]

**Open sufficient inequality.** For every admissible family eventually, for some fixed \(0<\gamma<1\), seek

\[
 J_t\ge n^{-6}W_t-2^{-n^\gamma}.
\]

Theorem 12 proves this would imply Assumption B. The argument bounds \(J_t\) by the one-step variance times \(2w\) using independence inside the selected cells. Overlapping time intervals then amplify the resulting inverse-polynomial fraction. This is a restricted conditional maximal-correlation problem with a concrete erasure mechanism. No sampling of a conditioned walk history is needed. A second version with a uniform public time in the second block and coefficient \(8w/b\) implies the earlier [equation (8)](../20261220-194943-relative-variance/proof.pdf#page=12). On retained roots with zero error that version implies the exact [equation (1)](../20261220-192810-two-block-security/proof.pdf#page=3).

## Relation to a familiar problem

The second route uses [non-interactive correlation distillation](https://www.cs.cmu.edu/~odonnell/papers/cosmic.pdf). Two observers have the same public root and receive independent last steps from one hidden word at time \(t\). Can they agree with very high probability on the same bit, subject to balance after accounting for the public inputs? [Theorem 4](proof.pdf#page=6) shows that disagreement at least \(n^{-5}\) for the stated balanced protocols would suffice. This adapts the level-set method of [Aldous and Fill, Theorem 4.40](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch4.S5.html). The source is specific to the Toffoli walk. The cited references do not establish the needed lower bound.

To retain stretched-exponential precision, this Boolean version permits \(R=\lceil2^{n^{1/4}}\rceil\) independent copies and \(R^4\) gates. The proof needs only parities of repeated empirical threshold comparisons. With polynomial-only bounds the same proof reaches negligible error. [Equation (6)](proof.pdf#page=8) is an alternative single-copy condition on local Boolean changes. [Theorem 5](proof.pdf#page=10) gives a separate reduction for the original two blocks using Boolean tests that see over half the terminal gates only via disjoint products. Exact comparisons of tiny randomized means require stronger access than efficient sampling alone.

## What holds without those premises

For the iid root, count every individual gate at the odd slots modulo \(q\), apart from one bin forced by the sum. For \(2\le q\le n^{1/2-\delta}\), \(0<\delta<1/2\) fixed, these counts jointly are within \(\exp(-\Omega(n^{2\delta}))\) of independent uniform residues given the earlier word in average TV after at least \(w\) steps. [Theorem 6](proof.pdf#page=12) proves this by extracting independent orders of wire-disjoint gates and bounding Fourier coefficients simultaneously for every gate label. It allows a family of fixed masks. At modulus two the observation can have \(\Theta(M)\) bits.

For arbitrary Boolean functions of the public root and these counts, Theorem 8 proves the local cut bound. Theorem 10 proves the balanced disagreement premise for arbitrary processing of all the copies of the parity observations. On histogram score means at the tested time \(J_t\ge W_t-E_t\), with the explicit error on page 12. Proposition 7 also gives a direct bound on the original comparison when the release is observed through the histogram only. Exact counts, unrestricted full-word scores and continuations that use other information remain outside these results. The iO route still uses the separate [Section 53 compiler](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex).

## Model

Even \(n\ge26\), \(M=2n^4+5,\ w=M-3,\ b=M^2,\ T=M^3\). All positive Toffolis. Rightmost acts first. A step holds with probability one half and otherwise redraws a uniform nonwrapping quadruple at its old product, including self. The original security comparison has a public iid input, a public independent uniform mark and the whole output. One world makes one additional compulsory redraw at the mark before the \(T\) ordinary attempts. No other noise. Scores are polynomial-size nonuniform classical randomized acceptance probabilities with the exact finite draws specified on page 4.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Conditional cut to variance | Proved | Threshold closure or approximation budget | Lemmas 1–2 | 3,752 threshold intervals | Keep |
| Balanced agreement to B | Conditional | Hypothesis (2) | Lemma 3 and Theorem 4 | Exact parity identities and time coverage | Keep for review |
| Two-block product cuts | Conditional | Separate random-clock premise | Theorem 5 | Disjoint intervals and conditional variances | Keep |
| Modular counts | Proved | Distance (9), iid starting marginal | Theorem 6 and Proposition 7 | Character, swap and label enumeration | Keep within scope |
| Local changes and repeated agreement | Proved | Stated histogram observations for the final bounds | Theorems 8 and 10 | Sign erasure products and deletion of one Fourier factor | Keep |
| Polynomial-size erasure reduction | Conditional | Equation (17) at stated times | Lemma 11 and Theorem 12 | 34,695 cell and score combinations for (16) | Prioritize |
| Full (1), (8) and B | Unresolved | No general bound on variance within last-center cells | Pages 20–23 | Whole-word information may outlast order randomization | Inconclusive |

## Finite controls and reproduction

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Native last-center cells | Variance identities | All products preserved on all eight inputs | No Hurwitz requirement | 6,561 words, layers of size zero through two | Keep |
| Disjoint native gates | Uniform order by swap | Both orders agree on all 64 inputs | No Hurwitz requirement | 11,520 state checks | Keep |

The checker also verifies 320 parity identities, 458 clock positions, 1,134 squared Fourier coefficients including composite moduli, 4,296 sign erasure patterns and 9,905 reference-normalized labelings. These finite controls check proof steps. They establish no asymptotic security or mixing rates. No production sampler was changed and no cryptographic attack testing was performed.

Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d. Seven pre-existing untracked directories left untouched. CPython 3.14.4, standard library only. pdfTeX 3.141592653-2.6-1.40.28 from TeX Live 2025. All inputs fixed or exhaustive. No random seeds. All 26 records reproduced byte for byte.

~~~sh
out=/tmp/reversible-conditional-1220-agreement
mkdir -p "$out"
python3 -B check.py > results.jsonl
python3 -B check.py > "$out/replay.jsonl"
cmp results.jsonl "$out/replay.jsonl"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/1.txt"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/2.txt"
cp "$out/proof.pdf" proof.pdf
~~~
