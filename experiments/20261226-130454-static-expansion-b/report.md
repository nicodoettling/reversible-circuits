# Can we base Assumption B on a familiar assumption?

**Verdict — keep the conditional reduction. The original security question remains open.** Read the [four-page guide](guide.pdf) first. The most useful new statement for the actual iid Toffoli walk is a single inequality on expected test outcomes. We prove that inequality for a related alphabet from quantitative decisional Diffie–Hellman (DDH). We do not have a reduction from DDH, a general one-way permutation, or worst-case equivalence hardness to B on the original gate distribution.

All proofs here are author arguments for independent review. This run records research in its own directory. It does not promote claims to the manuscript or the project map.

## The original experiment

At even wire count \(n\ge26\), use \(M=2n^4+5\), \(w=M-3\) and \(T=M^3\). A word \(X\) consists of \(M\) iid uniform positive Toffolis. There are \(d=n\binom{n-1}{2}\) gates, each with two unordered controls and a third distinct target. Products act rightmost first on all states. A compulsory update \(R_i\) uniformly redraws four consecutive positions starting at \(i\) at their current product, including self. Use only nonwrapping starts. Put \(R=w^{-1}\sum_i R_i\) and \(K=(\mathrm{id}+R)/2\).

Both arms expose \(X\), an independently uniform mark \(I\) and the complete final syntax. One starts the ordinary walk from \(X\). The other first applies \(R_I\). Each then makes exactly \(t\) ordinary attempts. Write \(B(t)\) for acceptance gap at most \(2^{-n^\gamma}\) with a single \(\gamma>0\), for each polynomial size budget eventually at all even widths, against classical nonuniform Boolean tests. B is \(B(T)\). The size variable is the wire count. The proofs do not use an algorithm polynomial in the permutation domain size \(2^n\).

## The main reduction

Fix a program \(P\) before drawing \(X\). An instruction is a fixed permutation within each four-letter product class at a fixed window. It reads no exterior and preserves the iid word law. Its complete table has polynomial size. For one randomized test \(F\) of two complete words define

\[
 u(P)=\Pr[F(X,PX)=1],\qquad v(P)=\Pr[F(X,R(PX))=1].
\]

The location of this last refill is unreported. Define \(A_s\) as the range of \(u\) over programs of length at most \(s\), and \(D_s\) as the maximum of \(|u-v|\) on that set. The one conjecture to focus on is

\[
 \tag{D9} A_s(F)\le n^9D_{s+n^9}(F)+2^{-n^\alpha}.
\]

Use a common \(\alpha>0\), every polynomial budget, all its nonuniform randomized tests and all integer \(0\le s\le2T\), eventually at every even width. In words, a test whose average response changes substantially between two programs must also change somewhere under a single fresh random redraw. There is no promise that a procedure can find that program.

**Proved implication**

\[
                   B(n^9)\quad\Longrightarrow\quad
                   \mathrm{D9}\quad\Longrightarrow\quad B(T).
\]

The [first arrow](sandwich.pdf) telescopes, running every fixed program backward on the visible root. From B at the original clock this only gives coefficient \(T\) and radius \(s+T\). The converse from the original B to D9 is unresolved.

For the [second arrow](analytic.pdf), run part of the ordinary walk inside the test. The resulting drift is bounded by an interpolation formula in nearby integer times. Apply D9 and repeat. The refined calculation on pages 6–7 retains all but a small part of the current time at each step and gives every \(0<\gamma<\min(\alpha,1)\). More generally coefficient and extra radius \(\lceil n^a\rceil\) work for fixed \(8\le a<10\), with \(\gamma<\min(\alpha,10-a)\). The [binomial proof](drift.pdf) is simpler at exponent five. The [real polynomial estimate](filter.pdf) gives another proof below eight. No regularity of an unknown stationary component is needed.

An [alternative average experiment](average.pdf) gives a separate sufficient condition. For one fixed test let \(\phi_j\) be its signed arm gap after \(j\) attempts. Ask that \(|\phi_0|\le2\sum_{j<n^9}|\phi_j-\phi_{j+1}|+2^{-n^\alpha}\). This is an average prediction guarantee for the parity of two hidden update bits, with a sign table indexed by a uniform wait. Removing the dependence of the final sign on the wait makes this version equivalent to \(B(n^9)\) by a calibration argument. This is a relative prediction requirement. It still uses a short walk.

## An unconditional part on the actual iid Toffolis

For each visible root and mark choose an arbitrary list of up to \((n/2048)^M\) full terminal words. In either arm, after \(2\lceil n^6(\log n)^3\rceil\) ordinary attempts or more, the probability of landing on that list is at most \(\exp(-\Omega(n^3/(\log n)^2))\). This allows unlimited computation. In particular it covers a Hamming ball of radius \((1/3-\epsilon)M\) about any root-dependent prediction for fixed \(0<\epsilon<1/3\).

The [list theorem](lists.pdf) works at the full physical length. Most stationary words admit many reorderings of disconnected support components inside short chunks. An entropy calculation shows how quickly the ordinary walk spreads over a large number of possibilities, even if it changes those components. The proof gives D9 for every test supported on the specified lists, and more generally for tests whose absolute deviations from a root-dependent baseline have small total weight on the reachable words, averaged over the root. A test that divides a large set of candidates into two large parts can still carry a bias. Bounding such biases is the unresolved part.

The [planted version](lists.pdf#page=7) also applies to an arbitrary fixed circuit of \(m\le\kappa M\) individual gates inserted between iid random pads, with both pads public. For fixed \(0\le\kappa<1/3\), any \(\nu<(1-\sqrt{3\kappa})^2\) with \(\nu>0\) gives hit probability at most \(n^{-\Omega(M)}\) for lists of size \(n^{\nu M}\) under the exact sampler. A forest count pays for conditioning on that particular word. In particular \(\kappa=1/16,\nu=1/5\) work. This statement does not require the Boolean compiler or a path between equivalent circuits.

## What DDH supplies, and the missing lemma

The [reflection proof](reflection.pdf) uses one random public key. An adjusted letter encrypts a bit and acts as an involution. Uniformly shuffling the four adjusted labels and refreshing the group entries subject to their product implements the exact refill. After coverage of every start, all but one terminal encryption randomness are independent and fresh. The last label is fixed by the public equation. One DDH challenge suffices to replace the first labels by a common law in either arm. The resulting advantage is at most \(4\eta_n+2w\exp(-T/(2w))+O(2^{-n})\), where \(\eta_n\) is the source gap including the simulation cost. The proof follows the encryption convention of [Waters, Lecture 18, Theorem 51.1](https://www.cs.utexas.edu/~bwaters/classes/cs346-spring13/cs346_notes.pdf#page=66) and includes its own quantitative calculation.

* The gap bound averages over a fresh public key after advice. Ordinary DDH gives negligible security. The stated stretched error requires a quantitative DDH bound.
* With fixed group order and the specified public instruction set, [the same reduction proves D9](drift.pdf#page=7) in that model. The gap in total variation there is at least \(c/T\).
* [Guarded compilation](blocks.pdf) preserves all-state equalities in a structured alphabet of positive-Toffoli blocks. It redraws four aligned whole blocks. Original B chooses iid individual gates and redraws four individual gates. This distinction prevents invoking the Boolean compiler on this example.
* The [second construction](short.pdf) uses an ordinary pseudorandom generator, exposes every sampling field of a displayed block, and gives exact uniform identity words at lengths divisible by four. A field used only during intermediate steps can be replaced once it has been erased. The [longer version](benchmark.pdf) covers more general group structure. These are separate examples.

**The precise unresolved step** is the [signed measure identity](balance.pdf). For \(\mu_P=\mathcal L(X,PX)\) and \(\partial P=\mu_P-\mathcal L(X,R(PX))\), find

\[
 \mu_P-\mu_Q=\sum_j a_j\partial P_j+
       \sum_l c_l(U_lH_0-U_lH_1)+e .
\]

Here \(H_0,H_1\) are the two DDH laws, \(U_l\) are polynomial-size joint output maps, \(|P|,|Q|\le s\), \(|P_j|\le s+n^9\), \(\sum |a_j|\le n^9\), \(\sum |c_l|\le\mathrm{poly}(n)\) and \(\|e\|_{\mathrm{TV}}\le 2^{-n^\beta}\) for some \(\beta>0\). The identity is independent of the test. Applying any test gives D9 under quantitative DDH. We verify the identity on the reflection alphabet. For positive Toffolis this is a sufficient extra mathematical statement, with no claimed necessity.

This also clarifies the [earlier public conjugation route](../20261225-125344-equivariant-owp/report.md). Efficient conjugated operations or a hard inverse alone do not provide the signed counts of the physical experiment. The present route requires no equivariant one-way permutation. It still needs an identification of the physical signed laws with a hard source, up to the stated correction terms.

## Consequence for iO

The [manuscript's conditional Boolean compiler theorem](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex#L398) uses the original B and its compiled path bound. Under that theorem D9 is sufficient. The security proof pays for \(2^k h(S,m)\) local edits and a conditioning loss \(d^m(M-3)/(M-m+1)\), with \(k\) Boolean input bits and \(m\) compiled gates. That is why a stretched bound matters. The DDH examples alone establish no such conclusion for Boolean obfuscation. This run does not independently certify the manuscript compiler.


## Claim ledger

Here “proved” refers to the scoped argument in the linked note. The check column records a distinct calculation or boundary case by the same author. None is external peer review.

| Claim | Status | Assumptions | Evidence | Check | Action |
|---|---|---|---|---|---|
| D9 suffices at the original clock | Proved implication | D9 for the actual iid words | [Complex interpolation](analytic.pdf) and [reverse comparison](sandwich.pdf) | [Exact stencils](guard.jsonl) through degree 128, elementary proof for stronger exponent five | Keep |
| D9 holds for tests accepting short lists of terminals | Proved for review | Original iid gates, list or centered mass bound | [Unconditional spreading](lists.pdf) | [Swap paths, color multiplicities, restricted chain](lists.jsonl) | Keep |
| V suffices with a random wait | Proved implication | [Variation premise](average.pdf) | [Proof](average.pdf#page=3) | [Exact parity and calibration](variation.jsonl) on three wires, lengths 4 and 5 | Keep separate |
| Optimal response range and optimal drift have hard threshold problems | Proved | Unary width, fixed polynomial budgets, rational threshold | [Optimization](optimization.pdf) using [Littman, Goldsmith and Mundhenk, Appendix A, Theorem 15](https://arxiv.org/pdf/cs/9808101#page=32) | Strict-majority spacing, mandatory leading bit and distance six | Keep |
| This classification supplies D9 | Unresolved | Would require a new relation between optima | Both problems are \(\mathsf{NP}^{\mathsf{PP}}\)-complete at strict thresholds and promise-MA-complete at inverse-polynomial gaps even where \(A_j\le4D_{j+n^5}\) is proved | [Explicit verifier construction](optimization.pdf#page=3) | Do not infer the conjecture |
| DDH implies D9 on the reflection alphabet | Conditional | Quantitative DDH, fixed order, specified instructions, average over the key | [One challenge](reflection.pdf#page=6) and [drift](drift.pdf#page=7) | [Refill, erasure and sign identities](local.jsonl) | Keep |
| Equality on all states is preserved by the block implementation | Proved | Efficiently evaluable involutions | [Guard construction](blocks.pdf) | [All 4,096 states](guard.jsonl) for ten two-bit involutions and all 100 compositions, including borrowed bits, length 156 | Keep |
| All sampling fields of the displayed blocks can be public | Conditional | Pseudorandom image of a uniform seed | [Short construction](short.pdf) | [Seed histories](seeds.jsonl), [rotation compilation](rotate.jsonl) | Keep |
| The same endpoint rule represents both neighboring updates for the two plain DDH examples with tiny error | Refuted for the specified encoding model | Common endpoint map and two stationary pair laws | [Five-letter obstruction](transfer.pdf) and [projection angles](angles.pdf) | [Independent finite calculation](compatibility.jsonl) | Reject that transfer |
| Enlarged model realizes both starts per disjoint five-letter segment | Proved for those updates | Symmetric group factors on the five-letter classes | [Construction](lift.pdf) | [Literal two-update check](lift.jsonl) | Keep |
| Arbitrary schedules inherit security from this representation | Unresolved | Refreshing a reference would need a new argument | [Conditional representation](lift.pdf#page=9) | Fresh fields alone are independent, fields and reference determine the current word | Keep open |
| DDH implies the original B | Unresolved | Missing signed identity or another transfer | [Signed measures](balance.pdf) | Polynomial menus admit corrections under D9. The global identity needs more | Open |

### Separate structural results

These are alternatives and checks. None needs to be added as another hypothesis in the implication from D9.

| Claim | Status | Assumptions | Evidence | Check | Action |
|---|---|---|---|---|---|
| A deterministic score inequality E suffices | Proved implication | [E](energy.pdf), subexponential deterministic budgets and small exceptional component mass | [Moving thresholds](energy.pdf#page=3) | E proved for one four-position observation at the original length by equal-pair transport | Keep, general case open |
| A four-offset cut bound suffices | Proved implication | [Deterministic membership](layers.pdf) | [Four views](agreement.pdf), [two views](pair.pdf), [correlation variant](correlation.pdf) | Group benchmark for the stated subexponential source, endpoints with missing starts | Keep |
| Agreement costs at least a constant times \(1/n\) for one shared triple | Computer-assisted proof | Complete classification through five letters | [Single overlap](cell.pdf) | [Two exact implementations](verification.jsonl), [sharpness example](sharp.jsonl) | Keep |
| All numbers of overlapping triples on three wires and a sparse family at growing width | Proved within stated regimes | [Three wires](three.pdf), or [linear supports without a Pasch configuration](sparse.pdf) | Prefix transfer and commutation order | [All four-letter patterns](linear.jsonl) | Keep, dense growing width open |
| Entropy bound for uniform linear extensions | Proved for review | Gaussian convex restriction as cited in [the proof](smoothing.pdf#page=2) | [Grid entropy](smoothing.pdf), [degree recursion](order.pdf) | [Exhaustive order tallies](ideals.jsonl), [literal replay](results.jsonl) | Keep |
| One deterministic bit of the retained wire record suffices | Proved implication | [Deterministic cut bound](deterministic.pdf) | [Mean comparison](records.pdf#page=4) and entropy estimate | Exact record order and retained-law conditioning | Keep, premise open |
| Homogeneous randomized weights, signed bias or PP-majority record hypotheses give conservative computational foundations | Rejected as a research direction | The project compiler's path theorem for the collapse consequence | [Rare-acceptance argument](barrier.pdf), [weights](records.pdf), [bias](bias.pdf), [majority](majority.pdf) | Exact low-probability match implements the walk's own density | They would give statistical B, hence conditionally \(\mathsf{NP}=\mathsf{coNP}\). No unconditional refutation |
| Finite graph comparisons | Proved by finite calculation | Widths, lengths and products below | [Length 9](finite.pdf), [length 13](more.pdf), [all offsets](offsets.pdf) | Integer inequalities, independent component counts, selected rational inertia | Keep, no asymptotic inference |

## Finite evidence and its limits

* The [short-word enumeration](verification.jsonl) checks canonical equality patterns and 34,993,450,520 assignments across lengths 1 through 5. Two descriptions of the gate action give matching results. The [order calculation](ideals.jsonl) reaches 116,473,461 naturally labelled partial orders at size nine.
* At nine gates on four wires the calculation covers all 5,159,780,352 literal words by wire relabeling. The two-list incidence graph has 123,519,291 components and every nontrivial normalized gap is above \(2^{-14}\). All starts give 74,796,841 components. The augmented graph has a separate bound. See [the certificate procedure](finite.pdf) and [batch checks](review.jsonl).
* At thirteen gates all three-wire products and two preselected four-wire products were checked in detail. [The direct bound](more.pdf) uses an integer drift towards a ground vertex and a separate upper witness. The coarser prefix-suffix calculation verifies masses and component counts.
* The planned 320-root study stopped at its 5,900-second start cutoff after **268 products**. Of these, 243 were certified and 25 exceeded the size cap. For the two-list incidence graph 109 met the \(2^{-18}\) lower target, 41 had dyadic upper certificates strictly below this threshold and 93 more were undecided by those endpoints. All 25 exclusions remain in the denominator. The [seed totals](sampled.jsonl) describe a truncated prefix, with no confidence statement.
* Product 8976537839380 was selected at the 197-root checkpoint. At this product, the [comparison of all 6,786,541 words](offsets.pdf) gives a two-layer word gap below \(5.328\cdot10^{-8}\), four-layer gap above \(5.47\cdot10^{-7}\), and original half-lazy single-window gap above \(1.09\cdot10^{-7}\). Each bound uses its own components. The [integer witnesses](layer_bounds.jsonl) include conservative upper bounds as well. The factor of about 26,904 in the energy of one score is different from the factor above ten proved for the minimum gaps. Omitting windows can matter even after accounting for the changed components.

The calculations are on finite, explicitly specified graphs. They neither prove nor refute computational security at the required lengths. No transposition sampler has been changed. Classical stationary pair laws in the group examples make no assertion about quantum security or a uniform law on arbitrary identity circuits.

## Reproduction and files

Base commit 33810ef56aab5bf147e8f9d96dc4f1376206af8e. Run in this directory with Python 3.14.4 standard library, g++ 15.2.0 with C++20 and the indicated population-count support, latexmk 4.87 and Poppler 26.01.0. [Reproduction commands](reproduce.sh) collect the commands with a fresh scratch path in place of the run's /tmp/static26. The [plan](plan.md) gives parameter choices and limits. Enumerations are deterministic. For the product study use Python Random seeds 260126, 260226, 260326 and 260426 in interleaved order. Time caps can change the prefix length on another machine.


```bash
bash reproduce.sh check
bash reproduce.sh checks
bash reproduce.sh graphs
bash reproduce.sh layers
bash reproduce.sh sample
bash reproduce.sh pdf
```

The first command audits the archived data and links. The second runs the deterministic model checks. The next three regenerate the graph tables, selected all-offset study and sample. The final command recompiles every research note. Use `bash reproduce.sh short` for just the short-word classifications and partial order enumeration within the graph suite. The large runs use one low-priority process at a time. The [complete file inventory](inventory.md) lists all sources and outputs. No existing experiment, manuscript, map or skill file was modified.


### Checks completed in this run

The stored-data audit passed. Fresh scratch runs of the checks, short, layers and pdf modes reproduced the archived deterministic outputs or, for the papers, the extracted page text. The 34 PDF files contain 206 pages. I also recompiled the two word counters and reproduced the three-wire and four-wire nine-letter component totals from regenerated wire orbits. The literal nine-letter Python replay with rational inertia agreed with the original output. These replays were made by the same author. The full time-limited sample was run once, and the seed order, products and arithmetic of its recorded prefix were checked separately. I did not repeat the entire graphs suite or obtain external mathematical review.

