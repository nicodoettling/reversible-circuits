# What would establish Assumption B from worst-case hardness?

**25 December 2026** · [Six-page guide](guide.pdf) · [Proof of the one-call theorem](permutation.pdf#page=4) · [Oracle equivalence at stretched precision](buffer.pdf) · [File inventory](#file-inventory)

**Main finding for review.** A B distinguisher gives a worst-case solver for an explicit restriction of the permutation versus two-to-one problem. All permutations are allowed. The extra condition is one balance equation per public walk record on the smaller image. This gives a sufficient worst-case lower bound in promise coNP and noninteractive perfect zero knowledge. The map defining balance includes our actual sampler. **Deriving the lower bound from an independent standard assumption remains open.** No hardness of the entire class has been inferred from one restriction. No experiments in this directory claim asymptotic security.

## Original experiment

At even width \(n\ge26\), take all positive Toffolis with distinct target and two distinct unordered controls. The rightmost gate acts first. Use an iid uniform word \(X\) of length \(M=2n^4+5\) and an independent uniform mark \(I\) among the \(M-3\) nonwrapping windows of four gates. A redraw is uniform among four-gate lists with the old product, including self. The kernel \(K\) holds with probability \(1/2\), otherwise redrawing at a new uniform mark. Label zero uses \(K^T\) for \(T=M^3\). Label one uses a compulsory \(R_I\) before \(K^T\). The record \(Z=(X,I,Y)\) includes the complete terminal. B means that for some common positive exponent \(\gamma\), every polynomial budget eventually at all even widths has absolute acceptance gap at most \(2^{-n^\gamma}\). Tests are nonuniform classical randomized Boolean circuits, polynomial in the wire count. The model differs from transposition words on an explicitly listed permutation domain.

## One new worst-case problem

Take the binary sampler \(D_a(r)\) of the actual record under label \(a\). On strings \(u=(a,r,e_1,e_2)\) put
\[
  \sigma(u)=(-1)^{a+e_1e_2},\qquad z(u)=D_a(r).
\]
The entire map is fixed publicly at each width. Given the description of a length-preserving circuit \(C\) on these strings, distinguish

* **YES** when \(C\) is any permutation.
* **NO** when \(C\) is exactly two-to-one with image \(S\) and \(\sum_{u\in S:z(u)=z}\sigma(u)=0\) for every \(z\).

This restricts [PERM as defined in ECCC TR20-147, p. 6](https://eccc.weizmann.ac.il/report/2020/147/download/#page=6). A collision certifies NO. On YES a random output has exactly one inverse and a uniformly chosen input simulates the challenge and response perfectly. On NO at most half the challenges have a preimage. These facts give the [class bounds and an explicit easy NO example](permutation.pdf#page=3).

**Proved for review.** A B test with oriented gap \(\beta\) gives a solver with success \(\ge1/2+\beta/12-2^{-n}\) on every promised circuit, [using one invocation](permutation.pdf#page=4). The score \(\sigma(2f(z)-1)\) has expectation \(\beta/2\) up to rounding on a uniform string and on the output of any permutation at a uniform input. Its expectation vanishes on a balanced image. Use the score on the unknown map with probability \(2/3\), otherwise negate it on a fresh public sample. The threshold is independent of the size of the gap.

**Required assumption.** For some fixed circuit description bound \(n^d\) and some \(\eta>0\), at each polynomial solver size eventually at every even width, every solver fails to reach \(1/2+2^{-n^\eta}\) success on at least one promised circuit. Under this assumption B follows without the compiler. Under the [project's Boolean encoder, path and release results](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex), B then gives the project's Boolean indistinguishability obfuscation conclusion. This investigation changes none of those inputs.

## Why the type of access matters

In the following oracle versions, arbitrary maps are allowed and the solver chooses polynomially many arguments, adaptively. On every input it must work for that fixed map. The label of a generated B sample and the type of the hidden map are different bits. In particular supplying the former does not answer the worst-case question. Write \(\theta\) for the mean of the auxiliary sign before multiplication by \((-1)^a\). The different auxiliary biases give different image promises.

| Solver access | Bias \(\theta\) | Result for review |
| --- | --- | --- |
| Entire description of a small circuit | \(1/2\) | [Worst-case hardness implies B](permutation.pdf#page=4). The converse remains open. |
| Only the sign and public record at chosen arguments | \(1/2\) | [Equivalent to B](permutation.pdf#page=6) with polynomial loss and binary rounding. |
| Also the actual label and sign coins, initialization, full first \(n^{4-\epsilon}\) and last \(n^{10-\epsilon}\) attempts | \(\Theta(n^{-12})\) | [Equivalent at stretched precision](buffer.pdf) under the symmetric-chain time estimate for any fixed rational \(0<\epsilon<1\). The [quadratic interpolation proof](buffer.pdf#page=9) gives polynomial loss both ways at the original time up to stretched-small error. |
| Full first \(n^{4.4}\), last \(n^9\), all hold indicators, unused coins at holds, label, sign coins and record | \(2^{-n}\) | [Equivalent with normalized margin](exposure.pdf). The exponent loss after dividing the excess by \(\theta\) is the relevant part. |
| All raw values | \(2^{-\lceil n^\xi\rceil}\) for each fixed rational \(0<\xi<1\) | [Equivalent to the agreement hypothesis](agreement.pdf#page=3) with normalized margin. Whether B implies this remains open. |

For the third row, connect all early windows that meet by a chain of slot intersections to the initial mark. There are typically few. Moving those attempts later preserves every terminal. A [uniform new interleaving](buffer.pdf#page=4) keeps the change of density polynomial. A [signed correction](buffer.pdf#page=6) gives an exactly balanced fractional image. [Rounding within cells](raw.pdf#page=7) preserves polynomially many samples up to exponentially small error. This gives a distribution of arbitrary maps. No efficient sampler for that distribution is required or established.

## Conditional agreement

Draw two independent fair-label histories conditional on the same \(Z\), using the specified binary implementation. For an efficient score \(p\) on a history let
\[
 V=\mathbb E[(-1)^a p(a,r)],\qquad
 R=\mathbb E|p(a,r)-p(a',r')|.
\]
For randomized scores use their conditional means before taking absolute differences. The [agreement hypothesis](agreement.pdf#page=2) says that for every fixed rational \(0<\kappa<1\), \(R\le2^{-n^\kappa}\) implies \(|V|\le2^{-n^\gamma}\) for some common \(\gamma>0\) at all polynomial sizes eventually at all even widths. It implies B by taking a public score with \(R=0\). There is no assumption of an efficient conditional sampler.

* **Proved for review.** For one raw value, the [exact optimization identity](raw.pdf#page=3) reduces to asking if a history score approximates some public function with mean absolute error below \(\theta\) times that function's signed correlation. With ordinary inverse-polynomial advantage the [adaptive bound](raw.pdf#page=7) suffices as well. At stretched advantage its list size can grow too large.
* **Proved for review.** The [small-bias perturbation argument](agreement.pdf#page=5) keeps polynomial size for adaptive calls at normalized margins. It first makes the sign fair conditional on the record, then varies the density along a direction preserving every balance constraint. This controls the mean absolute deviation of the solver's one-slot response. The normalization is essential in the result proved.
* **Conditional on B and the earlier analytic estimate.** The [long boundary theorem](boundary.pdf#page=2) proves the agreement implication when the score sees the actual first \(M n^c\) attempts with \(2c<\kappa\), the actual last \(n^{10-\epsilon}\) attempts and [specified middle reads](boundary.pdf#page=7). It permits the whole hold pattern, unused randomness at holds, and up to \(n^{\kappa'}\) additional self-first transition indices with \(\kappa'<\kappa\) under the [reader conditions](holds.pdf#page=3). These restrictions concern the score's read transcript. Unrestricted intermediate states are outside the theorem. The [time input](../20261223-104404-quantitative-hiding-and-search/analytic.pdf#page=6) applies to symmetric lazy kernels and is used at the same actual B time in the conclusion.

## Other complexity results

| Claim | Status and dependency | Scope |
| --- | --- | --- |
| [Short path versus disagreement](endpoint.pdf#page=4) is equivalent to the Extended Frege canonical pair | Conditional on the project's [guarded construction and extraction](../20261222-125453-distance-search-and-decision/proof.pdf#page=3) | One exchange of two specified gates suffices, even with identical histograms. They may be far apart. General equivalence is coNP-complete. |
| [One common output versus disagreement](support.pdf#page=6) has the same canonical-pair complexity | Same project inputs | Short proof gives overlap for almost every ordinary sample at each qualified start. One shared output with both histories gives a short refutation. Overlap gives no bound on weights. |
| [Compact witness encryption](witness.pdf) has security equivalent to B at appropriately padded widths | B to all false circuits uses project Boolean paths. Hiding on any one prescribed false instance implies B. The [unmarked construction](witness.pdf#page=9) also uses the prior [fixed-square theorem](../20261223-104404-quantitative-hiding-and-search/squares.pdf). | This is one explicit scheme in the sense of [Definition 2.1](https://www.cs.utexas.edu/~dwu4/papers/WE-FBH.pdf#page=12). It does not derive B from arbitrary witness encryption. |
| [Ordinary near versus distant equivalent pairs](support.pdf#page=9) | Conditional on sufficiently hard contradictions, guarded connectivity and the unmarked comparison | Near samples have the original iid law and time. The separation threshold can be any fixed polynomial larger than \(2T\). Existence of distant inputs alone does not give decision hardness. |
| [Statistical comparison is SZK-complete](classification.pdf#page=2) | Proved for review using [Sahai and Vadhan, Theorem 3.1 and Lemma 3.3](https://web.cs.ucla.edu/~sahai/work/web/2003%20Publications/J.ACM2003.pdf#page=13) | Vary the sampler of the initial word and a private bit. Conditional stationary laws on components sharing one permutation suffice. The second version varies just the word law for the order experiment and may be nonstationary. |
| [Relative comparison preserving the orbit law](names.pdf#page=4) | Proved for review | The ratio of statistical distances is exactly the source sampler distance. The relative normalization need not be inverse polynomial. |
| [A limit on uniform reductions](transfer.pdf#page=3) | Proved for review using [Entropy Difference, Theorem 3.1](https://people.seas.harvard.edu/~salil/research/compzk-Mar05.pdf#page=17) | For all response tables, sufficient statistical gap and linear transfer at the given cutoff, a uniform adaptive reduction puts its source in SZK. Every SZK problem admits this model when the samplers can vary with the input. The original statistical gap has no known inverse-polynomial lower bound. |
| [Prescribed ordered gates](interspersed.pdf) | Proved for review, with the fixed-square theorem for the square variant | A subsequence of length \(O(\sqrt n)\) can be arbitrary, with public locations and independent fillers. Intervening gates can change its semantics. The separate greedy version allows linear length with exclusions. |

For the terminology, see [Pudlák on canonical pairs](https://users.math.cas.cz/~pudlak/can.pdf#page=1) and the [weak automatizability discussion in Section 1.3](https://eccc.weizmann.ac.il/report/2013/092/download/#page=9). The previous [worst-case posterior question](../20261224-112407-canonical-step-complexity/guide.pdf) concerns exact likelihoods. None of the canonical pair or statistical classifications implies B by class membership alone.

## A second sufficient problem, using Lossy
Use [the exact definitions](lossy.pdf#page=2) with the iid word X, a uniform mark I, the compulsory redraw X′ there, and an independent T-step continuation Y from X. The observed row is (I, X, X′, Y). Exchange means interchanging X and X′. Work in the nonuniform classical circuit model at a common positive stretched exponent. All reductions have polynomial cost in the explicit number of wires n for fixed exponents.

Given a deterministic Boolean circuit printing a list of rows, identify a list with its simultaneous exchange. Decide whether this map on input strings is injective or has image size at most \(2^{\lfloor n^\alpha\rfloor}\). The solver sees the entire description.

| Case | Additional promise on a uniform input |
| --- | --- |
| Injective | Each row has the genuine marked distribution to variation error at most \(2^{-n}\). |
| Small image | The list distribution is unchanged by simultaneous exchange to variation error at most \(2^{-n}\). |

Both cases have only legal rows up to exchange. No instance in either case needs a pair of different permutations. This is a restriction of the circuit decision in [FOCS 2025, Definition IX.4](https://ieee-focs.org/FOCS-2025-Papers/pdfs/FOCS2025-4pLZMZRP5BPG9n0GSua5T9/713200a585/713200a585.pdf#page=25). We set the length, image threshold and security margin explicitly. We use the definition and the reindexing idea of Claim IX.7. The proofs in the note do not invoke the published construction theorem.

* **Proved for review.** [Theorem 1](lossy.pdf#page=4) turns a B gap β into a solver with success at least \(1/2+\beta/8-2^{-n}\) on every promised circuit, using one call. The decision belongs to promise coNP and noninteractive statistical zero knowledge by [a direct protocol](lossy.pdf#page=5).
* **Conditional.** Under the project's quantitative Boolean release and compiler results, restricted hardness at arbitrarily small fixed positive image exponents is equivalent to **B plus ordinary Lossy hardness** at those exponents. The [three-program proof](lossy.pdf#page=7) compares two signs. One depends on the circuit value and the other on the original input. The first can be changed once for each attained value. The second balances over a small number of fibers. The [signed combination](lossy.pdf#page=11) cancels the terms to which the promise does not apply. This proof uses obfuscation obtained from B. The forward implication needs no obfuscation.
* **Conditional variant.** [The same image question](lossy.pdf#page=13) works on the previous canonical representation of a real uninterrupted trajectory at times 0, 1 and 1+T, subject to that order theorem. This representation retains at most one bit beyond pure records.
* **Open.** Show that ordinary Lossy hardness survives the distributional promises independently of B. A proof only for ordinary Lossy or for all of NISZK cannot be substituted in the argument.

## A barrier for the transfer

Suppose a procedure only evaluates an unknown function, using q probes to convert it and sample the first output row. Write δ for the promised tolerance and ε for the conversion failure probability. The [coupling theorem](oracle.pdf#page=2) gives the bound

\[
 \operatorname{TV}(\mathcal D,\tau\mathcal D)
 \le 3\delta+4\epsilon+2\binom q2 2^{-k}+2^{1-2s}.
\]

A random function into \(4s\) bits is almost surely injective at the scale in question. A random function factored through k bits answers the same way until a hidden address repeats. The argument works even with unlimited computation after the probes. For compact oracles the stated description allowance must accommodate the independence used in the proof. [Reusable programs](oracle.pdf#page=7) in the full function model have a version even at ordinary bounded error.

Thus a direct transformation at stretched precision within this model would give **statistical** B. By [the explicit common-suffix proof](oracle.pdf#page=4), under the project's structural compiler inputs this yields polynomial-size Extended Frege refutations of every unsatisfiable circuit and hence NP = coNP. Conversely, [one query suffices](oracle.pdf#page=6) if statistical hiding already holds, allowing an exponent change. This result leaves open a reduction that uses the circuit gates.
There is also a [common-oracle obstruction for Lossy](relativization.pdf) and a [version for ordinary permutation versus exact doubles](permutation.pdf#page=8). With the same oracle available to input circuits and solvers, while the Toffoli walk is a fixed ordinary computation, the unrestricted problems can remain hard even with the optimal B sign table available. Under the structural compiler inputs and NP ≠ coNP this gives a separation in that oracle model. This does not refute an ordinary unrelativized implication.

## Circuit size formulations

| Evidence | Status and implication | Limitation |
| --- | --- | --- |
| [Two explicit truth tables](tables.pdf) | The stated lower bound implies B and the worst-case SAT margin premise H. The converse is conditional on the quantitative Boolean compiler and release inputs. | Public list and program access are included in the decision. |
| [One circuit](minimization.pdf) and [one explicit encoded table](explicit.pdf) | The same implication and conditional converse. The size gap on the circuit holds on every affine subspace of the designated dimension. | The promise includes a specified representation. The ordinary unrestricted minimum circuit lower bound does not suffice. |
| [Exponential arrays with random access](query.pdf) | Proved comparison for review. At the stated cost the lower bound is equivalent to B and the variant omitting the terminal has an information-theoretic lower bound. | The budget is polynomial in the wire count and polylogarithmic in the number of rows. The auxiliary rows and coefficient promise matter. |
| [Two verifiers using few linear forms](projections.pdf) | Conditional on a separate stretched generator. A lower bound gives B, and B gives the reverse comparison under the compiler inputs. | [Weighted Max-Cut](cuts.pdf) can supply only the generator under the external statement below. |
| [Explicit endpoint lists](panels.pdf) | Proved for review. The specified bound on the frequency of setups admitting a worst-case decoder implies B. | The setup itself is distributed and the shorter trajectory is part of the list problem. |
| [Limits on public polynomial evaluations](evaluation.pdf) | Proved for review. A conversion of the stated restricted form would already give bounded-error source solvers. | Applies only at the indicated preprocessing and query bounds. |
| [Consequences of easier endpoint or SAT decisions](consequences.pdf) | Conditional on B and project release inputs. Failure of the specified margin would give robust intervals of short Extended Frege refutations and subexponential nonuniform witness finding. | A consequence of B does not establish B from proof hardness. |

The circuit-size comparisons specify their own promises. See the [approximate Gap-MCSP convention](https://www.dcs.warwick.ac.uk/~igorcarb/documents/papers/CHOPRS20.pdf#page=13) and [partial MCSP convention](https://eccc.weizmann.ac.il/report/2020/183/download/#page=19). The [external Max-Cut statement](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000079-owf-from-worst-case-max-cut/owf-from-worst-case-max-cut.pdf#page=9) used in `cuts.tex` is Definition 7.1 and Theorem 7.2(a) at revision `a9d52cd5`. The checked source PDF had SHA-256 `88edf1c3e40bd51242112b0ab998c205226449aa60b5b9bcfc7a342dee66fa74`. We rely only conditionally on the statement. Its proof and any formal verification have not been independently certified.

## What to try next

For the goal of an independent foundation, prioritize the full-code [balanced-image problem](permutation.pdf#page=2). A lower bound on **any** valid subfamily would suffice. The subfamily has to resist a reader of the circuit description, including all its random tape outputs, at the relevant margin. A construction that overwrites one fixed visible bit cannot do this. For the inverse-polynomial sign bias, [a compact example using rotations](buffer.pdf#page=11) retains exactly uniform label and tape, and nearly uniform auxiliary bits given the label and start. A joint membership test still recognizes that example. The exact count check covers three finite rotation sizes. The conditional converse for [restricted Lossy](lossy.pdf#page=6) helps isolate this same problem but uses B in that direction.

For understanding the walk, prioritize extending the [two-history result](boundary.pdf#page=8) to scores that read the dense intervening sequence. A particularly concrete target is to remove the restriction on the proposed windows while retaining the full hold pattern. This would test the difference between learning a record statistic from a particular history and evaluating it on the public data. It would leave the separate full-code problem.

## Validation

Base commit `33810ef56aab5bf147e8f9d96dc4f1376206af8e`. The investigation began at 08:20:35 UTC on 25 December 2026. All artifacts are in this directory and the results are provisional. No main paper, sampler, project map or prior experiment was edited. No generated logs or temporary source downloads are required by the verifier.

From the repository root use

```bash
bash experiments/20261225-082050-worst-case-b/verify.sh
```

The verifier runs each `python3 -B check_*.py` separately in the listed order and compares the JSONL bytes. It builds each PDF with `latexmk -pdf -interaction=nonstopmode -halt-on-error` in a new temporary directory. It checks warning and layout logs, compares the text extracted by `pdftotext -layout` with the stored copies, and leaves build files outside the repository. The checks are deterministic. No seeds, nonstandard Python packages or numerical simulation of asymptotic security were used. Versions were Python 3.14.4, Latexmk 4.87, pdfTeX 1.40.28 from TeX Live 2025, Poppler 26.01.0 and MuPDF 1.27.0. All parameters are fixed in the scripts and summarized with their outputs. The run passed all 19 scripts, 135 JSONL records and 27 PDF builds. PDF equality here is equality of extracted text, since build timestamps can differ. The verifier also checks the inventory, raw record counts and the targets of local PDF page links. The first link audit identified a malformed link to the oracle obstruction in the Lossy note. The corrected link passes.

* The placement and naming identities were checked by finite enumeration including repeated names and adaptive choices. The ten window cases in the statistical construction used exhaustive two-plus-two products on eight wires. Each case covered \(168^4\) candidate words. The position and two-state matrices used exact integer powers at toy lengths 5, 7, 10 and 14.
* The compact replacement checks include 4,352 centering cases, 15,360 state comparisons, the deterministic insertion-gap calculation and both hold tails and support examples. The earlier finite transcript script had a missing-key error. The implementation now gives absent outcomes zero mass. An unavailable optional symbolic package was unnecessary for the five-cycle calculation, which has a direct proof and an independent truth-table check.
* The balanced-image checks compare the sorting identity with every balanced half-image on the small instances. The conditional perturbation calculation covers all 256 Boolean scores on each of six aggregated finite models. Two different schedule transformations were tested. The first preserves the predicted weights on 8,916 transformed histories. The second checks 7,524 images counting multiplicities and 2,592 finite correction cells. An additional 236 exact moments check the quadratic interpolation coefficients.
* Separate exact rational checks cover adaptive transcripts, independent block exposure, and the linear term in the entropy proof. The final entropy calculation uses 80-digit Decimal arithmetic as a numerical check of the displayed analytic bound. The asymptotic estimates and class claims require the mathematical proofs.

## File inventory

The following lists every file created for the run, including this [report](report.md), the [plan](plan.md) and the [verification script](verify.sh). Each source is paired with its compiled copy. PDF page links in this report and the notes are relative to the repository.

| Note | Source | PDF |
| --- | --- | --- |
| A criterion on two histories with the same record | [agreement.tex](agreement.tex) | [agreement.pdf](agreement.pdf) |
| A long part of the proof tape can be read | [boundary.tex](boundary.tex) | [boundary.pdf](boundary.pdf) |
| A worst-case comparison at the original scale | [buffer.tex](buffer.tex) | [buffer.pdf](buffer.pdf) |
| A complete problem for statistical zero knowledge | [classification.tex](classification.tex) | [classification.pdf](classification.pdf) |
| What B would force in proof complexity | [consequences.tex](consequences.tex) | [consequences.pdf](consequences.pdf) |
| What does a bound for weighted Max-Cut give? | [cuts.tex](cuts.tex) | [cuts.pdf](cuts.pdf) |
| A single exchange encodes the canonical pair | [endpoint.tex](endpoint.tex) | [endpoint.pdf](endpoint.pdf) |
| A constraint on worst-case reductions | [evaluation.tex](evaluation.tex) | [evaluation.pdf](evaluation.pdf) |
| A single explicit truth table | [explicit.tex](explicit.tex) | [explicit.pdf](explicit.pdf) |
| A worst-case decision with long pieces of the walk | [exposure.tex](exposure.tex) | [exposure.pdf](exposure.pdf) |
| What worst-case theorem would establish B? | [guide.tex](guide.tex) | [guide.pdf](guide.pdf) |
| When B already suffices for agreement | [holds.tex](holds.tex) | [holds.pdf](holds.pdf) |
| A worst-case sequence of compact gates | [interspersed.tex](interspersed.tex) | [interspersed.pdf](interspersed.pdf) |
| Is this circuit injective or is its image small? | [lossy.tex](lossy.tex) | [lossy.pdf](lossy.pdf) |
| Does this circuit have a small equivalent? | [minimization.tex](minimization.tex) | [minimization.pdf](minimization.pdf) |
| Which worst-case inputs can we randomize? | [names.tex](names.tex) | [names.pdf](names.pdf) |
| A limit on the missing transfer from Lossy | [oracle.tex](oracle.tex) | [oracle.pdf](oracle.pdf) |
| Which starting word produced the list? | [panels.tex](panels.tex) | [panels.pdf](panels.pdf) |
| Permutation versus a balanced half of the outputs | [permutation.tex](permutation.tex) | [permutation.pdf](permutation.pdf) |
| Which bit depends on a few linear forms? | [projections.tex](projections.tex) | [projections.pdf](projections.pdf) |
| A worst-case truth-table characterization | [query.tex](query.tex) | [query.pdf](query.pdf) |
| Which functions of a history matter? | [raw.tex](raw.tex) | [raw.pdf](raw.pdf) |
| A separation in the oracle model | [relativization.tex](relativization.tex) | [relativization.pdf](relativization.pdf) |
| A proof problem on the actual random samples | [support.tex](support.tex) | [support.pdf](support.pdf) |
| Which truth table has a small circuit? | [tables.tex](tables.tex) | [tables.pdf](tables.pdf) |
| Which worst-case decisions can reduce this way? | [transfer.tex](transfer.tex) | [transfer.pdf](transfer.pdf) |
| A compact circuit in the original experiment | [witness.tex](witness.tex) | [witness.pdf](witness.pdf) |

| Deterministic check | Raw output | Rows |
| --- | --- | --- |
| [check_agreement.py](check_agreement.py) | [agreement.jsonl](agreement.jsonl) | 6 |
| [check_boundary.py](check_boundary.py) | [boundary.jsonl](boundary.jsonl) | 8 |
| [check_buffer.py](check_buffer.py) | [buffer.jsonl](buffer.jsonl) | 6 |
| [check_classification.py](check_classification.py) | [classification.jsonl](classification.jsonl) | 6 |
| [check_evaluation.py](check_evaluation.py) | [evaluation.jsonl](evaluation.jsonl) | 6 |
| [check_explicit.py](check_explicit.py) | [explicit.jsonl](explicit.jsonl) | 6 |
| [check_interspersed.py](check_interspersed.py) | [interspersed.jsonl](interspersed.jsonl) | 8 |
| [check_lossy.py](check_lossy.py) | [lossy.jsonl](lossy.jsonl) | 5 |
| [check_minimization.py](check_minimization.py) | [minimization.jsonl](minimization.jsonl) | 3 |
| [check_oracle.py](check_oracle.py) | [oracle.jsonl](oracle.jsonl) | 7 |
| [check_panels.py](check_panels.py) | [panels.jsonl](panels.jsonl) | 3 |
| [check_permutation.py](check_permutation.py) | [permutation.jsonl](permutation.jsonl) | 11 |
| [check_projections.py](check_projections.py) | [projections.jsonl](projections.jsonl) | 5 |
| [check_query.py](check_query.py) | [query.jsonl](query.jsonl) | 20 |
| [check_relativization.py](check_relativization.py) | [relativization.jsonl](relativization.jsonl) | 5 |
| [check_endpoint.py](check_endpoint.py) | [results.jsonl](results.jsonl) | 9 |
| [check_tables.py](check_tables.py) | [tables.jsonl](tables.jsonl) | 3 |
| [check_transfer.py](check_transfer.py) | [transfer.jsonl](transfer.jsonl) | 14 |
| [check_witness.py](check_witness.py) | [witness.jsonl](witness.jsonl) | 4 |
