# Main manuscript review, 1 January 2027

[Manuscript](../../papers/transposition_identity_samplers/main.pdf) · [Reader's guide and review limits](../20270101-manuscript-review/report.md) · [Source comparisons](manuscript-2027-01-01-sources.json) · [Finite checks](../../experiments/20270101-elementary-proof-checks/report.md) · [File list](../20270101-manuscript-review/files.md)

## Scope and evidence

This review started at `099cebe951ad3889e746ccd82e2846e9e7b1fe4b`. It covered the main document in reading order, including its bibliography, the proof changes listed in the review, the revised material in both project guides and the affected map entries. It also checked the supplement build and local links. The supplement and older experiment reports retain their original scope.

The initial validation found eight source files whose contents differed from the previous catalogue. Seven records depended on those files. The eight earlier fingerprints all match the files at `5e207f6e5ae574408d40bd44ab88bfda3ae3e382`. The comparisons with the starting revision cover changes in terminology, the cap on rejection sampling in §4 and the reference to subsequent work on quadratic length. The extra rejection error fits within the existing allowance. For each of these eight sources, the comparison file has a `before_review` field distinct from this edition's review. No historical decision was reassigned to a new result.

The comparison file records the earlier catalogue fingerprint, the starting Git fingerprint, the new fingerprint and a reading note for each of the 65 revised mapped files, including the bibliography. Another two rows register the new calculations in §33. The notation sheet and glossary have no independent claims. The follow-up narrative revision changes the part divisions, places the organization paragraph at the end of the introduction, and connects the two-gate example to the compact experiment. All 234 statement environments match the first editorial draft. The 39 mapped inputs touched again in that pass have updated fingerprints and reading notes. No claim status changed. The [build audit](../20270101-manuscript-review/audit.json) checks inclusion and numbering across the full paper.

## Final explanatory pass

The earlier 355-page edition expands worked examples and explains intermediate steps across the five parts. The [review](../20270101-manuscript-review/report.md#explaining-the-main-ideas) identifies the writing models and the comparison with the preceding 343-page draft. We refreshed the fingerprints and reading notes of all 66 mapped manuscript inputs that changed in this pass. All checked locators still occur. The 234 statement environments, 297 numbered formulas and their order were unchanged during this pass. Every claim retains its previous status and dependencies.

## Abstract and asymptotic notation

The abstract now opens with the sampling problem and the separation between direct generation and local rewriting. The introduction retains the card example. The comparison with the preceding draft checked all 15 mapped sources with new notation. The changes within numbered statements in §§10, 22, 24, 27 and 31 and within equation (23.11) preserve the bounds. In particular, §27 retains the limiting constant in the length hypothesis. The statement of Assumption B is unchanged.

## Opening and citations

The subsequent revision to the opening adds one reference to [Barak et al.](https://www.boazbarak.org/Papers/obfuscate.pdf#page=35). Definition 7.1 supplies the indistinguishability goal and Proposition 7.2 the exhaustive search example. The comparison also checked the local mixing proposal and the use of random identity generators against §§1.1 and 5.1 of [Canetti et al.](https://opencryptology.org/2024/006/versions/20240114T061341Z.pdf). The introduction describes our fixed-length model separately. These citations supply context only. The previous 16 entries retain their keys and text, and move up one number. The `references` row in the [source comparisons](manuscript-2027-01-01-sources.json) records the old and new hashes. No claim uses that source as a premise. No status, version, verdict, dependency, exclusion or priority changes in this follow-up.

The next revision uses the encryption example in [Sahai and Waters, STOC 2014, pp. 476 and 479](https://luca-giuzzi.unibs.it/corsi/Support/papers-cryptography/p475-sahai.pdf#page=2). The version of the program used in the proof lacks one secret value at a point the program never queries. The text explains why iO is useful, why uniform sampling would suffice, and how the statistical mechanics interpretation motivates our local step. The example of exhaustive search is gone. The reference to Barak et al. now cites Definition 7.1 alone. The 16 earlier entries are unchanged. The bibliography goes from hash 2406de35b12b8d314d54246946fbe328ab0035a87a7880fe46ffed0b837abff0 to 39db1ce37007414a01413b0b0df070b91d2a8d0551d4ea0b9bfe4c1972027d04. The other changes to the first section are expository. No premise, theorem, proof or status changes.

## Applications, constructions and costs

The preceding 358-page edition follows the public program from setup to evaluation in [Boneh and Zhandry, Construction 1 and Theorem 2](https://www.iacr.org/archive/crypto2014/86160128/86160128.pdf#page=11). For the history of iO, the new references cover [Garg et al., §§1 and 3](https://eprint.iacr.org/2013/451), the functional encryption results of [Bitansky and Vaikuntanathan](https://opencryptology.org/2015/163) and [Ananth and Jain](https://opencryptology.org/2015/173), and [Jain, Lin and Sahai, Theorem 1.1 and §1.2](https://arxiv.org/pdf/2008.09317#page=3). The [follow-up](https://opencryptology.org/2021/1334) removes the learning with errors assumption and changes the pairing assumption. Their [ICM survey, §1.4](https://ems.press/content/book-chapter-files/33314#page=8) motivates the question of concrete efficiency.

These seven background references bring the bibliography to 25 entries. Its hash changes from 39db1ce37007414a01413b0b0df070b91d2a8d0551d4ea0b9bfe4c1972027d04 to ddc56238e1aad68350117f3ceb4f7d5bd204d5ff9c8bc1f31cb266a69aa24c91. Section 1 explains why a direct sampler for a block would implement a step of the walk. It separates the walk length from the length of the released circuit. We checked the count of 2M − m gates against (53.5) and the parameters against Theorems 53.6 and 53.7. At n = 26, M = 913,957 gives M³ = 763,444,182,985,878,493 steps. This illustrates the cost of the stated schedule and gives no security estimate. The current guide links and the pointer to Question 53.34 follow the new pagination. The scientific claims, dependencies and priorities are unchanged.

## Sampling terminology

In the 359-page edition we use “sample” for selecting a random value, “resample” for repeating the operation, and “distribution” for the probabilities assigned to possible values. The three remaining uses of “draw” and “drawn” refer to graphical representations. The glossary, the explanation of iid variables and the two public lists in the hiding experiment use the same terminology as the proofs.

We checked terminology changes across 70 section files, including the new wording of the resampling step and the distinction between a sample and its distribution. The displayed equations retain their numbers. The text now names the existing operators and samples explicitly in two additional places. The comparison file and catalogue update 61 source fingerprints. The 73 affected records, including descendants, retain their earlier versions, evidence scope, status, assumptions, dependencies and priority. The review covered the differences in the prose and the corresponding notation. It did not repeat the proof audits or change any sampling algorithms.

## The size of the identity set

The [sampling result on page 3](../../papers/transposition_identity_samplers/main.pdf#page=3) treats full cycles and the identity together as special cases of a prescribed product. The identity sampler in Theorem 36.1 uses expected bit time polynomial in $m$ and $\log N$ at every even length. The earlier argument that a prefix of length $m-1$ has at most one completion gave a **lower bound** of $d_N=\binom N2$ on the expected number of independent uniform trials. This is exact at $m=2$ but does not show that rejection takes superpolynomial time in $N,m$.

For even $2\le m\le N$, reversing any first half gives at least $d_N^{m/2}$ distinct identity words. The active-label argument from §36 gives an upper bound of $\binom Nm d_m^m$ since each word uses at most $m$ labels. A word using fewer labels can be counted more than once. Dividing by $d_N^m$ and using $\binom Nm\le N^m$ and $d_m/d_N\le(m/N)^2$ gives success probability at most $(m^2/N)^m$ per trial. With $m=n$ even and $N=2^n$, the reciprocal is at least $2^{n^2-2n\log_2 n}$. The enumeration and rejection bounds concern these two procedures only. Both counting bounds agree at $m=2$, including $N=2$. At $m=N$ the upper bound allows all words. The count comparison excludes the empty word and does not apply when $m>N$.

We checked terminology changes in the main file and 40 sections. A gate that exchanges two states is a transposition. An interchange of circuit positions can be a different operation. The catalogue and comparison file update 32 source fingerprints. The 70 affected records and descendants keep their versions, dependencies, priority and review status. We verified the new counting argument, checked its link to Theorem 36.1 and compared the revised terminology with the corresponding operations. No algorithm or numbered result changed.

## Sampling transposition factorizations

[Section 1.1](../../papers/transposition_identity_samplers/main.pdf#page=2) explains what earlier sampling methods achieve at the shortest length. A shortest word only joins cycles, so the sets of labels in distinct final cycles never interact. Each tuple of shortest cycle words admits the same number of interleavings. Applying [Goulden and Yong, Theorem 1.1](https://arxiv.org/pdf/math/0106039#page=2) and the [inverse in §3](https://arxiv.org/pdf/math/0106039#page=6) separately to the nontrivial cycles therefore suffices for arbitrary permutations at minimum length. Fixed points contribute empty words. The [published version](https://www-users.cse.umn.edu/~reiner/Classes/Math8680Fall2014Papers/GouldenYong.pdf#page=1) also applies the rightmost transposition first.

[Duchi, Poulalhon and Schaeffer, Corollary 2](https://www.irif.fr/~poulalho/Articles/DuPoSc13.pdf#page=10) samples connected identity words at length $2N-2$. Reversing the product in their convention preserves the identity since every transposition is its own inverse. For $N=3$ and $m=4$, each of the 27 prefixes of length three has exactly one completion, since an odd permutation of three labels is a transposition. Only the three constant words leave a label isolated. This gives the probabilities used in §1.1 and [the counting argument in §36](../../papers/transposition_identity_samplers/main.pdf#page=176).

[Section 32.1](../../papers/transposition_identity_samplers/main.pdf#page=148) distinguishes the asymptotically uniform full-cycle sampler for fixed $h$ in [Féray, Louf and Thévenin, Corollary 1.2](https://arxiv.org/pdf/2105.03284#page=3) from the exact variant of a different construction discussed in [Remark 1.3](https://arxiv.org/pdf/2105.03284#page=4). Reversing the sequence translates their order of application to ours. For the identity, the pure maps of [Chapuy, Louf and Walsh, Definition 1.3 and (10)](https://arxiv.org/pdf/2206.11315#page=5) encode ordered identity words. Their [Theorem 1.5](https://arxiv.org/pdf/2206.11315#page=6) makes the largest component sublinear in probability for even $m\sim 2\theta N$ with fixed $\theta>1$, so connectivity has probability tending to zero.

Goulden and Yong bring the bibliography to 26 entries. The reference file hash changed from ddc56238e1aad68350117f3ceb4f7d5bd204d5ff9c8bc1f31cb266a69aa24c91 to 888651e9c701f558472bb7a9c9378fee1d13740e654dcf07112f43497f1161d6. The changes concern the introduction, references and reading guides. No algorithm, numbered result, dependency or review status changed.

## Formulating the questions

[Section 1.1](../../papers/transposition_identity_samplers/main.pdf#page=3) gives the sampling question. [Section 2.1](../../papers/transposition_identity_samplers/main.pdf#page=6) gives the formal target and the possible lengths. For $g=(1\,2\,3)$, direct enumeration on three labels gives the three shortest words $(a,b),(b,c),(c,a)$ in the notation of the introduction. For the identity, appending two equal pairs cannot give $(a,b,b,a)$. All 27 identity words of length four and the 24 connected ones are accounted for in [Section 2](../../papers/transposition_identity_samplers/main.pdf#page=12). The formula $m=N-c(g)+2h$ includes the minimum at $h=0$. The conclusion asks which products admit an efficient sampler for every $h$.

The changes cover the main source and 37 included files across all five parts. We compared the 234 numbered statements, 212 proof environments, displayed mathematics and 714 equation citations with the immediately preceding draft. Their contents and sequence are unchanged. The new prose distinguishes an exact output distribution from a time bound, a count of ideal updates from the cost of each update, and the public information in the different experiments. No sampler code, hypothesis, mathematical conclusion or inherited review status changed.

The [source comparison](manuscript-2027-01-01-sources.json) records the current fingerprints and scope of the editorial checks for the 27 mapped files. All 68 records and descendants flagged by the dependency check retain their earlier versions and judgments. The changes to their source files explain the questions and existing bounds. The checks cover that difference only. No baseline or priority changed.

## Introducing specialized terms

The [abstract](../../papers/transposition_identity_samplers/main.pdf#page=1) and [sampling discussion](../../papers/transposition_identity_samplers/main.pdf#page=2) explain the action of a transposition before giving it a name or symbol. The review followed the main source and its 79 included files in reading order. It preserved the terminology for cycles, products and words. The [glossary](../../papers/transposition_identity_samplers/main.pdf#page=358) now includes braid, Toffoli gate and transposition.

The main source and 18 included files changed. We compared the 234 numbered statements, 212 proof environments, 297 numbered equations, 614 unnumbered displays and 714 equation references against the preceding draft. They match in content and order. The eleven mapped sources have updated fingerprints and reading notes. All 49 affected records, including descendants, retain their earlier judgments. This check covers the terminology edits only.

## Organizing the argument around the questions

The introduction now develops each question from earlier work and gives the main answer with its proof idea. Section 2 introduces the cycle count through a four-label example. The exact ranges for sampling and local mixing appear in [Section 3](../../papers/transposition_identity_samplers/main.pdf#page=13) and [Section 10](../../papers/transposition_identity_samplers/main.pdf#page=34). Section 32 compares the full-cycle samplers, and Section 36 gives the label-counting argument. Section 50 states the comparison with earlier iO constructions. Section 53 gives the detection experiment once and accounts for both costs [after the release formula](../../papers/transposition_identity_samplers/main.pdf#page=238).

The main file and 16 included sources changed. The 234 numbered statements, 212 proof environments and 297 numbered equations match the preceding edition verbatim. We retained the same 714 equation references and all 26 cited works. The introduction omits two duplicate displays. The definitions of the target and the public views remain in Sections 2 and 53. One page-break adjustment keeps Theorem 13.3 with its link. The comparison file records the changes to the ten mapped sources. The 60 affected records, including dependencies flagged for review, retain their earlier judgments. This is an editorial comparison.

## Local rewrites and attribution, 2 January 2027

[Canetti, Chamon, Mucciolo and Ruckenstein, full version, §1.1.4](https://opencryptology.org/2024/006/versions/20240114T061341Z.pdf#page=10) ask whether randomizing small segments of a reversible circuit can randomize the whole circuit. The introduction now credits that question and specifies which replacements we study. The same source gives the observation about short paths cited in §1.3. The text distinguishes the number of rewrites needed to approach uniformity from the time to sample a circuit directly. Two wording changes in §§25 and 53 affect two mapped sources. All 15 affected records retain their status. No statement, proof or equation changed.

## Narrative and transitions, 2 January 2027

The encryption example now motivates the definition of iO, the cost of evaluating the compiled program and the choice to study fixed-length rewrites. The four-gate example motivates the component counts and the mixing question. The two-gate example motivates the detection experiment. Section 2 now treats completion counts before the walk on whole words. The main transitions across all five parts and the conclusion return to those examples.

The editorial comparison covers 31 mapped sources. It preserves all 234 numbered statements, all 297 numbered equations, all 612 unnumbered displays and the order of the 714 equation references. Three paragraph headings in two proofs changed. The bodies of all 212 proofs agree after excluding headings. The bibliography still has 26 cited works. All 71 affected records retain their status. These checks cover preservation of the text and the stated dependencies, without re-certifying the arguments.

## Equation numbering

The paper now uses automatic numbers within each section. For the 32 mapped inputs that previously contained manual tags, the comparison checked the order of the labels and citations and matched the source after normalizing the display environments, labels, tags, whitespace and a source comment. The fingerprint changes in these inputs reflect presentation only. The 52 equations already using automatic numbering now use the same section convention. The supplement cites (4.22)–(4.26). Earlier proof records retain their original identifiers. The [equation index](../20270101-manuscript-review/report.md#equation-index) translates these into the current numbers, including the irregular old order in §§33 and 37.

## Decisions and disagreements

* The order and kinds of the 234 numbered statements match the starting version. After normalizing links, display numbering and whitespace, 66 statements have edited text. Twenty-five of these have changes involving mathematical notation. The comparison covered these individually, including domain restrictions and degenerate cases. The original conclusions remain in force at their original review levels. The map makes no claim of independent review of the revised proofs.
* The historical guide describes irreducibility as conditional on a classification theorem and treats mixing as broadly open. Section 40 now points directly to the all-endpoint argument for connectivity. The short and long mixing theorems have different ranges, and the intervening lower bounds preclude a blanket polynomial guarantee. The quadratic range covered later in §21 and the sufficient large constant in §28 do not resolve the smaller base assumption of §§13–14. The guide and older plans retain their historical text.
* The December proof associated with `E-PIERI` retains its original dependency. The new §33 proof uses functions of tuples of distinct labels and traces. Earlier external attributions remain visible where appropriate. This edition does not reverify external sources. Independent review of the new arguments remains pending. In particular a finite check on permutations of up to seven labels is insufficient to validate a general estimate.
* Assumption B is still an assumption. Its conditional implications retain their stated parameters and prior review scope. The open question about transfer of hardness is still Question 53.34. Its link now points to page 266. No earlier negative result or alternate interpretation was removed from the catalogue.
* Scientific claims, parameters, effective statuses, previous review depths, judgments, logical dependencies, typed relations, targets, priorities and branch dispositions remain unchanged. The new coverage entry describes only this revision and its finite checks. No change was made to the historical branch baseline or to any campaign.

## Affected records

The validation report before rebinding listed 74 affected records including descendants. The set equals the records with at least one directly changed source. No further record depends on a changed premise. Each row retains the indicated status and any separate verdict records. A dash in the last column means there is no separate adjudication registered. Record versions advanced from 1 to 2 for eleven descriptions of proof methods and seven additional clarifications of scope. The remaining records retain their versions. The stable IDs below resolve via `manage.py find --query`. The starting commit preserves the previous descriptions and their evidence.

| Record | Current version | Decision | Status retained | Revised manuscript sources | Existing adjudications |
|---|---|---|---|---|---|
| `ALT-EXPANDER` | 1 | Retain | open | `expander` | — |
| `ALT-GUARDED-SWAPS` | 1 | Retain | provisional | `sr-section` | `sr-report` |
| `ALT-INTERLEAVED-FAULT-RECOVERY` | 1 | Retain | open | `revision-history-recovery`, `revision-crypto-hiding` | `revision-claim-ledger` |
| `ALT-STATIONARY-B` | 1 | Retain | open | `sr-section` | `sr-report` |
| `ALT-STATIONARY-DRIFT` | 1 | Retain | conditional | `sr27-drift`, `sr27-source`, `sr27-benchmark`, `sr27-examples` | — |
| `ALT-STATIONARY-EQUIVALENCE` | 1 | Retain | conditional | `sr-section`, `sr-evidence` | — |
| `ALT-STATIONARY-FIVE` | 1 | Retain | provisional | `sr27-five` | — |
| `ALT-STATIONARY-LOCATION` | 1 | Retain | conditional | `sr27-drift`, `sr27-erasure`, `sr27-mask`, `sr27-product_step`, `sr27-record_drift`, `sr27-wire_bit`, `sr27-unmarked`, `sr27-record_chain`, `sr27-critical`, `sr27-location`, `sr27-two_deletions`, `sr27-location_records`, `sr27-trace` | — |
| `ALT-STATIONARY-ORDER` | 1 | Retain | conditional | `sr-order` | — |
| `ALT-STATIONARY-RESIDUE` | 1 | Retain | provisional | `sr27-residue`, `sr27-histogram` | — |
| `ALT-STATIONARY-SPREAD` | 1 | Retain | provisional | `sr27-targets`, `sr27-averaging`, `sr27-extract`, `sr27-counts`, `sr27-parity`, `sr27-projected_targets`, `sr27-examples` | — |
| `ALT-STATIONARY-STABILIZED` | 1 | Retain | provisional | `sr27-stabilization`, `sr27-examples` | — |
| `ALT-TOFFOLI-IO` | 1 | Retain | conditional | `sr-section` | `sr-report` |
| `EXP-EARLY` | 1 | Retain | provisional | `manuscript-status` | — |
| `G-ALL` | 2 | Retain | open | `al-proof` | — |
| `HB-ALL-LENGTH` | 1 | Retain | provisional | `al-proof` | `al-report`, `al-ledger` |
| `HB-CAP-JUMP` | 1 | Retain | accepted-reviewed | `tj-proof`, `conductance-proof`, `mw-proof`, `positions-proof` | `tj-report`, `tj-ledger` |
| `HB-CONDUCTANCE-BOUNDS` | 2 | Method clarified | accepted-reviewed | `conductance-proof` | `conductance-report`, `conductance-ledger` |
| `HB-CUT-PREP` | 1 | Retain | accepted-reviewed | `ge-28`, `ge-27`, `mw-proof`, `extract-proof`, `conductance-proof` | `ge-report`, `ge-ledger` |
| `HB-CYCLE-FOLD` | 1 | Retain | provisional | `fs-proof` | `fs-report`, `fs-ledger` |
| `HB-DENSE-FOREST` | 2 | Range clarified | accepted-reviewed | `forest-proof` | `forest-report`, `forest-ledger`, `forest-audit`, `forest-voter-audit`, `forest-transfer-audit` |
| `HB-DENSE-MIDDLE` | 2 | Method clarified | accepted-reviewed | `middle-proof` | `gap-frontier-report`, `gap-frontier-ledger`, `middle-audit`, `gap-frontier-manuscript-audit` |
| `HB-DENSE-PAIR-MIXING` | 2 | Range clarified | accepted-reviewed | `dense-mixing-proof` | `dense-mixing-report`, `dense-mixing-ledger` |
| `HB-DENSE-REFRESHED` | 2 | Range clarified | accepted-reviewed | `refreshed-proof` | `refreshed-report`, `refreshed-ledger`, `refreshed-frontier` |
| `HB-DENSE-STAGED` | 2 | Range clarified | accepted-reviewed | `staged-proof` | `staged-report`, `staged-ledger`, `staged-preparation-audit`, `staged-sparse-audit` |
| `HB-ENDPOINT-BUFFER` | 2 | Range clarified | accepted-reviewed | `endpoint-buffer-proof` | `endpoint-buffer-report`, `endpoint-buffer-ledger`, `endpoint-buffer-counting-review`, `endpoint-buffer-transport-review`, `endpoint-buffer-coupling-review` |
| `HB-FIXED-BUDGET` | 1 | Retain | accepted-reviewed | `ge-34`, `ge-32`, `lr-proof`, `tj-proof`, `cap-escape-proof` | `ge-report`, `ge-ledger` |
| `HB-FLAGGED-REPAIR` | 1 | Retain | accepted-reviewed | `tj-proof`, `conductance-proof`, `mw-proof`, `extract-proof` | `tj-report`, `tj-ledger` |
| `HB-FOREST-BOARD` | 1 | Retain | provisional | `fs-proof` | `fs-report`, `fs-ledger` |
| `HB-FOREST-SPLICE` | 1 | Retain | provisional | `fs-proof` | `fs-report`, `fs-ledger` |
| `HB-IMPLICIT-CURSOR` | 1 | Retain | provisional | `ic-proof` | `ic-report`, `ic-ledger` |
| `HB-IMPLICIT-CUTS` | 1 | Retain | provisional | `ic-proof` | `ic-report`, `ic-ledger` |
| `HB-LAZY-CLOCK` | 2 | Range clarified | accepted-reviewed | `clock-proof`, `conductance-proof`, `dense-mixing-proof` | `clock-report`, `clock-ledger` |
| `HB-LOCAL-CYCLE-CUTS` | 1 | Retain | provisional | `lcu-proof` | `lcu-report`, `lcu-ledger` |
| `HB-LOG-WALK` | 2 | Method clarified | provisional | `lw-proof`, `ge-29`, `ge-34`, `lr-proof`, `tj-proof`, `cap-escape-proof` | `lw-report`, `lw-ledger` |
| `HB-MARKED-WINDOWS` | 1 | Retain | accepted-reviewed | `mw-proof`, `conductance-proof`, `clock-proof`, `extract-proof` | `mw-report`, `mw-ledger` |
| `HB-PAIR-CUT-SCAN` | 1 | Retain | provisional | `lcu-proof` | `lcu-report`, `lcu-ledger` |
| `HB-QUADRATIC-REDUCTIONS` | 2 | Method clarified | accepted-reviewed | `window-proof`, `quadratic-proof` | `window-report`, `window-ledger` |
| `HB-SLOT-CAPACITY` | 1 | Retain | provisional | `lcu-proof` | `lcu-report`, `lcu-ledger` |
| `HB-SPARSE-PAIR` | 1 | Retain | accepted-reviewed | `ge-30`, `ge-28`, `mw-proof` | `ge-report`, `ge-ledger` |
| `HB-STACK` | 1 | Retain | accepted-reviewed | `ge-27`, `conductance-proof` | `ge-report`, `ge-ledger` |
| `HB-TYPICAL-WINDOWS` | 1 | Retain | accepted-reviewed | `mw-proof`, `conductance-proof`, `clock-proof`, `extract-proof` | `mw-report`, `mw-ledger` |
| `HB-WINDOW-REDUCTIONS` | 1 | Retain | accepted-reviewed | `window-proof`, `quadratic-proof` | `window-report`, `window-ledger` |
| `O-CAP-JUMP-BALANCE` | 1 | Retain | accepted-reviewed | `tj-proof`, `conductance-proof`, `mw-proof`, `positions-proof` | `tj-report`, `tj-ledger` |
| `O-EARLY-EDIT` | 1 | Retain | accepted-reviewed | `ge-27`, `lr-proof`, `conductance-proof` | `ge-report`, `ge-ledger` |
| `O-EXTRACTION-RUNS` | 1 | Retain | accepted-reviewed | `extract-proof`, `conductance-proof` | `extract-report`, `extract-ledger` |
| `O-HUB` | 1 | Retain | provisional | `manuscript-status` | — |
| `O-LENGTH-EDIT` | 1 | Retain | accepted-reviewed | `ge-27`, `ge-31`, `lr-proof`, `mw-proof`, `cap-escape-proof`, `conductance-proof` | `ge-report`, `ge-ledger` |
| `O-LINEAR-WINDOW-BUDGET` | 1 | Retain | accepted-reviewed | `mw-proof`, `conductance-proof`, `cap-escape-proof` | `mw-report`, `mw-ledger` |
| `O-LOCAL-BOTTLENECK` | 2 | Method clarified | accepted-reviewed | `conductance-proof` | `conductance-report`, `conductance-ledger` |
| `O-PLACEMENT-SYNCHRONIZATION` | 1 | Retain | accepted-reviewed | `clock-proof` | `clock-report`, `clock-ledger` |
| `O-RARE-CAP-SLOW` | 2 | Range clarified | accepted-reviewed | `rare-cap-proof` | `rare-cap-report`, `rare-cap-ledger`, `rare-cap-slow-review`, `rare-cap-independent-review` |
| `O-REFRESH-TRANSITION` | 1 | Retain | accepted-reviewed | `lr-proof`, `tj-proof`, `mw-proof`, `conductance-proof`, `positions-proof` | `lr-report`, `lr-ledger` |
| `O-SUPERLINEAR-CAP-ESCAPE` | 2 | Method clarified | accepted-reviewed | `cap-escape-proof` | `cap-escape-audit`, `gap-frontier-report`, `gap-frontier-ledger`, `gap-frontier-manuscript-audit` |
| `O-TREE-CORRECTION` | 1 | Retain | accepted-reviewed | `ge-32`, `tj-proof`, `cap-escape-proof` | `ge-report`, `ge-ledger` |
| `S-ALL-LENGTH` | 1 | Retain | provisional | `al-proof` | `al-report`, `al-ledger` |
| `S-BOUNDED-MEAN` | 2 | Method clarified | accepted-reviewed | `lr-proof`, `tj-proof`, `mw-proof`, `conductance-proof`, `positions-proof`, `extract-proof`, `cap-escape-proof` | `lr-report`, `lr-ledger` |
| `S-DENSE-OLD` | 2 | Method clarified | accepted-inherited | `manuscript-dense` | `rr-ledger` |
| `S-EXACT-POSITIONS` | 1 | Retain | accepted-reviewed | `positions-proof`, `extract-proof`, `conductance-proof` | `positions-report`, `positions-ledger` |
| `S-FAST-REFRESH` | 2 | Method clarified | accepted-reviewed | `ge-33`, `ge-33-estimates`, `ge-33-trace`, `extract-proof`, `conductance-proof` | `ge-report`, `ge-ledger` |
| `S-FULL-CYCLE` | 2 | Method clarified | accepted-reviewed | `ge-32` | `ge-report`, `ge-ledger` |
| `S-LABEL-REMOVAL` | 1 | Retain | provisional | `al-proof` | `al-report`, `al-ledger` |
| `S-LINEAR-SOURCE` | 1 | Retain | accepted-reviewed | `positions-proof`, `extract-proof`, `conductance-proof` | `positions-report`, `positions-ledger` |
| `S-LITERAL-EXTRACTION` | 1 | Retain | accepted-reviewed | `extract-proof`, `conductance-proof` | `extract-report`, `extract-ledger` |
| `S-MARKED-EXACT` | 1 | Retain | accepted-reviewed | `extract-proof`, `conductance-proof` | `extract-report`, `extract-ledger` |
| `S-MEAN-REPLICAS` | 1 | Retain | accepted-reviewed | `ge-29`, `ge-27`, `ge-28`, `lr-proof` | `ge-report`, `ge-ledger` |
| `S-POSITION-COUNTS` | 1 | Retain | accepted-reviewed | `positions-proof`, `extract-proof`, `conductance-proof` | `positions-report`, `positions-ledger` |
| `S-RECYCLED-CODE` | 1 | Retain | provisional | `ic-proof` | `ic-report`, `ic-ledger` |
| `S-SORTED-RECORDS` | 1 | Retain | provisional | `lw-proof`, `extract-proof` | `lw-report`, `lw-ledger` |
| `S-SPARSE-REFRESH` | 1 | Retain | accepted-reviewed | `lr-proof`, `tj-proof`, `mw-proof`, `conductance-proof`, `positions-proof` | `lr-report`, `lr-ledger` |
| `S-TWO-ORDER-FOREST` | 1 | Retain | provisional | `fs-proof` | `fs-report`, `fs-ledger` |
| `S-TYPICAL-POSITIONS` | 1 | Retain | accepted-reviewed | `positions-proof`, `extract-proof`, `conductance-proof` | `positions-report`, `positions-ledger` |
| `S-UNCAPPED-MEAN` | 2 | Method clarified | accepted-reviewed | `lr-proof`, `tj-proof`, `mw-proof`, `conductance-proof`, `positions-proof`, `extract-proof`, `cap-escape-proof` | `lr-report`, `lr-ledger` |
| `S-WITNESS-MOMENT` | 1 | Retain | accepted-reviewed | `extract-proof`, `conductance-proof` | `extract-report`, `extract-ledger` |

## Validation and discovery

The initial validation and the discovery baseline had separate issues. Validation now passes for 147 records with 804 pinned sources. Regenerating the views and running `render --check` gives the same files. Three documentary checks initially failed after editing the descriptions of the quadratic comparison, refreshed squares and endpoint buffers. The records now distinguish the previous threshold from the subsequent theorems. All 25 tests passed with the original retrieval checks before updating their dated answers. The [updated set](retrieval_checks.json) retains all 18 questions, required terms, source identifiers and expected statuses, adds later theorem pointers and includes two new questions on the tuple argument and Assumption B. The 25 tests also passed with this set.

Queries for `S-FAST-REFRESH`, `HB-CONDUCTANCE-BOUNDS`, `HB-QUADRATIC-REDUCTIONS`, `HB-CUT-PREP`, `ALT-STATIONARY-B` and `ALT-STATIONARY-ORDER` retrieved the intended records. Branch lookups for `M340` and `L-0336` returned their historical entries. The [edition audit](../20270101-manuscript-review/audit.json), the three finite check scripts and the review of local links passed. The outputs of the finite checks were reproduced byte for byte.

**The discovery baseline remains pending.** The original `check-freshness` listed 2,393 new and 31 changed paths relative to that baseline. After this revision, it lists 2,410 new and 36 changed paths. The 17 additional new paths are four manuscript inputs, eight files for the exact checks and five in the review folder. The five newly flagged changes are the root guide, the paper's ignore rules, its Makefile, the section on refreshing equal pairs and the supplement's reference to Section 4. Other manuscript paths already differed from this older discovery snapshot. There are no missing paths or new or missing branches. The candidate inventory contains 7,506 entries and 920 branches. The map tree and old build products are subject to the existing inventory exclusions. Every difference between the two freshness reports belongs to this revision.

The large earlier backlog includes material outside this review. Accepting a new repository-wide inventory would obscure that distinction, so the existing discovery baseline remains in place. The versioned source comparisons above record this revision independently.
