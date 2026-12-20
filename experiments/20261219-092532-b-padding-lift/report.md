# Stationary B, compact point swaps and reversible circuits

[Proof and constructions, 14 pages](proof.pdf) · [Source](proof.tex) · [Protocol](plan.md) · [File inventory](changed-files.md)

**Verdict.** Keep the one-walk compiler and the guarded path construction for review. The worst-case reduction is proved for the new padded release. Quantitative B remains conjectural. The exact logical simulation passes the finite checks. The uniform midpoint bound rules out a general claim that decomposability keeps every prefix of a shuffled expansion compact.

## What B buys

Use ordinary positive Toffolis, rightmost gate first, d = n × binom(n−1,2). At length M hold with probability 1/2, else redraw a uniform nonwrapping window of four from all ordered quadruples of equal product including self. Use iid uniform starting words and no noise. B publishes the old word X, a uniform window I and the full result of T steps, with or without one extra initial redraw at I. The proposed parameters are even n ≥ 26, M = 2n⁴+5 and T = M³.

For an arbitrary m-gate W, choose an independent uniform insertion position and fill the other M−m slots with iid pads P,Q. Release the full executable word P⁻¹ Kᵀ(P W Q) Q⁻¹ with cuts public. Every choice computes W. A test distinguishing the releases of W and W′ differing by one four-gate rewrite gives a test in B with exactly the original gap divided by

    d^m (M−3)/(M−m+1).

The position comes from the public index, so the loss is d⁴ for m=4. The gain over the [previous two-assumption proposal](../20261218-135317-exposed-stationary/proof.pdf) is that no first-letter assumption A enters. The cost is exponential in the length inserted. A polynomial increase of n absorbs this cost and the exponential Boolean hybrid count if B has gap at most 2^(−n^γ) for fixed 0 < γ < 1 and the [earlier Boolean path argument](../20261218-110716-four-gate-hybrids/proof.pdf) holds. The latter is pending independent review. This implication gives no hardness reduction from a standard worst-case problem, and no same-size bound for the unpadded walk from every start.

**First open lemma.** Given two iid representatives of one random window class with the common exterior exposed, predict which one generated a single complete final word. The best advantage over a fair guess lies between half and all of the B gap, allowing polynomial reduction overhead. Prove a computational upper bound at the scale of equation (2) on page 3. A statistical proof at that scale would imply NP = coNP under the Boolean path argument, by common-output certificates. The earlier entropy estimate only gives O(√(ln d)/M) at cubic time.

## How much of the walk lifts

The original logical group is the symmetric group on 2^k points. Every logical transposition has a code on data, selectors and spare registers. It acts on the selected slice, fixes inactive states and restores dirty registers. This handles odd logical prefixes. A Toffoli with k−3 free bits expands into 2^(k−3) swaps. Its prefixes are products of at most k−2 binary subtrees. Merging at a binary carry costs polynomially many local edits. These swaps are Hamming neighbors, consecutive integers for a least-significant target. Different gates can have different targets. The walk uses arbitrary point transpositions.

The path argument uses the earlier ordered-products, labels and fixed-length padding lemmas. Pages 5–11 derive affine transport, the shared-endpoint and disjoint Hurwitz relations, transport through a compact guarded Toffoli, and prefix updates. Every logical bounded equal-product replacement has a path in the native graph under these dependencies. No claim concerns arbitrary representations of succinct permutations or separately exposed unrandomized cuts.

For a logical walk of h attempts on the expansion of a gates there are at most 5h exceptional positions. Every untouched interval in a gate has the form D_l⁻¹ D_j for compact prefixes D. [logical.py](logical.py) implements the exact logical finite-time kernel with uniform admissible lengths from 3,4,5 and the same lazy coin. Its dictionary can emit guarded Toffoli blocks. It does not sample the native K transition law or generate the full four-slot path. At a uniformly shuffled doubled gate, the midpoint usually needs exponentially many gates by the count on page 13. The counting argument is specific to one uniform Hurwitz orbit. Global fixed-length identity sampling remains separate.

## Evidence and scope

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Padded worst-case edge to average B | Proved | One exposed word and index | Theorem 1 | Exact rational coefficients in seven cases | Keep |
| B alone suffices for Boolean iO | Conditional | Quantitative B and earlier path theorem | Section 3 | No independent proof review | Keep conditional |
| Quantitative B is true | Unresolved | Nonuniform polynomial tests | Section 4 | Finite checks do not decide it | Inconclusive |
| Logical edits lift to physical paths | Conditional author proof | Earlier calculus and sufficient slack | Sections 5–9 | Semantic checks and local identities only | Keep for review |
| Sparse simulation of finite logical law | Proved by counting | Bounded windows and explicit initial gate list | Section 10 | Exhaustive completion enumeration | Keep |
| Arbitrary shuffled prefixes stay compact | Refuted for one orbit | Fixed readout, polynomial physical width and length | Section 11 | Small parity counts | Reject |

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Native padded release | Finite-time compiler | Preserves every product | No orbit claim | Coefficients and all-state product checks | Keep conditional |
| Sparse logical heat bath | Finite-time from specified expansion | Yes | Possible, a four-slot identity can change support | All ranks through length 5 at N=2,3,4 | Keep |

[check.py](check.py) and [raw checks](results.jsonl) cover the signed reduction, pivot and orientation choices, 784 ordered pairs of swaps at k=3, 748,032 assignments for gate transport and 8,191 carries. The logical tests compare all 9,701 words through length five against independently evaluated permutations. The identity totals and weighted support partition counts are 27 and 4 at S3 length 4, 120 and 13 at S4 length 4, and 3,936 and 17 at S4 length 6. Exhaustive agreement by word determines all word statistics on these complete windows. There is one transposition on two points. Odd lengths cannot give logical identity, the empty word gives identity and length two requires a doubled swap. Native Toffoli identity words can have odd length.

[Logical checks](logical.jsonl) use 128 attempts for seeds 19001, 19002 and 19003. At k=128, the expansion has 2^127 logical gates. The final dictionaries have 155, 224 and 189 exceptions. At k=4,6 the program emits the final physical blocks and verifies 104,448 block assignments including all dirty work states. Full physical lists at k=64,128 were not materialized. No data estimate mixing, general security or asymptotic hardness.

## Reproduce

Base f6918c46e048339aa330fb67e978da69df5bcb6e. Use Python 3.14.4 with the standard library only. PDF built with pdfTeX 1.40.28 from TeX Live 2025/Debian. Run here.

```sh
python3 -B check.py > results.jsonl
python3 -B logical.py > logical.jsonl
mkdir -p /tmp/b-lift-1219
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/b-lift-1219 proof.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/b-lift-1219 proof.tex
cp /tmp/b-lift-1219/proof.pdf proof.pdf
```

Both Python outputs reproduced byte for byte. This standalone study has no map or manuscript integration. Its conditional claims require independent review.
