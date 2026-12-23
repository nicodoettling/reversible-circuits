# Can a local coupling justify stationary hiding?

[Proof, 11 pages](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Exact checks](check.py) · [Records](results.jsonl)

**Verdict.** Keep the sufficient criterion and the two-gate theorem for review. The evidence for quantitative B on the full Toffoli alphabet remains inconclusive. The finite computations verify identities in the proofs and make no estimate of cryptographic security.

## What to try to prove

In [Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex) let X be an iid uniform list of M ordinary positive Toffolis on n wires. Products act rightmost first. K holds with probability 1/2. Otherwise choose a uniform nonwrapping window of length four and redraw uniformly from its ordered equal-product words including self. Use even n ≥ 26, M = 2n⁴+5, T = M³, with no noise. B publishes X, an independent uniform index I and the full result of T steps with or without one extra initial redraw at I. The target acceptance gap for polynomial-size nonuniform classical tests is at most 2^(−n^γ) for some fixed 0 < γ < 1.

A smaller proof target suffices for the proposed iO construction. Put two independent uniform eight-gate identities at the same public cut as alternative starts. Reveal both candidates, all exterior letters and one complete final word. For one prescribed replacement inside an m-letter input, the release gap is at most the eight-gate gap times

    |J₈| d^(m−8) (M−7)/(M−m+1).

Here J₈ is the identity set and d the alphabet size. One identity probability suffices because the second candidate is independent. A movable identity buffer implements every four-slot edit. Equations (1)–(2) give the full cost. Conversely, quantitative B implies the eight-gate guarantee up to the polynomial factor in (6). We have no converse from this identity-only game to B.

**First open lemma.** Use M² blocks of M steps. For each pair of starting words give a joint distribution on two block outputs, allowing different tape distributions for different pairs. Each side must be computationally close to its honest block law even with an efficient continuation. Route the outputs along equal-product edits. Prove that the weighted expected use of each edge falls by at least a 1/M fraction in one block. With starting edge mass at most one, no failed routes and marginal error δ, Theorem 2 gives the bound

    exp(−M) + 2 M δ + 2 M² ω,

where ω is the per-block error of capped exact sampling. Page 5 isolates the required counting statement from a quantitative pseudorandom generator assumption. Ordinary generator security supplies the individual comparisons for efficient tape permutations. It gives no proof of the required joint routing. A single consistent efficient marginal law at every word would yield a statistical statement about the new sampler and face the same common-output issue.

## A case with dependent prefixes

Theorem 4 proves an all-length result for the two individual letters T(s,y → x) and T(s,x → y). Their prefix products correspond to proper three-colorings with fixed endpoints. One four-letter redraw refreshes three interior colors. A coupling of the conditional triples gives weighted contraction by a factor at most 1−1/(5(M−3)) at every M ≥ 4. In particular the distance to the uniform word law at fixed attainable product is at most (M+1) exp(−T/(5(M−3))). This works on every physical input. The six-element group stays fixed when idle wires are added. It does not implement a general Boolean compiler.

The checker verifies the exact joint masses for every one of 81 boundary comparisons, the 18 physical four-letter fibers including both parities, and the weight count for M = 4 through 12. It checks all 86 eight-letter identities over the two Toffolis and all 2,187 over the three transpositions of S3. The four-slot reduction and the buffer use 25,003 and 4,546 checked substitutions respectively, excluding the separate buffer slides. The proof for all lengths uses the explicit boundary count on page 9.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Two individual Toffolis | Uniform at each attainable endpoint in the limit | Yes | Can change generated subgroup, e.g. aaaa to bbbb | All boundary pairs and both parities | Keep |
| Full coset, S3 transpositions | Same conditional target | Yes | Yes, the same doubled-pair example changes support | Max load ratios 1/2, 3/4, 5/6 at lengths 4, 5, 6 | Keep |
| Full controlled layers | Same conditional target on masks | Yes | Can change the multiset in this abelian group | Ratios 1/2, 3/4 for two targets at lengths 4, 5 | Keep |
| Full alphabet, native four-slot walk | Finite-time computational game B | Preserves every product | No orbit hypothesis | No quantitative security test | Inconclusive |

For S2, only one transposition is available. The checker includes empty, odd and length-two counts through length six for S2, S3 and S4. The length-four and length-six identity totals are 27 and 243 on S3 and 120 and 3,936 on S4. The six transpositions on S4 have twelve possible two-letter products, so the full-coset proof does not apply there.

## Which reductions hold

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Average identity hiding protects chosen padded edits | Proved implication | Full public exterior, nonuniform advice, quantified loss | Pages 1–2 and 10 | Exhaustive local path identities in two alphabets | Keep |
| Contraction implies the desired gap | Proved implication | Marginal error and edge loads in (3) | Pages 3–5 | Exact full-coset checks on pages 6–7 | Keep |
| Two noncommuting gates mix | Proved for that alphabet | Fixed endpoints, same four-slot walk | Pages 8–9 | Exact rational coupling checks | Keep |
| Security of the full gate game | Unresolved | No construction of (3) for that family | Page 5 | No general claim from controls | Inconclusive |
| Quantitative identity hiding yields iO | Conditional | Theorem 53.6 on Boolean paths and sufficient precision | Pages 2 and 10 | No independent audit of that compiler | Keep conditional |
| Statistical precision implies NP = coNP | Conditional | Same compilation dependency, unrestricted tests | Page 10 | Common-output certificate argument | Keep conditional |
| Average-case consequence for compiler tapes | Conditional | Exact iO plus stated complexity premise | Page 11 | [Komargodski et al., Appendix A](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/iO_NPvsBPP.pdf#page=23) | Keep conditional |

With exact iO and NP ≠ coNP, the map from uniform coins to the release of a fixed zero circuit has infinitely many hard lengths for each uniform algorithm and inverse polynomial threshold. With 3SAT outside infinitely-often coRP one gets a one-way family. Both directions use security as a premise. No worst-case complexity assumption has been shown here to imply B.

## Reproduction

Base revision 2fd03c2d382715024983f6dbe1bc3a86f889259d. Python 3.14.4, standard library only. Exhaustive deterministic checks, no random seeds. PDF built with pdfTeX 1.40.28 from TeX Live 2025/Debian. Run from this directory.

```sh
python3 -B check.py > results.jsonl
mkdir -p /tmp/reversible-1220-coupling-113917
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/reversible-1220-coupling-113917 proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/reversible-1220-coupling-113917 proof.tex
cp /tmp/reversible-1220-coupling-113917/proof.pdf proof.pdf
```
