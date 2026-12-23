# Pair-dependent couplings for local rewrites

[Research note, 13 pages](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Exact checker](check.py) · [Records](results.jsonl)

> **Update, 20 December 2026 at 14:18 UTC.** The [subsequent proof check](../20261220-140948-transport-certificate-check/proof.pdf) refutes equation (5) with the proposed generator accuracy. The ratio can reach at least 7/6 − o(1), exceeding 13/12. The conditional implication, wire-relabeling reduction and separate three-sampler example still stand. Assumption B remains open. See [the additive replacement on pages 10–11](../20261220-140948-transport-certificate-check/proof.pdf#page=10). The original PDF and account below record the proposal before this check.

**Verdict.** Keep the wire-relabeling reduction, the explicit three-sampler construction and the conditional transport theorem for independent review. The evidence for Assumption B on the full Toffoli alphabet remains inconclusive. The main manuscript and the earlier coupling note are unchanged.

## The original question

Use positive ordinary Toffolis on even n ≥ 26 wires, with distinct wires and unordered controls. The rightmost gate acts first. Let d be the alphabet size, M = 2 n⁴ + 5, T = M³. The walk holds with probability one half. Otherwise it chooses a uniform nonwrapping window of four and redraws uniformly among all ordered words of four with its product, including self. The stationary input X is an iid uniform word. In B a polynomial-size nonuniform classical test receives X, an independent uniform index I and a complete final word. The two distributions differ by one compulsory redraw at I before the walk. There is no noise.

The best current proof target is [equation (5) on page 8](proof.pdf#page=8) for the generator and tape layout specified on pages 7 and 10. For long blocks, use r = n in equation (9), giving the walk almost M³/n steps per block. The number of steps in the real walk remains M³.

1. Condition on the first nonholding update touching the marked four slots. No contact preserves the initial edge law. Contact exactly at the mark couples the two states identically. Only first contact at one of at most six neighboring starts needs a new proof.
2. On that event alone, permit the two simulations to use shifted pseudorandom tapes. The shifts may depend on the pair, side and other fixed coins, with the generator seed still fresh. Each marginal comparison follows from generator security.
3. Give every marked rewrite a nonnegative cost. For each initial pair separately, minimize the expected cost of joining the two block outputs by legal paths. The open inequality asks for a weighted mean cost of at most 13/12 times the original cost on this branch, for every cost assignment. Symmetric costs suffice. The separation argument on page 8 converts the separate optimizations into one simultaneous family of couplings and paths.
4. This yields a contraction factor at most 15/16 after the three events are combined. With generator error ε the resulting B bound is (15/16)^r + 32 ε. This is a sufficient condition. No equivalence to B is claimed.

The [Shaltiel–Umans theorem, Corollary 5.8 and equation (9)](https://users.cms.caltech.edu/~umans/papers/SU01-final.pdf) supplies the required tape guarantee **assuming** exponential worst-case Boolean circuit complexity for a language in E at every sufficiently large length. Generator evaluation may take exponential time because only the proof uses the generator. The hypothesis gives no transport estimate. A proof of (5) for that same generator would yield a reduction from the stated circuit assumption. The further iO consequence also requires [Theorem 53.6 on Boolean compilation](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex). Neither NP ≠ coNP nor this circuit lower bound alone is shown to imply B.

## Two additional results

**Padded compiler.** For length-m neighbors, let s₀ and s₁ count distinct relabelings of the two words. The previous loss d^m (M−3)/(M−m+1) divides by min(s₀,s₁) for disjoint orbits and by s₀/2 if the orbits coincide. The proof samples a relabeling using wire roles across the full list and cancels the extra-redraw distribution for each fixed relabeling. At m = 4 with twelve distinct wire occurrences the new loss tends to two. The bound can still be exponential for circuits that reuse wires. This is a reduction for chosen padded edits, with no assertion about every unpadded starting word.

**An example with genuine pair dependence.** Three samplers each fix one coordinate of an xor-constrained triple to a pseudorandom string. The other coordinates are uniform subject to the constraint. Two samplers can share one common auxiliary draw by using generator outputs in both positions. A public mask outside the set of triple xors prevents any common point of the three supports. If we insist on one support-preserving law per sampler, the best possible maximum pairwise TV distance is exactly 1/2. All outputs have a public, injective encoding as identity words. The construction uses the shifted generator idea in [Naor's bit commitment paper, pp. 154–155](https://link.springer.com/content/pdf/10.1007/BF00196774.pdf#page=4). The triangle and sharp radius are proved here. This separate compiler uses its own schedule.

## Evidence and limits

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Prescribed edit to stationary B | Proved implication | Padded release and public index | Pages 1–3 | 8,412 fixed coefficients across four examples | Keep |
| Pairwise agreement with optimal consistent radius 1/2 | Proved implication | Generator for the computational part, good mask for the support part | Pages 4–5 | All shifted laws and 2,688 physical evaluations for the tiny table | Keep |
| Native contraction reduction | Conditional | Inequality (5) and quantitative generator security | Pages 6–10 | Rational event probabilities M = 4 through 16 | Keep conditional |
| Full-coset control | Proved for that alphabet | Explicit sufficient bound (8) | Page 11 | All schedule masks at the recorded lengths | Keep |
| Two noncommuting letters | Proved using earlier author argument | [Earlier Theorem 4](../20261220-113917-stationary-proof-couplings/proof.pdf#page=8) | Page 12 | Replayed earlier checks and 113 block length checks | Keep for review |
| Transport on the full alphabet | Unresolved | No proof of (5) for the required generator | Page 13 | No general claim from the controls | Inconclusive |

These are author proofs with internal checking only. The finite computations verify algebraic identities and bounds. They supply no evidence that the five-bit example is pseudorandom, and do not measure security of the full walk.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Three samplers | Specified finite output laws | Yes | May change generated subgroup through doubled letters | 336 distinct identity words, length 30 | Keep as example |
| Full coset | Conditional marked-edge law | Every product preserved | Can change support for S3 transpositions | All cover subsets for each mark, including M = 8 | Keep |
| Two individual letters | Transport after long blocks | Every product preserved | Can change the generated subgroup | Earlier coupling and deterministic inequality checks | Keep |
| Full Toffoli alphabet | Finite-time game B | Every product preserved | No orbit restriction used | First-contact probabilities only | Inconclusive |

## Reproduce

Base 2fd03c2d382715024983f6dbe1bc3a86f889259d plus the pre-existing untracked [coupling note](../20261220-113917-stationary-proof-couplings/report.md). Python 3.14.4, standard library only, deterministic enumeration with no random seeds. PDF built with pdfTeX 1.40.28 from TeX Live 2025/Debian. Run here.

```sh
out=/tmp/reversible-1220-firstcontact-132240
mkdir -p "$out"
python3 -B check.py > results.jsonl
python3 -B ../20261220-113917-stationary-proof-couplings/check.py > "$out/previous"
cmp "$out/previous" ../20261220-113917-stationary-proof-couplings/results.jsonl
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex
cp "$out/proof.pdf" proof.pdf
```
