# Public rotation and flip on encoded strings

**Verdict — keep as a conditional construction.** The [14-page note](construction.pdf) contains author proofs. The proposed ordinary sources have no secure instantiation here. The construction uses no general-purpose obfuscator. This is separate from the physical random walk.

## Main question

For s = 3ᵈ, k = 2s/3 and d ≥ 1, can one efficiently present a group G on all k-bit strings, with an efficient automorphism of order s, in which every circuit-recognized set of density at least 1% contains x, y and xy? Quantify over all nonuniform classical polynomial size budgets, eventually along the indicated widths. Multiplication and the automorphism are ordinary public circuits. The threshold may be any fixed number in (0, 1/2].

The [group construction](construction.pdf#page=7) and [product-free set equivalence](construction.pdf#page=9) reduce this to a question of representation. An abstract product-free half of the group always exists. Its membership cost depends on the naming. For this construction a polynomial-size circuit for any dense product-free set, even one whose density is only inverse polynomial, entails a polynomial-size exact inverse. Conversely an inverter succeeding with inverse-polynomial probability yields an exact product-free half at polynomial size. The proof uses nonuniform advice chosen at each width. It does not convert an average over randomly generated public keys into hardness of a fixed presentation.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Cross-check | Action |
|---|---|---|---|---|---|
| A group on 2ᵏ elements with the indicated symmetry is forced to be an elementary abelian group with an irreducible operator | Proved | Exact order and size | [p. 7](construction.pdf#page=7) | All nonidentity bases at k = 2, 6 in sample presentations | Keep |
| The exact two conjugated operations and their inverses are public | Proved | Source operations on the entire indicated domain | [pp. 1–3](construction.pdf#page=3) | Chronological paths and first flip at s = 3, 9 | Keep |
| Exact subgroup recognition, product discrepancy and inversion are equivalent at polynomial budgets | Proved | Fixed group family as on p. 7, classical nonuniform | [pp. 8–10](construction.pdf#page=8) | Exact Fourier identities on 16 and 310 sets, all characters at k = 2, 6 | Keep |
| High-probability exact character lower bound for each exponent below 1/3 | Proved in the stated oracle model | Uniform random labeling and a single current-width affine-combination oracle | [pp. 11–12](construction.pdf#page=11) | Per-trial cost is of order L S² / 2ᵏ with S = 2^(θk), L = 2^(bk), θ < b < 1−2θ | Keep separate from ordinary code |
| Hash collision resistance or suitable commitment binding implies one-wayness | Conditional | Exact updates and digest width, setup requirements | [pp. 2–6](construction.pdf#page=4) | All 256 maps at k = 2 checked for the update dichotomy, all translated challenges on toy presentations | Keep with converse |
| The order and group axioms alone imply security | Refuted | None | [p. 13](construction.pdf#page=13) | Ordinary field coordinates give a one-bit character | Reject |
| A small secure implementation follows from an established independent assumption | Unresolved | Requires an actual efficient family | [p. 14](construction.pdf#page=14) | Table access differs from public program access | Open |
| Physical signed balance holds for the compiled permutation | Unresolved | Requires an indexing matching the actual sign and record functions | [p. 14](construction.pdf#page=14) | The visible coordinate affects the last hidden bit | Open |

The source comparison uses the [linearly homomorphic commitment definition on p. 28 of Faonio, Nielsen and Venturi](https://www.sciencedirect.com/science/article/pii/S0304397516306119/pdf#page=6), the [product-free set question in Gowers](https://arxiv.org/abs/0710.3877), and the [Fourier identity in the proof of Theorem 2.2 of Hatami, Hatami and Lovett](https://cseweb.ucsd.edu/~slovett/files/survey-higher_order_fourier.pdf#page=11). No external security implication is invoked.

## Reproduction and limits

Base commit 33810ef56aab5bf147e8f9d96dc4f1376206af8e. Run in this directory with Python 3.14.4 and its standard library. The test parameters are deterministic. There are no seeds or third-party Python packages.

    python3 -B check.py > results.jsonl
    mkdir -p /tmp/bp25
    latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/tmp/bp25 construction.tex
    cp /tmp/bp25/construction.pdf .

The [19 records](results.jsonl) cover zero and the binary basis for s = 3, 9, 27, 81, 243, 729, 2187, all 64 and 262,144 start-word pairs for s = 3, 9, both updates and all randomization choices at those widths, and interleaving at lengths 6, 9, 12. The larger triple check takes every prefix of the integer names, both halves of each nontrivial binary character, and both halves of every nonzero linear test on the raw names, removing duplicates. Only the k = 2 triple check exhausts all sets. All examples use transparent label changes. Finite checks address functionality and the equations only. No sampler, manuscript, map or earlier experiment was modified.

## Files added

[plan.md](plan.md) · [construction.tex](construction.tex) · [preamble.tex](preamble.tex) · [construction.pdf](construction.pdf) · [check.py](check.py) · [results.jsonl](results.jsonl) · [report.md](report.md)
