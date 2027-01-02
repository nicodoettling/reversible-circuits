# Manuscript review of 1 January 2027

[Read the paper](../../papers/transposition_identity_samplers/main.pdf) · [Reading guide](../../papers/transposition_identity_samplers/README.md) · [Finite checks](../../experiments/20270101-elementary-proof-checks/report.md) · [Source comparisons](../project-map/manuscript-2027-01-01-sources.json) · [Changed files](files.md)

## Reading the revised paper

The [introduction](../../papers/transposition_identity_samplers/main.pdf#page=1) begins with the public key in the encryption scheme of [Sahai and Waters, pp. 476 and 479](https://luca-giuzzi.unibs.it/corsi/Support/papers-cryptography/p475-sahai.pdf#page=2). An observer can read the code, so agreement on every input alone cannot justify substituting one program for another in the security proof. This motivates the guarantee of [Barak et al., Definition 7.1](https://www.boazbarak.org/Papers/obfuscate.pdf#page=35). The sender must run the published code, which makes the cost of evaluation relevant.

The [group key exchange example](../../papers/transposition_identity_samplers/main.pdf#page=2) from [Boneh and Zhandry, Construction 1](https://www.iacr.org/archive/crypto2014/86160128/86160128.pdf#page=11) explains why the cost of each evaluation matters. The history of obfuscation constructions leads to the concrete efficiency question in [Jain, Lin and Sahai, §1.4](https://ems.press/content/book-chapter-files/33314#page=8). [Canetti et al., §1.1.4](https://opencryptology.org/2024/006/versions/20240114T061341Z.pdf#page=10) ask whether randomizing small parts of a reversible circuit can randomize the entire circuit. The paper studies this question for replacements that keep the number of gates fixed. Sampling a short block implements one step. The comparison is between repeating these steps until the circuit is nearly uniform and sampling the entire circuit directly.

The [cost discussion](../../papers/transposition_identity_samplers/main.pdf#page=5) separates the steps taken by the publisher from the extra gates each user runs to accommodate padding. The present compiler is conditional on Assumption B. The [comparison of assumptions](../../papers/transposition_identity_samplers/main.pdf#page=226) explains the gap between the known constructions and a proof of security for the Toffoli walk.

The [sampling problem](../../papers/transposition_identity_samplers/main.pdf#page=2) fixes both length and product. For a shortest word, the final cycles specify which labels interact. The tree bijection of Goulden and Yong allows us to sample the word on each cycle. With extra gates, cycles can join and later split. Even for the identity the sampler must choose the components and the word within each component.

In the [four-gate example](../../papers/transposition_identity_samplers/main.pdf#page=3), the connected sampler of Duchi, Poulalhon and Schaeffer covers 24 of the 27 identity words on three labels. Sampling two independent uniform gates and undoing them gives nine words. Six of these connect the three labels. Thus the two procedures give connectivity probabilities $1$ and $2/3$, respectively. Under uniform sampling the probability is $24/27=8/9$. The second procedure also misses $(a,a,b,b)$ even though it produces $(a,b,b,a)$. The [construction in §36](../../papers/transposition_identity_samplers/main.pdf#page=176) uses these counts to explain how to choose the labels. When $N=2^n$ and $m=n$ is even, independent uniform trials take exponential time on average, while our sampler takes expected polynomial time in $n$. The construction only generates the labels used by the word. The proof of the parity condition is in §2.

The three introduction subsections cover direct sampling, local rewriting and computational hiding. Each gives the motivating question, relevant earlier work, the gap and the central idea of the result. One **Organization** paragraph on [page 5](../../papers/transposition_identity_samplers/main.pdf#page=5) closes it. The five parts proceed from sampling at a prescribed product to mixing by local rewrites, limits on the number of changed gates, the cost of operating on an encoding, and the computational question for compact circuits. The transitions explain why each change of model is needed. The compact experiment returns to the comparison between copying and resampling. The conclusion returns to the circuit followed by its inverse. The [companion guide](../../papers/transposition_identity_samplers/README.md) holds the subject-by-subject reading routes.

The first editorial pass replaced some arguments and expanded the background. The subsequent narrative pass revised the main file and 48 included files, and removed a stand-alone reading guide from the paper. A comparison between those two drafts found identical text in all 234 numbered statements, all 212 proof environments and 910 displayed equations outside the introduction. Section and theorem numbers retain their original order. The part numbers changed. The document is a full research manuscript with proofs and open questions.

The [plan](plan.md) records the intended audience. The paper assumes ordinary algorithms, finite probability, basic calculus and linear algebra. The [notation sheet](../../papers/transposition_identity_samplers/main.pdf#page=357), [46-entry glossary](../../papers/transposition_identity_samplers/main.pdf#page=358) and [linked contents](../../papers/transposition_identity_samplers/main.pdf#page=362) are collected at the back. The glossary distinguishes different uses of “lift”, “reversible” and “witness”.

## Explaining the main ideas

The explanatory pass revisited all 54 sections, the notation sheet and the glossary. Three papers informed the exposition.

* In [Shuffling Cards and Stopping Times](https://www.stat.berkeley.edu/~aldous/Papers/shuffling.pdf), Aldous and Diaconis give the reader a shuffle to follow. The [example on page 5](../../papers/transposition_identity_samplers/main.pdf#page=5) uses three two-gate words to illustrate a single step of the pair walk. With a fresh sample, three of the nine ordered pairs match. The [two tables on page 9](../../papers/transposition_identity_samplers/main.pdf#page=9) make this count visible in the calculation of total variation.
* [Functional Encryption](https://iacr.org/archive/tcc2011/65970250/65970250.pdf) by Boneh, Sahai and Waters introduces what a participant should be able to learn. The comparison in [§42](../../papers/transposition_identity_samplers/main.pdf#page=216) specifies the public data and the task in each of three experiments.
* [On the (Im)possibility of Obfuscating Programs](https://www.boazbarak.org/Papers/obfuscate.pdf) by Barak and coauthors starts with an informal goal and examines the consequences of making it precise. Our [§53](../../papers/transposition_identity_samplers/main.pdf#page=233) gives the observer's question before the quantifiers. The roles of matching a chosen word and comparing a sequence of edits explain the accuracy required of B.

The paper also works through two lists with four and five possible spanning trees in [§32](../../papers/transposition_identity_samplers/main.pdf#page=148). This explains why sampling a word together with a tree gives the wrong weights. In [§36](../../papers/transposition_identity_samplers/main.pdf#page=178) the reader can count the 48 connected and 24 separated choices after deleting a label. The [wire record example](../../papers/transposition_identity_samplers/main.pdf#page=261) shows two global orders consistent with the very same local observations.

Compared with the 343-page draft at the start of the explanatory pass, the main source and 78 included files changed. That pass kept the bibliography unchanged. At the end of that pass, all 234 numbered statements and 297 numbered equations matched that draft verbatim. The revisions add six unnumbered displays, separate steps within the longer proofs and revise the explanations around the mathematics. All 212 proof environments remain. This comparison checks preservation of the claims. It supplies no independent certification of the arguments.

The abstract now asks for a uniform circuit computing a prescribed permutation. It states the short and long ranges for arbitrary permutations and the stronger bound for the identity. The [sampling results](../../papers/transposition_identity_samplers/main.pdf#page=3) include the guarantee for a full cycle. The [conclusion](../../papers/transposition_identity_samplers/main.pdf#page=355) identifies the gap in expected polynomial time for general permutations.

The closing paragraphs of the abstract distinguish the conditional obfuscation result, the implication from average-case hardness on the pairs in [Proposition 53.23](../../papers/transposition_identity_samplers/main.pdf#page=257), and the separate decisional Diffie–Hellman example for gates acting on group elements in [Proposition 53.85](../../papers/transposition_identity_samplers/main.pdf#page=343). The latter does not prove Assumption B. The three-card example follows the definition of stationarity in the introduction.

Section 2 explains how a bound up to constant factors differs from a limiting ratio. The notation edits affect five numbered statements and equation (23.11). They preserve the constants and the ranges in which each bound holds.

The pass on questions and goals reviewed the openings of all 54 sections and revised the main file and 37 included files. Each part now connects the question to the information given to the algorithm or observer, the required output and the cost of obtaining it. The [summary in §40](../../papers/transposition_identity_samplers/main.pdf#page=211) distinguishes changing a gate from changing a digit in a stored representation. The [conclusion](../../papers/transposition_identity_samplers/main.pdf#page=355) returns to the fixed-length question for $m=N-c(g)+2h$. All 234 numbered statements, 212 proof environments and 297 numbered equations match the preceding 361-page draft verbatim.

The preceding terminology review followed the paper in reading order. Both the [abstract](../../papers/transposition_identity_samplers/main.pdf#page=1) and the [sampling example](../../papers/transposition_identity_samplers/main.pdf#page=3) describe what the gate does before introducing the name or notation for a transposition. We kept *cycle*, *product* and *word*. We clarified terms such as *parity class*, *size bias* and *braid* where they first matter. The two pages of the glossary now include transpositions, Toffoli gates and braids. The main source and 18 included files changed. The 234 numbered statements, 212 proof environments, 297 numbered equations, 614 unnumbered displays and 714 equation references match the previous draft.

The previous introduction revision motivated the fixed-length question through the restrictions in earlier sampling results. The four-gate example illustrated why the sampler must choose the components with the correct weights. The two-gate example moved to the hiding question. Exhaustive enumeration verified all 27 words, all nine choices of a two-gate program followed by its inverse, and the probability $1/27$ for each word under the mixture described in §1.2. Compared with the preceding draft, only the introduction changed in the TeX sources. All 26 bibliography entries remain cited and all 627 labels retain their numbers and pages. The numbered statements, proofs and displayed mathematics are unchanged.

The revision that moved the technical details out of the introduction paired each result with the question it answers. The [four-label example](../../papers/transposition_identity_samplers/main.pdf#page=6) explains the cycle count before giving the shortest length. The reader can see why a fixed point contributes no gates at minimum length and can occur twice when two more gates are allowed. Enumeration verified the three shortest words and the longer example. The exact ranges now appear with [sampling](../../papers/transposition_identity_samplers/main.pdf#page=13) and [mixing](../../papers/transposition_identity_samplers/main.pdf#page=34). The [compiler costs](../../papers/transposition_identity_samplers/main.pdf#page=238) follow the release formula.

Across 17 TeX sources we retained all 234 numbered statements, 212 proof environments and 297 numbered equations verbatim. Each of the 714 equation citations remains, with one moved to the cost discussion. The introduction omits two repeated displays whose full definitions remain in §§2 and 53. All 26 cited works remain in the paper. After reflow the reference to Theorem 13.3 landed on the preceding page. A page-break hint now keeps the destination and printed heading together.

On 2 January we introduced reversible circuits alongside the proposal of Canetti and coauthors, clarified the comparison between local rewrites and direct sampling and simplified the wording in §§25 and 53. Only pages 1, 2, 4, 117 and 316 changed in the printed text. All 627 labels stayed on the same pages. All numbered statements, proofs and displayed equations matched the preceding draft.

The subsequent revision on 2 January changed 40 TeX sources. The introduction now develops the mixing question from the distinction between preserving a uniform input and randomizing a particular word. It asks about detecting a single edit only after the two-gate example. The comparison with a one-way function and the application to oblivious transfer now appear in [§50](../../papers/transposition_identity_samplers/main.pdf#page=226). The definitions and counting argument in [§2](../../papers/transposition_identity_samplers/main.pdf#page=6) follow the same example before turning to the walk on words.

The 234 numbered statements, 297 numbered equations, 612 unnumbered displays and 714 equation references match the prior draft. In 212 proof environments only three paragraph headings changed, one in §12 and two in §53. The 627 labels retain their numbers. The preliminaries now start on [page 6](../../papers/transposition_identity_samplers/main.pdf#page=6). Equation [(4.22)](../../papers/transposition_identity_samplers/main.pdf#page=24) moved from page 23 to page 24, and [(33.1)](../../papers/transposition_identity_samplers/main.pdf#page=151) from page 152 to page 151. We checked the corresponding links and preserved the original citation keys for all 26 works.

## What changed in each part

| Sections | Main changes |
|---|---|
| 1–3 | Rewrote the abstract and opening. Separated the walk on permutations from the walk on lists, and the number of labels from the number of wires. Added the three-label calculation of flow and the variance ratio, probability estimates and a short proof of the factorial estimate used later. |
| 4–5 | Explained the recursive choice of old and star gates, the parity class, the rejection budget and the exact fallback. Separated the targets of the other four sampling algorithms. |
| 6–9 | Used pairs to explain Hurwitz moves, support components and legal replacements. Gave the zero-length convention before rejection sampling. Demonstrated the bias caused by choosing only positions that already hold an equal pair. |
| 10–12 | Described the cut before counting boundary words. Restricted the component count vectors to words below the cap. Distinguished typical starts inside a rare set from typical starts overall. Pointed forward to the later polynomial bound at quadratic length. |
| 13–15 | Separated an ideal update from its cost, the comparison paths and the required base length. Distinguished uniform endpoint words from words selected in proportion to occurrences of a gate. Explained the orbit weights and fixed-point calculation. |
| 16–21 | Introduced decks and shared instructions before using their distances. Explained the role of fresh pairs, prescribed schedules, the third deck and the connector count. Kept each sufficient length with its own rate and proof. |
| 22–25 | Distinguished a set of positions from the word spelled at those positions. Made conditioning on the host and the success event explicit. Separated crossing one cap from controlling every cut. |
| 26–31 | Explained length probabilities, the prescribed mean, the two directions of a stack update, the decoding clock and the conditioning of independent component counts. Distinguished the all-endpoint long-length theorem from the shorter base premise. |
| 32–35 | Separated proposal bias, exact correction, and work per proposal. Moved the long calculations for §33 into two source files at their points of use. Explained how to extract a single coefficient without storing a table of every cycle type. |
| 36–39 | Added a two-gate example and unpacked the decoration counts, label-removal recurrence, bit operations, persistent cursor and forest readout. Distinguished editing a displayed word from editing stored instructions. |
| 40–41 | Replaced the long recap with a table of guarantees and costs. Preserved the all-endpoint connectivity argument and the separate assumptions in the two variance comparisons. Defined the different expanding generator model. |
| 42–49 | Compared what an observer receives in the three experiments. Clarified the source, public bijections, hidden faults and separate generation and verification budgets. Kept the one-way-function implication conditional. |
| 50–52 | Explained the workspace of the reversible lift, the meaning of statistical overlap, and which correctness and hiding requirements apply to the different noise models. |
| 53.1–53.10 | Stated the full experiment before its prediction variants. Spelled out the common exponent, ordinary attempts and one additional resampling step. Separated the Boolean compilation argument from the simulation of individual transpositions. |
| 53.11–53.22 | Distinguished sufficient assumptions, equivalent observations, and converses that use B. Explained the time indices, wire records, promise problems, the role of complex time in one estimate and the alternative using two trials. |
| 53.23–53.36 | Clarified the observation retained in each target, count, parity or shortened record. Separated unconditional bounds on restricted observations from the open guarantee for general efficient tests. |
| 53.37–53.50 | Distinguished first proposed location, actual changes, final letter counts and counts of proposed starts. Clarified reference distributions, moduli, spare gates and changes to the number of attempts. |
| 54 and references | Grouped open questions by goal and named the missing implications. Checked the bibliography against citations in the text. Retained all 16 earlier entries and added Sahai and Waters for the encryption example and Barak et al. for the definition of iO. Seven further entries document the applications, previous constructions and efficiency question. The citation to Goulden and Yong brings the total to 26. |

## Alternative proofs and review limits

These are new derivations in this edition of the manuscript. The list identifies what a reviewer should check. It makes no claim of historical priority. Earlier review decisions continue to describe the specific proofs reviewed at the time.

| Argument | How the revision proves it | Critical point for review |
|---|---|---|
| §2 and §13, variance and cuts | Expand a statistic in a symmetric eigenbasis, sum differences along a path and average threshold indicators. | A half hold removes negative eigenvalues. The comparison charges every use of a directed edge, including repeated uses. |
| §4, (4.6)–(4.8) | Remove the last star transposition. Check the derivative of a product of scalar series against the resulting recurrence. | The prefix can omit one leaf only when the endpoint sends the center to that leaf. The singleton has one empty word. |
| §4, (4.11) | Split array functions into the span of single-position tests and its orthogonal complement. Induct by fixing a leaf or each position in turn. | Summing over deleted positions counts each edge of the complete graph exactly its size minus two times. The sign of the permutation supplies the negative eigenvalues. |
| §10, (10.1) | Trace tours of paired edge ends in ordered lists. Delete edges joining different tours. Restore them with a parenthesis encoding. | Increasing-time transpositions compute the inverse product. Returning to the starting label uses the identity hypothesis. The restored pairs cannot alternate on the surviving tour. |
| §10, (10.7) and §15 | Group statistics by the smallest number of positions needed to span them. Bound an eigenvalue by expanding a sum of squares. | A single choice of positions suffices after averaging outside them. Sign symmetry and the parity class contribute the factor of two. |
| §12, (12.2)–(12.3) and §36, (36.1) | Differentiate the component-count series from label removal. Count labeled trees with one distinguished edge and vertex in two ways. Bound a ratio by moments of a bounded random variable. | The published recurrence remains separately cited. The internal derivation relies on the label-removal proof. The labeled coefficient needs the length factorial only. |
| §20, (20.5) | Use the two outer gates of a triple, conditional means, and completion of squares. Print the three small incidence matrices and every elimination coefficient. | Both the factor from the half hold and the possible two occurrences of a pair in neighboring triples enter the comparison. |
| §26, (26.15) | Each transposition preserves every eigenspace of the sum of transpositions. Traces give rational eigenvalues, and the monic integer characteristic polynomial forces integrality. Recover the weights from even counts. | Each individual transposition commutes with the sum. Individual transpositions need not commute with each other. The large matrix is used only in the proof. |
| §32, (32.1) | Follow the product of cycle factors when a transposition splits or joins cycles, then compare coefficients of its derivative. | At one the polynomial selects a single cycle. Keep the distinction between any full cycle and a prescribed one. |
| §33, (33.1), (33.6) and (33.7) | Use functions on ordered tuples, average over reorderings, and compute traces by counting invariant subsets. | Check the projection for a fixed subset of slots, the bound on the second index, the two summation ranges, and the positive identity term in the proof of (33.10). These derivations are in [endpoint_estimates.tex](../../papers/transposition_identity_samplers/sections/endpoint_estimates.tex) and [endpoint_trace.tex](../../papers/transposition_identity_samplers/sections/endpoint_trace.tex). |
| §35, (35.6) | Verify the initial polynomial by shifting rows and columns. Check the one-step recurrence by differentiating a product of power series. Use inclusion and exclusion to justify the final finite difference. | The two determinant shifts select the same terms. The last row has the required form only before the last unit is added. |
| §53 | Expanded the elementary information inequalities, interpolation, and the one-dimensional estimate for markers. Showed how the complex coefficient bound follows by averaging a power series over a circle. | The complex-variable argument remains in the proof that needs its quantitative estimate. The two-trial argument uses a different premise. External and finite dependencies remain identified where used. |


## Equation index

The main paper numbers equations by section in order of appearance. The links below translate citations in earlier notes and project records. Within each row the entries correspond in order. The four intermediate formulas in §33 first appeared during this review. In §37 the former (LCu.10) appears second in the proof. The last two rows cover the former running numbers in the compact-circuit sections.

| Earlier identifier | Current number in the paper |
|---|---|
| (RR.1)–(RR.28) | [(4.1)](../../papers/transposition_identity_samplers/main.pdf#page=15)–[(4.28)](../../papers/transposition_identity_samplers/main.pdf#page=26) |
| (CB.1)–(CB.8) | [(10.1)](../../papers/transposition_identity_samplers/main.pdf#page=35)–[(10.8)](../../papers/transposition_identity_samplers/main.pdf#page=42) |
| (RC.1)–(RC.7) | [(11.1)](../../papers/transposition_identity_samplers/main.pdf#page=43)–[(11.7)](../../papers/transposition_identity_samplers/main.pdf#page=44) |
| (SC.1)–(SC.6) | [(12.1)](../../papers/transposition_identity_samplers/main.pdf#page=45)–[(12.6)](../../papers/transposition_identity_samplers/main.pdf#page=47) |
| (GW.1)–(GW.4) | [(13.1)](../../papers/transposition_identity_samplers/main.pdf#page=48)–[(13.4)](../../papers/transposition_identity_samplers/main.pdf#page=50) |
| (EB.1)–(EB.5) | [(14.1)](../../papers/transposition_identity_samplers/main.pdf#page=51)–[(14.5)](../../papers/transposition_identity_samplers/main.pdf#page=54) |
| (QD.1)–(QD.5) | [(15.1)](../../papers/transposition_identity_samplers/main.pdf#page=54)–[(15.5)](../../papers/transposition_identity_samplers/main.pdf#page=57) |
| (DM.1)–(DM.10) | [(16.1)](../../papers/transposition_identity_samplers/main.pdf#page=58)–[(16.10)](../../papers/transposition_identity_samplers/main.pdf#page=62) |
| (RS.1)–(RS.5) | [(17.1)](../../papers/transposition_identity_samplers/main.pdf#page=63)–[(17.5)](../../papers/transposition_identity_samplers/main.pdf#page=64) |
| (SS.1)–(SS.4) | [(18.1)](../../papers/transposition_identity_samplers/main.pdf#page=65)–[(18.4)](../../papers/transposition_identity_samplers/main.pdf#page=66) |
| (MF.1)–(MF.10) | [(19.1)](../../papers/transposition_identity_samplers/main.pdf#page=67)–[(19.10)](../../papers/transposition_identity_samplers/main.pdf#page=70) |
| (OM.1)–(OM.8) | [(20.1)](../../papers/transposition_identity_samplers/main.pdf#page=70)–[(20.8)](../../papers/transposition_identity_samplers/main.pdf#page=75) |
| (LC.1)–(LC.8) | [(21.1)](../../papers/transposition_identity_samplers/main.pdf#page=76)–[(21.8)](../../papers/transposition_identity_samplers/main.pdf#page=84) |
| (EX.1)–(EX.9) | [(22.1)](../../papers/transposition_identity_samplers/main.pdf#page=86)–[(22.9)](../../papers/transposition_identity_samplers/main.pdf#page=94) |
| (UP.1)–(UP.15) | [(23.1)](../../papers/transposition_identity_samplers/main.pdf#page=96)–[(23.15)](../../papers/transposition_identity_samplers/main.pdf#page=102) |
| (MW.1)–(MW.9) | [(24.1)](../../papers/transposition_identity_samplers/main.pdf#page=103)–[(24.9)](../../papers/transposition_identity_samplers/main.pdf#page=110) |
| (TJ.1)–(TJ.7) | [(25.1)](../../papers/transposition_identity_samplers/main.pdf#page=111)–[(25.7)](../../papers/transposition_identity_samplers/main.pdf#page=116) |
| (LR.1)–(LR.15) | [(26.1)](../../papers/transposition_identity_samplers/main.pdf#page=118)–[(26.15)](../../papers/transposition_identity_samplers/main.pdf#page=125) |
| (LE.1)–(LE.9) | [(27.1)](../../papers/transposition_identity_samplers/main.pdf#page=128)–[(27.9)](../../papers/transposition_identity_samplers/main.pdf#page=132) |
| (CP.1)–(CP.5) | [(28.1)](../../papers/transposition_identity_samplers/main.pdf#page=133)–[(28.5)](../../papers/transposition_identity_samplers/main.pdf#page=137) |
| (SP.1)–(SP.6) | [(30.1)](../../papers/transposition_identity_samplers/main.pdf#page=141)–[(30.6)](../../papers/transposition_identity_samplers/main.pdf#page=143) |
| (LL.1)–(LL.4) | [(31.1)](../../papers/transposition_identity_samplers/main.pdf#page=145)–[(31.4)](../../papers/transposition_identity_samplers/main.pdf#page=146) |
| (TC.1)–(TC.5) | [(32.1)](../../papers/transposition_identity_samplers/main.pdf#page=148)–[(32.5)](../../papers/transposition_identity_samplers/main.pdf#page=150) |
| (FR.1) | [(33.1)](../../papers/transposition_identity_samplers/main.pdf#page=151) |
| (FR.a) | [(33.2)](../../papers/transposition_identity_samplers/main.pdf#page=152) |
| (FR.2)–(FR.6) | [(33.3)](../../papers/transposition_identity_samplers/main.pdf#page=154)–[(33.7)](../../papers/transposition_identity_samplers/main.pdf#page=160) |
| (FR.b) | [(33.8)](../../papers/transposition_identity_samplers/main.pdf#page=160) |
| (FR.c) | [(33.9)](../../papers/transposition_identity_samplers/main.pdf#page=160) |
| (FR.d) | [(33.10)](../../papers/transposition_identity_samplers/main.pdf#page=161) |
| (FR.7) | [(33.11)](../../papers/transposition_identity_samplers/main.pdf#page=163) |
| (FB.1)–(FB.4) | [(34.1)](../../papers/transposition_identity_samplers/main.pdf#page=165)–[(34.4)](../../papers/transposition_identity_samplers/main.pdf#page=167) |
| (LW.1)–(LW.7) | [(35.1)](../../papers/transposition_identity_samplers/main.pdf#page=167)–[(35.7)](../../papers/transposition_identity_samplers/main.pdf#page=173) |
| (AL.1)–(AL.7) | [(36.1)](../../papers/transposition_identity_samplers/main.pdf#page=178)–[(36.7)](../../papers/transposition_identity_samplers/main.pdf#page=185) |
| (LCu.1) | [(37.1)](../../papers/transposition_identity_samplers/main.pdf#page=186) |
| (LCu.10) | [(37.2)](../../papers/transposition_identity_samplers/main.pdf#page=187) |
| (LCu.2)–(LCu.9) | [(37.3)](../../papers/transposition_identity_samplers/main.pdf#page=188)–[(37.10)](../../papers/transposition_identity_samplers/main.pdf#page=194) |
| (LCu.11) | [(37.11)](../../papers/transposition_identity_samplers/main.pdf#page=196) |
| (IC.1)–(IC.7) | [(38.1)](../../papers/transposition_identity_samplers/main.pdf#page=198)–[(38.7)](../../papers/transposition_identity_samplers/main.pdf#page=202) |
| (FS.1)–(FS.6) | [(39.1)](../../papers/transposition_identity_samplers/main.pdf#page=204)–[(39.6)](../../papers/transposition_identity_samplers/main.pdf#page=208) |
| (1)–(2) | [(45.1)](../../papers/transposition_identity_samplers/main.pdf#page=220)–[(45.2)](../../papers/transposition_identity_samplers/main.pdf#page=220) |
| (3)–(52) | [(53.1)](../../papers/transposition_identity_samplers/main.pdf#page=234)–[(53.50)](../../papers/transposition_identity_samplers/main.pdf#page=351) |

## How to verify the edition

Run the following from the repository root. The [build audit](audit.py) uses a temporary directory and the Git objects for the starting revision. The three counting scripts use the Python standard library. The [experiment report](../../experiments/20270101-elementary-proof-checks/report.md) records the exact ranges, observed mistakes and corrections.

```sh
make -C papers/transposition_identity_samplers
python3 -B notes/20270101-manuscript-review/audit.py
cd experiments/20270101-elementary-proof-checks
python3 -B check.py | cmp - results.jsonl
python3 -B counts.py | cmp - counts.jsonl
python3 -B stars.py | cmp - stars.jsonl
```

The [audit output](audit.json) covers a clean build of the main source, its compatibility entry point, the separate supplement and a copy of the previous main source from Git. Both current names distribute byte-identical PDFs. An isolated build gives the same rendered text. The main text grew from 310 to 363 pages, including the contents, notation and intermediate calculations. The ten-page experimental supplement now cites equations (4.22)–(4.26) in the main manuscript. Its experimental results are unchanged.

* All 54 numbered sections and 234 numbered statements retain their sequence. All 365 original reference keys remain. The original 241 manual tags and 52 automatically numbered equations are accounted for in order, together with the four additions in §33. The check compares all 297 equation numbers with the section and position in the expanded source. The renumbering pass retained all 710 equation citations. The explanatory revision added four pointers to formulas and changed the glossary entry for negligible error to point directly to Assumption B. The new cost comparison cites (53.5), bringing the total to 714 equation citations.
* In the revised edition, all 627 labeled destinations lead to the page recorded by LaTeX. The audit also checked 486 contents entries and 61 local file links. A separate comparison with the printed PDF text located 229 section and subsection numbers, 234 numbered statements and 297 equation numbers on their respective pages. The clean builds emitted no unresolved references or box warnings. The opening, organization paragraph, contents, several long displays and selected section breaks also received a visual check.
* The statement comparison included text and mathematics. Clarifications include the empty prefix, a singleton space, the range of a probability, the inverse of a public bijection, and which labels are already fixed when extracting a coefficient. No change in the claimed security experiment, quantitative conclusion or scientific status is intended.
* The [map receipt](../project-map/integration-2027-01-01-manuscript.md) distinguishes historical verdicts, present descriptions and remaining discovery work. The [file inventory](files.md) records the cleanup as well as the new material. Five old intermediate TeX files were removed from the paper directory. The old source and PDF names still work. The supplement has its own build dependencies. Frozen experiment folders and sampler implementations are unchanged.

## What still needs review

The finite calculations check identities, small examples and transcription. They do not prove an asymptotic statement. In particular, the tests of §36 check counts. The two directions of its bijection and the bit-cost analysis still require independent review. The highest priorities among the new derivations are the tour reconstruction in §10, the centering and trace argument in §33, and the coefficient comparison in §35. The earlier proofs remain available at the [starting revision](https://github.com/nicodoettling/reversible-circuits/tree/099cebe951ad3889e746ccd82e2846e9e7b1fe4b/papers/transposition_identity_samplers).

Some arguments still need specialist input. The paper explains the specific calculation where it is used, retains attributions for outside results and separates the hypotheses needed in applications. This pass did not reverify the external literature or rerun the archived campaigns. The original security assumption B remains open. The proposed implication to obfuscation is conditional and its compiler proof awaits independent review. Evidence for a restricted observation leaves the general experiment unresolved.
