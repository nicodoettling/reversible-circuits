# Additive transport after exceptional components

**Verdict — inconclusive for the original rate, conditional obstruction for two stronger versions.** See the [proof](proof.pdf) and [source](proof.tex). This is a standalone research note for review. The [previous note, page 11](../20261220-140948-transport-certificate-check/proof.pdf#page=11) asks for stretched-exponential decay after omitting a union of rare classes. Its counterexample to the earlier multiplicative bound is already outside the retained set.

## Findings

The retained additive error is at most \(\sqrt{2M\ln d/(\tau+1)}=O(n^{-7/2}\sqrt{\ln n})\) for every proof generator. This tends to zero too slowly for the prescribed-prefix reduction to iO. A second result identifies this error exactly with the smallest failed weight of a simultaneous routing plan under capacities \(13\nu_f/12\). All pair marginals must still be correct on the total draw, including failures.

The most useful positive simplification is on pages 18–19. We can prescribe order \(n\) nearby disjoint boxes that each supply a movable square, with total error \(e^{-\Omega(n)}\). One shared priority threshold allows the other boxes to be conditionally independent. The edge capacities can be kept exactly as in the original problem by restricting only the initial demands. Simply moving every square to one fixed word gives no control on congestion.

The main obstruction is on pages 6–14. Let \(\eta_n\) measure the probability error of proof tapes for membership in balls of radius \(M^3\) in the rewrite graph after fixed continuation coins. If the conjectured error and \(\eta_n\) are both stretched-exponentially small, then \(\mathsf{NP}=\mathsf{coNP}\). We prove the necessary 3CNF statement directly, using the product and padding rules from [Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex). Only polynomial peak word length is required. The argument does not assume the full Boolean compiler theorem.

Under \(\mathsf{NP}\ne\mathsf{coNP}\), every fixed \(0<\zeta<1\) and \(L>1\) give arbitrarily large intervals \([N,N^L]\) on which \(\Xi_n+2\eta_n>2^{-n^\zeta}\) at every even width. For the common instantiation of [Shaltiel and Umans, Sections 5.3 and 6.3, Corollaries 5.7, 5.8, 6.6 and 6.7](https://users.cms.caltech.edu/~umans/papers/SU01-final.pdf), exponential source hardness for single-valued nondeterministic circuits gives the necessary bound on \(\eta_n\). We checked that the construction can be shared at a sufficiently small common output rate. The original deterministic hardness premise gives only the deterministic guarantee in this argument. If the conjecture holds for the common instantiation with that premise and \(\mathsf{NP}\ne\mathsf{coNP}\), the source must have an exponential gap between deterministic and single-valued nondeterministic circuit sizes on arbitrarily wide polynomial intervals of source lengths.

Pages 15–17 give another test under the original deterministic guarantee. For any such generator, almost every fixed reversible change of the tape in the stated distribution of polynomial-size maps makes the transport error agree with honest transport up to a stretched-exponential error. Under \(\mathsf{NP}\ne\mathsf{coNP}\), this rules out a theorem robust to all those changes. The identity map is a specific choice. Its status cannot be inferred from this probability estimate.

The independent XOR on page 14 also simplifies the fixed-generator question. Each extra independent summand can be absorbed into the admissible shift of the previous tape. Thus the combined generator can only increase the transport error relative to each separate candidate. A lower bound for any one candidate transfers to the combined generator, with no change of encoding.

## Remaining question

For the precise generator, truncation and rank convention of the [first-contact note](../20261220-132240-first-contact-couplings/proof.pdf#page=7), can the selected initial demands in (R) on page 19 be routed with stretched-exponentially small failure at the original capacities? A positive proof would need to explain what property of these particular tapes permits it. The negative results concern the sufficient condition. Assumption B and its conditional use for iO remain separate.

## Model and dependency ledger

Ordinary positive Toffolis act rightmost first on all states. Even \(n\ge26\), \(d=n\binom{n-1}{2}\), \(M=2n^4+5\), \(T=M^3\), \(\tau=\lfloor T/n\rfloor\). Initially the word is iid uniform with a uniform independent mark. A step holds with probability one half. Otherwise it chooses one nonwrapping window of length four uniformly and samples uniformly among quadruples with its old product including itself. The public lists in B include the starting word, mark and release. There is no noise. We analyze unnormalized marked-edge mass, omit loops, and keep components containing a word starting with \(2n\) copies of one fixed gate. The target is a sufficient condition for the computational argument.

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Inverse-polynomial upper bound | Proved | Exact walk | Theorem 1 | Signed first-contact cancellation, native boundary test and entropy control | Keep |
| Order \(n\) nearby movable squares and exact selected law | Proved | iid input | Lemma 2, Theorems 3 and 11 | Literal counts and priority integrals | Keep |
| Exact failed-weight interpretation | Proved | Convex marginal sets, capped distance | Proposition 12 | Both directions by minimax and removal of excess | Keep |
| Padded path compression | Proved implication | Error bound (3) | Lemma 4, Proposition 5 | Disjoint prefix events and a ball centered at a padded start | Keep |
| 3CNF reduction | Proved in note | Ordinary Toffoli identities | Lemma 6, Proposition 7 | All-state example with 1,276 physical edits | Keep for review |
| Conditional lower bound | Conditional | NP differs from coNP and small ball error | Theorem 8, Proposition 9 | Quantifiers and length rounding checked | Keep for review |
| Robustness obstruction | Conditional | Deterministic tape guarantee and NP differs from coNP | Theorem 10 | Moment identities and bijectivity | Reject an encoding-independent argument under these hypotheses |
| Equation (9) in the previous note | Unresolved | Original deterministic hypothesis, fixed tape | Pages 12–19 | No implication from deterministic hardness to the needed ball estimate established | Inconclusive |

## Finite checks

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Eight-wire padded word | One fixed-length rewrite path | Yes on all 256 states | Inapplicable | 128 temporary edits, 328 distinct four-slot windows, 83,968 input rows | Keep |
| Native three-wire control | Marked exterior and reversal identity | Product preserved | Inapplicable | 48,114 directed edges for each boundary | Keep |
| Binary group control | First-contact formula | Product preserved | Inapplicable | Exact masses and total variation at five lengths, numerical logs | Keep |

The literal path starts with a shorter three-factor instance of the coefficient product for \(x\wedge\neg x\), using repeated literals. This separately exercises rotation, relay contraction, odd buffers and fixed-length padding. We checked 288 ordered signed clauses, including repetitions, at every assignment with either selector value using linear action on arbitrary dirty registers. Three full contradictions and their satisfiable single-clause deletions were checked. Box controls include a zero-probability example at five wires. Two planting calculations use 5,280 and 5,298 status patterns respectively. All 65,536 pairs of polynomial maps over the four-element field were enumerated at each of two bit splits.

The finite checks establish the listed finite identities only. None estimates a large-width transport error, verifies asymptotic mixing or changes sampler logic.

## Reproduction

Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d. Three earlier untracked experiment directories were present at the start. Used CPython 3.14.4, standard library only, and pdfTeX 3.141592653-2.6-1.40.28 from TeX Live 2025. All inputs are fixed or exhaustively enumerated, so no random seed is used. Commands from this directory follow.

~~~sh
out=/tmp/reversible-1220-additive-172938
mkdir -p "$out"
python3 -B check.py > results.jsonl
python3 -B check.py > "$out/replay.jsonl"
cmp results.jsonl "$out/replay.jsonl"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/1.txt"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/2.txt"
cp "$out/proof.pdf" proof.pdf
~~~

[Plan](plan.md) · [Checker](check.py) · [Machine-readable results](results.jsonl)
