# Can the endpoints remember the first move?

**Verdict — promote the reductions and restricted theorems for mathematical review. Keep D9 and Assumption B open.** The most concrete new question uses a single count. One can give the entire initial and final circuits to an observer. The question is whether they reveal a residue of the number of plus proposals more accurately than permitted by the security parameter.

[Ten-page guide](guide.pdf) · [Main manuscript, Section 53](../../papers/transposition_identity_samplers/main.pdf#page=198) · [D9](../../papers/transposition_identity_samplers/main.pdf#page=229) · [The count](../../papers/transposition_identity_samplers/main.pdf#page=289) · [Plan](plan.md) · [Structured claim ledger](results.jsonl)

## Exact experiment

Use the positive Toffolis on even \(n\ge26\) wires. Each of \(d=n\binom{n-1}{2}\) gates has two unordered controls and a third distinct target. Products act rightmost first on all states. The initial word \(X\) has \(M=2n^4+5\) iid uniform letters. Put \(w=M-3\) and \(T=M^3\). A compulsory update \(R_i\) resamples the four letters starting at \(i\) uniformly at their original product, allowing the same quadruple. The ordinary attempt \(K\) chooses a uniform nonwrapping start in \([w]\), holds with probability \(1/2\), and otherwise uses that refill. Count the proposal even on holds.

B compares the joint distributions of the full \(X\), an independent uniform mark \(I\) and the full \(Y\) after \(T\) attempts from either \(X\) or \(R_I X\). For some common \(\gamma>0\), for each polynomial size budget in \(n\), eventually at all even widths, every classical nonuniform observer should have absolute gap at most \(2^{-n^\gamma}\). Equivalent computational formulations allow a smaller common exponent. This is a stationary pair problem. No fixed-length uniform identity sampler on the positive alphabet is assumed or constructed here.

## A trace in an unordered count

Run exactly \(T\) ordinary attempts. Let \(a=w/2\). The plus starts are those with \((i-a)\bmod6\in\{1,2,3\}\). Reflection exchanges the two colors. Count plus starts among the first \(h=n^4\) proposals. Write \(C\) for this number and \(C^*\) for a fresh independent binomial with parameters \(h,1/2\). The displayed data are \((X,Y,C\bmod q)\) or \((X,Y,C^*\bmod q)\).

| Measurement | Guarantee | Reason |
|---|---|---|
| Entire \(C\), with no reduction | Joint statistical distance \(O(\ln n/n^2)\), even for a count over the whole run | Reversibility gives two gradients. Independent held locations smooth a single increment. |
| \(2\le q\le n^{2-\lambda}\), fixed \(\lambda>0\) | Stretched statistical hiding, even from unbounded observers | Binomial noise from holds is nearly uniform modulo \(q\). |
| \(q=n^2\) | Computational hiding at the stretched rate is equivalent to B | The count yields the mean sign through its Fourier coefficients. Sliding short averages and smoothness recover the actual first sign. |

At the last modulus, the first Fourier coefficient of the binomial reference has limiting magnitude \(e^{-\pi^2/2}\). Replacing it by a uniform residue would change the question. The equivalence does not assert a lower bound on statistical dependence. The first estimate allows an inverse polynomial trace, far above the security threshold.

The proof works at a private uniform index among the first \(h\) attempts up to \(h=n^{8+o(1)}\) with a fixed positive lower power. The observer never sees the index. The earlier probability argument controls the likelihood of whole prefixes given both endpoints. With that estimate one gets a complex disk for the count generating polynomial larger by a power of \(n\) than its elementary bound. The proof groups the endpoint probabilities into ranges, truncates a column at the same threshold for the entire range and uses contraction in a norm close to the sum of absolute values. This is where the result about small lists enters the count theorem.

One can use **one deterministic balanced bit** of the whole count over \(n^4-1\) proposals. [Theorem 53.83](../../papers/transposition_identity_samplers/main.pdf#page=294) adapts the feedback rule of [Deift, Güntürk and Krahmer, equations (26)–(29)](https://arxiv.org/pdf/1001.5079#page=8) to the discrete binomial smoothing from holds. The rule starts at the middle, rounds with bounded feedback on one half and reflects on the other. It preserves half of the private-index correlation up to error \(\exp(-\Omega(h^{1/3}))\). The rule uses the exact count and gives no claim about majority or a particular digit of the residue.

The first sign itself is sufficient. The two kernels conditioned on a sign each operate on disjoint pieces of at most six letters. At a slightly earlier clock run repeated attempts of one sign on the first word and ordinary attempts on the second. These operations commute because they act on different words. The six-slot gap estimate then gives individual hidden refills. This uses the original walk and its exact clock. The two shortened records of Section 53.39 suffice in the first-sign question. The count theorem uses full endpoints.

## Spreading and one-step drift

For every fixed program \(P\), each instruction permutes a local product class with no exterior input. Set \(u(P)=\mathbb E F(X,PX)\) and \(v(P)=\mathbb E F(X,R(PX))\) for one test \(0\le F\le1\) and a fresh compulsory uniformly located refill \(R\) with the location private. Let \(A_s\) be the range of \(u\) and \(D_s\) the maximum absolute difference of \(u,v\) on programs of length at most \(s\). The conjecture is

\[
      A_s\le n^9D_{s+n^9}+2^{-n^\alpha},\qquad 0\le s\le 2T,
\]

with a common exponent and the polynomial budget quantifiers above. The comparison from the December 26 investigation is now in the paper with both proofs. Security at the earlier clock \(n^9\) implies D9, which implies B at \(T\). The converse from B at \(T\) with coefficient \(n^9\) is open. The two-trial real inequality in Section 53.20 is another sufficient condition. It uses two independent runs with the same score index.

**Unconditional part.** Fill \(p=M-m\) exterior slots by iid pads. For \(n^\epsilon\le b\le n/64\), \(p\ge n^\epsilon b^2\), a list with mean length at most \((b/32)^p\) is hit with probability \(e^{-\Omega_\epsilon(p)}\) from time \(2\lceil wb^2(\ln n)^3\rceil\) through \(T\). This holds simultaneously over every alternative in one connected insertion component under a common coupling. The list can use both pads. For a decision, apply the same bound to where it can change across a legal edge. The two regions can both be large. This avoids summing over the length of a connecting path.

The paper also handles relative boundaries within order classes, large decisions with a small low-degree part after subtracting their conditional mean, and lists projected to count vectors or wire records. Section 53.50 states the remaining sufficient restriction on tests for D9. The change to relative boundaries matters. Two isolated letters can lie at opposite ends of one order group and be unable to exchange places by a path staying in the group. Charging intermediate records in up to two intervals fixes that step. The extra volume fits inside the original absolute list budget.

**Which randomness is certified?** The results have different conditioning data. A linear change of coordinates leaves almost all proposed starts in the first sweep jointly fresh given both endpoints and the actual first start. The short complement is private. Other results extract \(\Omega(M)\) bits visible in the wire order even with the multiset, target sequence, commutation class and control histories supplied. Repeated pairs give fresh residues of halved counts. Three-letter identities let us change actual count parities for sufficiently large parts of the alphabet. These theorems do not give uniform residues of every individual gate count. See the [pair argument](colors.pdf), [wire order](inversions.pdf) and [three-letter argument](triples.pdf).

## The open computational step

An independent source would suffice if one could express the signed difference of the two program laws using fresh-step differences of total coefficient at most \(n^9\), bounded-cost efficient images of an independently hard comparison and a sufficiently small remainder. Section 53.43 gives the precise quantifiers and a variant with two trials. Section 53.44 constructs a comparison using one quantitative DDH challenge for a separate alphabet of compact reflections. It allows chosen equal-product words and public schedules. The ability to randomize group prefixes subject to one remaining product equation has no implementation here on individual iid positive Toffolis. This leaves both native D9 and the count hypothesis open.

The conditional path to Boolean iO uses B and the manuscript compiler and edit bound. Its factors include \(d^m\) for a prescribed insertion of length \(m\), the choice of a mark and an exponential path allowance in the source input length. The required stretched rate permits paying them by choosing the width polynomially large. The statistical histogram estimate and ordinary unspecified negligible security would not support this accounting. The compiler paths still await independent review.

## Algebra and changes of length

The supplied note *Exactly Two Classes of Reversible Identity Circuits* motivates the spin question. Its gate and replacement rules differ from the ones here. The [presentation](presentation.pdf) treats positive Toffolis with the four-letter equalities and the ability to insert or delete adjacent equal pairs. The resulting invariant at \(n\ge8\) consists of physical action on states of weight at least two, the spin lift and length parity. At widths four through seven the spin factor disappears. The [quantitative argument](uniform.pdf) gives a reserve \(2^{O(n)}\) in peak length. [A tree calculation](workspace.pdf) gives another bound in terms of shared wires. These results concern stabilization. The [averaged convergence result](fixed.pdf) has a doubly exponential width constant and gives no compact-length all-test theorem, even at \(M=2^n\). Section 53.49 gives large explicit families of frozen words. A compulsory update leaves each such root fixed, so these roots give zero gap on their own.

The [five-gate calculation](seven.pdf) is a finite proof with an executable dependency. Two cuts of the same identity require exactly two and three spare pairs at widths at least six. A seven-pair reserve always suffices there. The lower bound of three and upper bound of seven leave the universal optimum open. The change from four to five in **every ordinary update** has a separate polynomial clock cost in Section 53.48.

## Claim ledger

“Proved” here means an author proof including any named finite dependencies. A check in the fifth column is a same-run check, often with a separate implementation. Independent human review is pending. “Promote” means include at this scope for review. The ledger covers the research results of this run and the earlier D9 comparison integrated here.

| Claim | Status | Assumptions or scope | Evidence | Independent check or limitation | Action |
|---|---|---|---|---|---|
| D9 at the compact parameters | conjectured | A common stretched exponent against nonuniform polynomial tests | §53.18 | The converse with the original clock only gives coefficient T | keep |
| B(n⁹) implies D9, which implies B(T) | proved | Original iid law, instructions fixed before the root | §53.18 | Prefix reversal, absolute interpolation weights, budget and clock ranges checked | promote |
| Rotated and two-trial conditions separately suffice | proved | Common exponent in the respective condition | §§53.19–20, [rotation.pdf](rotation.pdf) | [clocks.jsonl](clocks.jsonl) checks the convolution and polarization | keep |
| D9 and B for tests with small boundaries | proved | Mean boundary inside the physical component, with the displayed pad regime | §53.21 | [pad.jsonl](pad.jsonl), [connector.jsonl](connector.jsonl) and the chronological subsequence identity | promote |
| Charging an order-class swap only inside that class | refuted | The original trajectory can temporarily change the order record | [boundary.jsonl](boundary.jsonl) | Two representatives with disjoint one-step neighborhoods on 13 names | reject |
| Relative boundaries and large decisions with small low-degree residuals | proved | The indicated exceptional sets and fixed degree cutoff | §§53.23–24 and 53.50, [dense.pdf](dense.pdf) | Enlargement by two intervals, exponential moment and conditional centering checked | promote |
| Jointly fresh terminal bits and one public map for insertions | proved | Separate observation models, no disclosure of the omitted complement | §§53.25–26 | [extract.jsonl](extract.jsonl) and [pad.jsonl](pad.jsonl), including small rank ranges | keep |
| Unordered count lists and wire records after forgetting order | proved | Independent walk continuation and the stated side data | §§53.27–29, [colors.pdf](colors.pdf), [inversions.pdf](inversions.pdf) | [colors.jsonl](colors.jsonl), [inversions.jsonl](inversions.jsonl), [connector.jsonl](connector.jsonl) | promote |
| Counts modulo even integers for large predetermined buckets | proved | Minimum mass and modulus bounds of §53.28 | [triples.pdf](triples.pdf) | [triples.jsonl](triples.jsonl) checks identities, two-tag proposals and the diagonal bound in finite examples | promote |
| Terminal erasure and product, wire and deletion comparisons | proved | Each comparison retains its specified bits or preparatory resampling | §§53.22, 53.30–36 and 53.38 | [erasure.jsonl](erasure.jsonl), [records.jsonl](records.jsonl), [center.jsonl](center.jsonl) and [critical.jsonl](critical.jsonl) | keep |
| One first location bit characterizes B | proved | Same stationary experiment and T, sample a start even on a hold | §53.37 | [location.jsonl](location.jsonl) and [bias.jsonl](bias.jsonl), 31,375 six-slot patterns tested | promote |
| One bit with two shortened records characterizes B | proved | Guards, name selector, literal blocks and deletion rules as specified | §53.39 | [locrecords.jsonl](locrecords.jsonl) and [critical.jsonl](critical.jsonl) | keep |
| Almost all first-sweep coordinates jointly fresh after a linear change | proved | First start retained, remaining complement private | §53.40 | [trace.jsonl](trace.jsonl) checks posterior splitting and 64,077 cyclic row combinations | promote |
| A private uniform index and the square root modulus characterize B | proved | h polynomial with a fixed positive lower exponent through n^(8+o(1)), actual binomial reference | §53.41 | [residue.jsonl](residue.jsonl) checks 650 averages, 9,396 interpolation moments and 5,060 binomial bounds | promote |
| Small moduli have stretched statistical hiding | proved | Fixed power saving below the square root, ordinary holds included | §53.41 | Direct held-start binomial calculation and [residue.jsonl](residue.jsonl) | promote |
| Full proposal histogram has an inverse polynomial bound for balanced groups of appropriate size | proved | Partition fixed before the walk, entire first h proposals for h up to T | §53.42 | [histogram.jsonl](histogram.jsonl) verifies 22,504 signed terms, entropy and reciprocal moments | promote |
| One deterministic balanced bit of the unordered count characterizes B | proved | Odd prefix length in the count theorem, for example n⁴−1. Holds are counted. | Theorem 53.83 | [rounding.jsonl](rounding.jsonl) checks 2,144 filter moments and 1,646 shifted binomial laws | promote |
| Signed identity implies D9 | conditional | Common efficient comparison maps, coefficients and matching source security | §53.43 | Traced factors and test budget. The native maps are missing | keep |
| Chosen equal-product words are hidden for reflection gates | conditional | Quantitative DDH, public prime-order setup and coverage | §53.44 | [benchmark.jsonl](benchmark.jsonl) checks the sampler, group formula and counts only | keep |
| Stabilized classification, including the spin threshold | proved | Positive Toffolis and variable reserve, finite base checks | §53.45, [presentation.pdf](presentation.pdf) | [balls.jsonl](balls.jsonl), [faceproof.jsonl](faceproof.jsonl), [fullwide.jsonl](fullwide.jsonl) and [support_checks.jsonl](support_checks.jsonl) | promote |
| All-test convergence at fixed and slowly growing widths | proved | Stationary mean over roots, explicit width dependence | §53.46, [fixed.pdf](fixed.pdf), [uniform.pdf](uniform.pdf) | Checked the growth of the comparison cost against M=2n⁴+5 and M=2ⁿ | keep |
| Larger initial rewrites at the original clock | conditional | B, the indicated support or tree bound, and the prescribed insertion cost | §53.47, [workspace.pdf](workspace.pdf) | Checked the additive reserve, boundary size and unused wires separately | keep |
| Two spare pairs suffice for all five-slot equalities | refuted | Even allowing extra wire names | §53.48, [seven.pdf](seven.pdf) | [inventory.jsonl](inventory.jsonl) checks every window in a closed set of 3,280,743,910 words on 16 wires | reject |
| Seven spare pairs suffice for all five-slot equalities on at least six wires | proved | Finite classification and physical rewrite verification | §53.48, [seven.pdf](seven.pdf) | [orbits.jsonl](orbits.jsonl) matches 30,776 classes. [proof_paths19.jsonl](proof_paths19.jsonl) and [scalar.jsonl](scalar.jsonl) check all 237,960 cuts | promote |
| Further reduction of the universal upper bound | unresolved | Search over the recorded rule sets, parameters and caps | [reserves.jsonl](reserves.jsonl), [shortcuts.jsonl](shortcuts.jsonl) | No improved certificate for all seven cuts with peak 19 | inconclusive |
| Four- and five-window security transfer after polynomial clock changes | conditional | Security for the source walk and explicit time inequalities | §53.48 | Marked edit is transferred separately using the reserve proof | keep |
| A large stabilized class can have many frozen roots | proved | Positive gates, four-slot physical edits | §53.49 | [frozen.jsonl](frozen.jsonl) and [identity_core.jsonl](identity_core.jsonl), including the joins | keep |
| A reduction of native B from a standard computational assumption | unresolved | Full syntax, common stretched exponent | §§53.43–44 and 53.50 | The independent source argument changes the alphabet | inconclusive |
| Boolean iO from these results | conditional | B or a sufficient condition and the manuscript compiler and path bound | §§53.4–6 | Rechecked precision losses. Independent review of the paths remains due | keep |

## Reproduction

The eight-hour investigation began on 26 December 2026 at 19:20 UTC at commit `33810ef56aab5bf147e8f9d96dc4f1376206af8e`. All code uses the Python 3.14.4 standard library or GNU C++20 with g++ 15.2.0. The documentation used latexmk 4.87, pdfLaTeX and TikZ. The calculations are deterministic, with no Monte Carlo samples or random seeds. The [driver](reproduce.sh) supplies exact arguments, compile flags, node caps, alphabets and input scripts. Several searches use a fixed enumeration order. The large files stay in a private scratch directory.

Run from this directory. The following sequence includes the optional historical and negative searches. It compares all replayed JSONL outputs byte for byte with the recorded files. The structured claim ledger is a summary drawn from the paper and those files.

```bash
work=$(mktemp -d)
for stage in main history targets optional reserves shortcuts pilots assertions pdf
do
    nice -n 19 bash reproduce.sh "$stage" "$work" || exit 1
done
sha256sum "$work"/data/{relators.jsonl,reverse.jsonl,island.bin}
for doc in *.pdf
do
    cmp <(pdftotext -layout "$doc" -) <(pdftotext -layout "$work/replay/$doc" -) || exit 1
done
make -C ../../papers/transposition_identity_samplers main.pdf identity_transposition_samplers.pdf
```

For a short run use the independent stages `checks` and `algebra`. Stage `main` runs both, creates the two enumerations, checks the lower bounds, constructs and verifies the 19-slot certificates. It consumes the eight compact witnesses in [targeted.paths](targeted.paths). Stage `targets` recreates those witnesses by search and compares them with the supplied list. The truth-table verification of each witness is independent of its discovery procedure. The old 37- and 23-slot assemblies are preserved in `history`. Only the 19-slot result is used for the current upper bound. The `scalar` stage included in `main` checks the same expanded paths with direct 512-state actions. The optional `assertions` stage rebuilds the algebra, inventory and closure checks with GNU library assertions and the undefined-behavior sanitizer. Running the historical checks is optional. They depend on the files created by the main run. Some deterministic stages run for tens of minutes.

| Regenerated large file | SHA-256 |
|---|---|
| Primary enumeration | `8ad716a0d3e5f453709ff321d32c12aacad35e1c8b52ee60908a148efcdba176` |
| Second enumeration | `ebd80b52bac633b5853e50d889c29d0dacf2df76124f392693cfbff71c5d7a36` |
| Separating set for the shifted cut | `076aee004cc1b3647c9a43bf47e5b4e77982a9c1da7a019dfc407d4cce71900e` |

### Verification scope

- The primary and alternate enumerators examined 66,424,917,829 and 94,582,576,372 assignments respectively at length ten. Their different early reductions left 47,592 and 39,210 representatives. After relabeling, rotation and reversal they agreed on all 30,776 classes. The primary table has five cuts per representative. The literal verifier checked 1,627,600 four-letter transitions, with a maximum of 951 per cut and no missing cut. Exactly seven of these certificates reach 19 letters. A second evaluator [scalar.py](scalar.py) uses the expansion procedure only to supply proposed paths. It checks every padded endpoint, boundary, width and step directly with integer state tables, choosing the verification window from the last changed position. All counts including the peaks agree.
- The shifted lower-bound cut is verified separately by counting the allowed completions at every exterior of a separating set. It uses 4,486,148 orbits on sixteen names. The proof transports arbitrary width paths to these names. A breadth first ball calculation independent of the coset scans also gives the four-wire base bound. The displayed paths of 17 and 52 moves were separately evaluated on all states.
- The short scripts [residue.py](residue.py), [histogram.py](histogram.py) and [rounding.py](rounding.py) check noncommuting examples, exact moment identities and signed probability expansions. The floating checks of the complex and entropy formulas record their tolerances in the raw rows. The proof of the disk estimate, the likelihood bound, all asymptotic comparisons and all security implications are mathematical arguments. The experiments have no power to certify their asymptotic validity.
- For comparable observations of terminal syntax the checks include all states on small supports, target and control multiplicities, parity, isolated pairs, commuting orders, exceptional involutions, cycle and support restrictions and wire relabeling. Both arms have the same physical action pathwise. Sign, cycle counts, fixed points, support of the permutation and every representation character therefore agree. The support and counts of **printed gates** can change. They are subject only to the scoped results above. Exhaustive splitting of paths in two still has length of order \(T\) on each side and a branching search space exponential in the half length. This observation supplies no lower bound for efficient inference. The proofs concern distributions and functional correctness. No path-recovery hardness assumption is used.

### Negative and corrected checks

A restricted commutation search exhausted 47,274 entries. A second search crossed 2,200,000 and the seven-generator coset stage reached a two-million-name cap. The longer subgroup jumps and a direct ball check give the successful arguments. The optional normalization, alphabet, centralizer and small-space searches never furnished a smaller universal reserve. Of 164 probe instances for the reserve calculation two proposed intermediate equalities fail direct product checks. The final derived-rule search uses the 19-slot table only to identify cheaper relators. Its seven-slot search returned no candidates and the nine-slot search returned four already covered with peak 15. They remain unchecked as compressed paths and play no role in the proof. A failed bounded search implies no nonexistence theorem.

The initial enumerator for short signed histories used the wrong accumulator for one observation. The rank check also needed explicit zero padding. Both checks were corrected and replayed. The relative-boundary correction and its regression are recorded above. The proof for frozen words treats the possible reuse of an arm name four positions later. The current driver separates unresolved discovery cases from the files created by the historical verification, so verification cannot remove a later search input. The high-peak path reader for the optional shortcut search now handles entries longer than its machine word.

## File inventory

The names below are relative to the repository root or the indicated directory. The four pre-existing untracked research directories for the December 25 worst-case, balanced-permutation and equivariant-permutation work and the earlier December 26 drift study were left untouched. The file list covers the additions and modifications from this run only.

### Manuscript files

In `papers/transposition_identity_samplers/` the changed files are `README.md`, `main.tex`, `main.pdf`, `identity_transposition_samplers.pdf`, `sections/introduction.tex`, `sections/next_steps.tex` and the following new sections.

- [stationary_averaging.tex](../../papers/transposition_identity_samplers/sections/stationary_averaging.tex)
- [stationary_benchmark.tex](../../papers/transposition_identity_samplers/sections/stationary_benchmark.tex)
- [stationary_counts.tex](../../papers/transposition_identity_samplers/sections/stationary_counts.tex)
- [stationary_critical.tex](../../papers/transposition_identity_samplers/sections/stationary_critical.tex)
- [stationary_drift.tex](../../papers/transposition_identity_samplers/sections/stationary_drift.tex)
- [stationary_erasure.tex](../../papers/transposition_identity_samplers/sections/stationary_erasure.tex)
- [stationary_examples.tex](../../papers/transposition_identity_samplers/sections/stationary_examples.tex)
- [stationary_extract.tex](../../papers/transposition_identity_samplers/sections/stationary_extract.tex)
- [stationary_five.tex](../../papers/transposition_identity_samplers/sections/stationary_five.tex)
- [stationary_histogram.tex](../../papers/transposition_identity_samplers/sections/stationary_histogram.tex)
- [stationary_location.tex](../../papers/transposition_identity_samplers/sections/stationary_location.tex)
- [stationary_location_records.tex](../../papers/transposition_identity_samplers/sections/stationary_location_records.tex)
- [stationary_mask.tex](../../papers/transposition_identity_samplers/sections/stationary_mask.tex)
- [stationary_parity.tex](../../papers/transposition_identity_samplers/sections/stationary_parity.tex)
- [stationary_product_step.tex](../../papers/transposition_identity_samplers/sections/stationary_product_step.tex)
- [stationary_projected_targets.tex](../../papers/transposition_identity_samplers/sections/stationary_projected_targets.tex)
- [stationary_record_chain.tex](../../papers/transposition_identity_samplers/sections/stationary_record_chain.tex)
- [stationary_record_drift.tex](../../papers/transposition_identity_samplers/sections/stationary_record_drift.tex)
- [stationary_residue.tex](../../papers/transposition_identity_samplers/sections/stationary_residue.tex)
- [stationary_source.tex](../../papers/transposition_identity_samplers/sections/stationary_source.tex)
- [stationary_stabilization.tex](../../papers/transposition_identity_samplers/sections/stationary_stabilization.tex)
- [stationary_targets.tex](../../papers/transposition_identity_samplers/sections/stationary_targets.tex)
- [stationary_trace.tex](../../papers/transposition_identity_samplers/sections/stationary_trace.tex)
- [stationary_two_deletions.tex](../../papers/transposition_identity_samplers/sections/stationary_two_deletions.tex)
- [stationary_unmarked.tex](../../papers/transposition_identity_samplers/sections/stationary_unmarked.tex)
- [stationary_wire_bit.tex](../../papers/transposition_identity_samplers/sections/stationary_wire_bit.tex)

### Research files

In `experiments/20261226-192101-spreading-and-hiding/` there are 177 files including this report.

**Plan and report**

[plan.md](plan.md) · [report.md](report.md)

**Proof sources**

[colors.tex](colors.tex) · [dense.tex](dense.tex) · [fixed.tex](fixed.tex) · [guide.tex](guide.tex) · [inversions.tex](inversions.tex) ·
[preamble.tex](preamble.tex) · [presentation.tex](presentation.tex) · [rotation.tex](rotation.tex) · [seven.tex](seven.tex) · [triples.tex](triples.tex) ·
[uniform.tex](uniform.tex) · [workspace.tex](workspace.tex)

**Reading copies**

[colors.pdf](colors.pdf) · [dense.pdf](dense.pdf) · [fixed.pdf](fixed.pdf) · [guide.pdf](guide.pdf) · [inversions.pdf](inversions.pdf) ·
[presentation.pdf](presentation.pdf) · [rotation.pdf](rotation.pdf) · [seven.pdf](seven.pdf) · [triples.pdf](triples.pdf) · [uniform.pdf](uniform.pdf) ·
[workspace.pdf](workspace.pdf)

**C++ searches and checks**

[closure.cpp](closure.cpp) · [cosets.cpp](cosets.cpp) · [extra.cpp](extra.cpp) · [face.cpp](face.cpp) · [five.cpp](five.cpp) ·
[inventory.cpp](inventory.cpp) · [literal.cpp](literal.cpp) · [local.cpp](local.cpp) · [packed5.cpp](packed5.cpp) · [paths.cpp](paths.cpp) ·
[retry.cpp](retry.cpp) · [reverse.cpp](reverse.cpp) · [shortcuts.cpp](shortcuts.cpp) · [shuttle.cpp](shuttle.cpp) · [wide.cpp](wide.cpp)

**Python checks and assembly**

[alphabets.py](alphabets.py) · [assemble.py](assemble.py) · [balls.py](balls.py) · [benchmark.py](benchmark.py) · [bias.py](bias.py) ·
[boundary.py](boundary.py) · [center.py](center.py) · [centralizer.py](centralizer.py) · [classify.py](classify.py) · [clocks.py](clocks.py) ·
[colors.py](colors.py) · [compose.py](compose.py) · [connector.py](connector.py) · [critical.py](critical.py) · [erasure.py](erasure.py) ·
[extract.py](extract.py) · [faceproof.py](faceproof.py) · [fill_count.py](fill_count.py) · [focus.py](focus.py) · [frozen.py](frozen.py) ·
[grids.py](grids.py) · [histogram.py](histogram.py) · [identity_core.py](identity_core.py) · [inversions.py](inversions.py) · [island.py](island.py) ·
[location.py](location.py) · [locrecords.py](locrecords.py) · [orbits.py](orbits.py) · [pad.py](pad.py) · [proof_paths.py](proof_paths.py) ·
[records.py](records.py) · [reserves.py](reserves.py) · [residue.py](residue.py) · [rigid.py](rigid.py) · [rigid_cycle.py](rigid_cycle.py) ·
[rotate.py](rotate.py) · [rounding.py](rounding.py) · [scalar.py](scalar.py) · [shortcuts.py](shortcuts.py) · [shorten.py](shorten.py) ·
[support_checks.py](support_checks.py) · [trace.py](trace.py) · [triples.py](triples.py) · [varied.py](varied.py)

**Inputs**

[bunts.in](bunts.in) · [conjugate.in](conjugate.in) · [contexts.in](contexts.in) · [custody.in](custody.in) · [extra.in](extra.in) ·
[group.in](group.in) · [macros.in](macros.in) · [nested.in](nested.in) · [pairs.in](pairs.in) · [parts.in](parts.in) ·
[reuse.in](reuse.in) · [seven.in](seven.in) · [shut.in](shut.in) · [swaps.in](swaps.in) · [tight.in](tight.in) ·
[toggle.in](toggle.in)

**Replay**

[reproduce.sh](reproduce.sh)

**Path witnesses**

[targeted.paths](targeted.paths)

**Structured results**

[assembled.jsonl](assembled.jsonl) · [assembled19.jsonl](assembled19.jsonl) · [assembled23.jsonl](assembled23.jsonl) · [balls.jsonl](balls.jsonl) · [benchmark.jsonl](benchmark.jsonl) ·
[bias.jsonl](bias.jsonl) · [boundary.jsonl](boundary.jsonl) · [center.jsonl](center.jsonl) · [centralizer.jsonl](centralizer.jsonl) · [checks_pilot.jsonl](checks_pilot.jsonl) ·
[classify.jsonl](classify.jsonl) · [clocks.jsonl](clocks.jsonl) · [closure5.jsonl](closure5.jsonl) · [closure6.jsonl](closure6.jsonl) · [closure7.jsonl](closure7.jsonl) ·
[closure9.jsonl](closure9.jsonl) · [colors.jsonl](colors.jsonl) · [compose.jsonl](compose.jsonl) · [connector.jsonl](connector.jsonl) · [cosets.jsonl](cosets.jsonl) ·
[critical.jsonl](critical.jsonl) · [cut1.jsonl](cut1.jsonl) · [erasure.jsonl](erasure.jsonl) · [extract.jsonl](extract.jsonl) · [face.jsonl](face.jsonl) ·
[faceproof.jsonl](faceproof.jsonl) · [fill_count.jsonl](fill_count.jsonl) · [fix.jsonl](fix.jsonl) · [frozen.jsonl](frozen.jsonl) · [full.jsonl](full.jsonl) ·
[fullwide.jsonl](fullwide.jsonl) · [helper.jsonl](helper.jsonl) · [histogram.jsonl](histogram.jsonl) · [identity_core.jsonl](identity_core.jsonl) · [inventory.jsonl](inventory.jsonl) ·
[inversions.jsonl](inversions.jsonl) · [island.jsonl](island.jsonl) · [last.jsonl](last.jsonl) · [literal.jsonl](literal.jsonl) · [literal9.jsonl](literal9.jsonl) ·
[location.jsonl](location.jsonl) · [locrecords.jsonl](locrecords.jsonl) · [narrow.jsonl](narrow.jsonl) · [nat.jsonl](nat.jsonl) · [new.jsonl](new.jsonl) ·
[odd.jsonl](odd.jsonl) · [orbits.jsonl](orbits.jsonl) · [pad.jsonl](pad.jsonl) · [pilot.jsonl](pilot.jsonl) · [plain.jsonl](plain.jsonl) ·
[prefix7.jsonl](prefix7.jsonl) · [proof_paths.jsonl](proof_paths.jsonl) · [proof_paths19.jsonl](proof_paths19.jsonl) · [proof_paths23.jsonl](proof_paths23.jsonl) · [reach5.jsonl](reach5.jsonl) ·
[records.jsonl](records.jsonl) · [reserves.jsonl](reserves.jsonl) · [residue.jsonl](residue.jsonl) · [results.jsonl](results.jsonl) · [rigid.jsonl](rigid.jsonl) ·
[rigid_cycle.jsonl](rigid_cycle.jsonl) · [rotate.jsonl](rotate.jsonl) · [rounding.jsonl](rounding.jsonl) · [scalar.jsonl](scalar.jsonl) · [shortcuts.jsonl](shortcuts.jsonl) ·
[shorten.jsonl](shorten.jsonl) · [sixwords.jsonl](sixwords.jsonl) · [small.jsonl](small.jsonl) · [special.jsonl](special.jsonl) · [support_checks.jsonl](support_checks.jsonl) ·
[totals.jsonl](totals.jsonl) · [trace.jsonl](trace.jsonl) · [triples.jsonl](triples.jsonl) · [varied.jsonl](varied.jsonl) · [wide.jsonl](wide.jsonl)

### Navigation files

The map changes are `PROJECT_MAP.md` and the following files in `notes/project-map/`.

- `catalogue.json`
- `COVERAGE.md`
- `RESULTS.md`
- `TARGETS.md`
- [integration-2026-12-27-stationary-drift.md](../../notes/project-map/integration-2026-12-27-stationary-drift.md)
