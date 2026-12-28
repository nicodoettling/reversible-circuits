# Can a public circuit have a hard balanced image?

25 December 2026. Start 10:38:21 UTC. The prior [balanced promise](../20261225-082050-worst-case-b/permutation.pdf#page=2) and the [main physical comparison](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex) fix the reference experiment. All results here are author arguments for review. The previous experiment remains separate.

**Verdict — keep as research arguments for review.** Start with the [seven-page synthesis](guide.pdf). The original balanced decision now has a public family with an unconditional average-case lower bound against constant-depth AND/OR/NOT tests. Another family has an exact reduction from worst-case membership in an index-two subgroup to testing ordinary iid layer descriptions. The second result requires a physically compatible presentation with independent hardness. The existence of such small ordinary circuits, the full polynomial-solver lower bound and B remain unresolved. All positive results for changed kernels, oracle gates or restricted solver classes are separate.

## Preferred formulation

The [last choice of an exactly mixing walk](last.pdf) needs just two public permutations and their inverses. On s-bit names take the fair transition K. Require Kˢ to be exactly uniform and the real rank of K at time s−1 to be two. There is a unique length-s path from the fixed origin to each name. Require the endpoints reached by paths ending in zero to have the original signed counts. The two public branches then give the promised balanced double or permutation according to the last bit for a single uniform name. Among all 967,680 ordered pairs on eight vertices mixing exactly at three steps, one third satisfy the rank condition. A test of the complete code with average success 1/2+ε gives that success on every target, and a worst-case path solver uses O(s log(2s)/ε²) calls. The auxiliary walk is a way to index public circuits. Exact mixing of the physical walk is never assumed. [An eight-state example](last.pdf#page=6) shows that exact mixing alone can leave four distinct penultimate supports.

## Results to read first

1. [Public names with independent layers](layers.pdf#page=3) give a randomized reduction with one call and exactly preserved success. A single additional linear operation yields a worst-case unique search formulation at [explicit search budgets](layers.pdf#page=4). The whole code and all private-looking layer constants are public. The [oracle equivalence](layers.pdf#page=5) allows adaptive addition of two unknown names. Its proof deals with the last root with nonzero coefficient in a comparison. It requires the stronger ordinary history inequality at subexponential budgets and only allows gates at the current width.
2. [Transport between actual tapes](transport.pdf) improves the constructive matching rate to an unmatched fraction of order at most 1/√n. [Deterministic packing](packing.pdf) puts every remaining mismatch at one dyadic prefix using a cover by indexable failure events. It removes the polynomial advice in the first version. The [public reduction](residual.pdf#page=3) uses exactly one unused bit. The same unknown smaller circuit is used on every input. Signed counts cancel on matched indices, and are twice the smaller counts on the exceptional index. The reduction and its reverse on the designated template have no loss in success. The residual record comparison and B have identical signed differences up to the factor 2⁻ʰ and finite rounding. All the remaining distinguishing signal can live on that prefix.
3. [Public routing networks](routing.pdf) give a positive unconditional benchmark and its upper bound. Success on iid layers transfers to every instance, and the decision is complete for nonuniform NC¹ at width six and deterministic logspace at growing width. [Barrington, Theorems 1 and 2](https://people.cs.umass.edu/~barring/publications/bwbp.pdf#page=3) supplies the constant-width result. The lower bound for average-case AC⁰ tests follows from [Håstad, Corollary 3.2](https://people.kth.se/~johanh/paritycorr.pdf#page=4). Ordinary polynomial solvers can follow the routed wire. This benchmark alone cannot support B.
4. [How few linear bits can qualify](directions.pdf) bounds the count of eligible hyperplanes for any fixed naming by 4/Δ²−1 when the implemented variation distance Δ is positive. One especially chosen bit can meet the counts. A random linear bit is a different proposal.
5. [Exact verification](recognition.pdf) is C₌P-complete even for doubles with a fixed form of overwrite and both separate endpoint marginals balanced. The normalized problem with exact conditional samplers is SZK-complete by [Sahai and Vadhan, Theorem 3.1](https://web.cs.ucla.edu/~sahai/work/web/2003%20Publications/J.ACM2003.pdf#page=13). Both results concern checking the condition. A solver receives a valid promise in the problem of interest.
6. [A nearby joint law](near.pdf) supplies genuine conditional hardness from a walk-independent problem. It changes the joint law by O(1/√n) in variation, keeps both reference marginals exactly with the 1/8-lazy insertion, and gives a separate compulsory version with a weaker marginal guarantee. The variation distance between the two modified terminal laws is Θ(1/√n). Even this vanishing change can be large relative to the required stretched precision.

## Earlier building blocks

| Claim | Status and dependency | Scope |
| --- | --- | --- |
| [One public template](classes.pdf#page=3) | Proved conditional on an exact integer identity for the desired tape map | One target half-image for all NO descriptions. A solver with advantage ε on every promised description yields success at least 1/2+ε/2 on every input of a two-class membership problem. All circuit gates and constants are public. |
| [Group action interpretation](actions.pdf) | Proved comparison to [D’Alconzo, Flamini and Gangemi, Definition 5 and Figure 2](https://eprint.iacr.org/2023/723.pdf#page=7) under additional assumptions | Two equal orbits, fixed public data, a full binary encoding and efficient bijective orbit enumerations. Use nonuniform classical security at a common stretched exponent. The published definition by itself does not provide these extra conditions. |
| [A fixed balanced half of the outputs](public.pdf#page=5) | Conditional equivalence under a separate length-preserving very-small-image lower bound and the project’s quantitative Boolean release theorem | For an efficiently generated exact double cover of a fixed half, public-code hardness is equivalent to indistinguishability of one raw sample from uniform. The latter already implies B before using the compiler. This does not give a sample proof for the actual walk. |
| [A matched part of mass 1−o(1)](matching.pdf) | Proved for review for the actual binary Toffoli walk | Polynomial-time indexing and inversion on common tapes at a short prefix. This realizes the first-bit count identity with an easy bit. If the remaining fields are conditionally uniform, exact balance forces early balance. |
| [A separate stationary benchmark](classes.pdf#page=5) | Proved equivalence for review | A two-projection heat bath with rare independent flags. Hiding, public-code hardness of the fixed family and two-class membership hardness are equivalent with polynomial losses and a change of exponent. Statistical distance is at least inverse polynomial. |
| [Positive Toffoli words](toffoli.pdf) | Proved conditional on the separate class hardness, for a modified experiment | All steps use legal four-slot substitutions with the right stationary one-step pair distribution. The first at most 8(M−3) attempts use shared randomness. Subsequent independent attempts and even their full trajectory can be public. |
| [Sparse changes](sparse.pdf) | Proved for review for two modified experiments | For any fixed 0<δ<1, both use O(n^δ) exceptional instructions with stretched-small tail. One preserves exact stationary step pairs. The other preserves all iid locations and holds. The actual independent walk remains open. |
| [A lower bound with random class tables](separation.pdf) and [with a genuine group action](group.pdf) | Proved for review in a common classical oracle model | The class problem can remain hard with the optimal sign table for the ordinary physical B problem. The original matching defect then cannot beat the physical variation distance except by an exponentially small additive amount. This rules out a generic shared-oracle transfer under the project compiler and NP ≠ coNP. It does not rule out an ordinary proof using the encoding. |

## Fixed conventions

Even n at least 26, M=2n^4+5, T=M^3. Positive Toffolis use three distinct wires, two unordered controls, and rightmost-first composition. Both public words and the nonwrapping location are visible. A uniform redraw on the four-slot product class includes self. The extra initial update at the mark is compulsory just at label one. An ordinary attempt holds with probability 1/2, otherwise doing a fresh uniform-window redraw. The relevant length is the number of wires. None of the explicit-transposition sampling results is taken as security evidence for these circuits.

## Repository state

Base commit `33810ef56aab5bf147e8f9d96dc4f1376206af8e`. Only this experiment is being edited. The prior directory `experiments/20261225-082050-worst-case-b/` was already untracked when this work began. No change to the main paper, skill or sampler.


## Additional reductions

The [graph question](parity.pdf#page=2) takes any fixed permutation P and asks for worst-case hardness of distinguishing a permutation from an exact two-to-one map onto the graph of one preimage bit of P. It has no reference to a walk. A single forward re-encoding and bit mask satisfying the integer counts transfer that premise to the balanced promise with no loss in the worst-case margin. The [visible parity construction](parity.pdf#page=5) for both sparse variants satisfies these counts for every P. With a revealed checkpoint it gives statistical gap at least 1/4−o(1) and computational hiding equivalent to the hard-core predicate condition. The hard-core fact for an appropriate transform of a sufficiently strong one-way permutation uses [Goldreich–Levin in Trevisan, Lemma 44](https://theory.stanford.edu/~trevisan/books/crypto.pdf#page=66). Hiding a bit and recognizing arbitrary public programs are separate questions unless additional hypotheses hold.

The [named vector space problem](cosets.pdf) gives a sufficient premise for length-preserving lossiness. Distinguish membership in a binary subspace from a specified basis translate for every direction, using public addition and basis names. It has its own generic classical oracle lower bound. This addresses one independent input to the fixed-image theorem and does not supply a balanced preimage bit on actual tapes.


## Claim ledger

The status “proved” refers to the author arguments linked here. No external referee or independent formal verification is implied. The check column records an independent calculation or a boundary check within the run. “Keep” retains a research result for review.

| Claim | Status | Assumptions | Evidence | Check | Action |
| --- | --- | --- | --- | --- | --- |
| A last path bit is sufficient for a fully public template | Proved implication | Auxiliary exact mixing and rank two, plus the single physical sign equation | [Two permutations](last.pdf) | Every pair on two, four and eight vertices by direct enumeration or conjugacy, nonfixed origins | Keep. No hard compatible ordinary pair known |
| Worst-case coordinates reduce to average testing of ordinary public codes | Proved implication | A binary space on actual names, basis, addition, the stated operator and zero counts on the indicated half | [Layer theorem](layers.pdf#page=4) | All 2-bit and 3-bit namings, fields through degree 7 | Keep. Existence with ordinary hardness remains open |
| One mark can be followed by two displaced positions and the two tapes matched efficiently | Proved | Original independent sampler, no hardness premise | [Transport](transport.pdf#page=5) | Interior moments including distance one, inverse ranks on complete and incomplete blocks | Keep |
| Deterministic indexing without good-offset advice | Proved | Ordinary finite rank model | [Packing](packing.pdf) | Overlapping covers, cyclic shifts, positional permutations and stopped counts | Keep. No efficiency claim for arbitrary predicates |
| Testing public programs on one exceptional prefix suffices | Proved | One unused bit, deterministic indexing | [Residual](residual.pdf#page=4) | All 40,320 permutations and 176,400 doubles at three bits, including 153,720 invalid doubles | Keep the restricted equivalence |
| Random layers are hard on average for constant-depth AND/OR/NOT tests | Proved | Håstad correlation theorem, one-hot public slots | [Routing](routing.pdf#page=5) | Exact masks at widths 2 and 4 and explicit forest words | Keep the shallow lower bound. Reject this family for general hardness |
| A generic linear bit is sufficient for the counts | Obstruction | If there are stretched-exponentially many such bits at all widths, use the common-suffix compiler inputs and NP ≠ coNP | [Directions](directions.pdf) | All two-record functions with balanced total sign through three bits | Retain only the possibility of a specially chosen direction |
| Exact balance can be checked by one counting equality and is complete for C₌P | Proved | Validity is tested on off-promise inputs as well | [Recognition](recognition.pdf) | Separate endpoint signs and activated counts | Keep. No promise lower bound follows |
| One worst-case bit is enough for the complementary three-code problem | Proved one direction, conditional converse | Reverse uses regular compression and project release after B | [Disjoint Images](images.pdf) and [Barak, Lindell and Vadhan, Definition 6.5](https://eccc.weizmann.ac.il/report/2004/083/download/#page=36) | Branch multiplicities and centering | Keep the direct reduction |
| Hardness for the full union implies uniform image-bit prediction hardness, which implies B | Proved, reverse of first arrow conditional | Reverse uses regular compression and quantitative release | [Range](range.pdf) | Images, unequal implementations and telescoping | Keep the quantifiers over H |
| Publishing all raw bits from a forward sampler | Conditional | Uniform marginal, exact aggregate counts, individually indexed preimages and hidden bit plus hard-core pad | [Aggregate](aggregate.pdf) | A new efficiently reversible draw would force statistical hiding | Keep the distinction between forward and inverse |
| Two-move search reduces to one bit and one target constant | Proved implication | Compatible naming and subexponential worst-case search budget | [Paths](paths.pdf) | Exact moves and relative translations through 3-bit presentations | Keep. No compact hard presentation shown |
| Oracle equivalence and limitations of an independent action | Proved within stated classical models | Strong history-score assumption in the positive direction | [All widths with row tables](tables.pdf), [two moves](constrained.pdf), [addition](layers.pdf#page=5), [independence obstruction](group.pdf) | Repeated and fresh names, last nonzero root, simultaneous circuit union bound | Keep only stated interfaces |
| Reindexing by decomposition | Conditional | Quantitative release and transformed-key hiding, [Shmueli and Zhandry, July 2025, Definition 37 and Lemma 40](https://opencryptology.org/2025/486/versions/20250716T143701Z.pdf#page=53) | [Order](order.pdf) and [spare-branch obstruction](spare.pdf) | All paired orders through six points and generated subgroups through five points | Keep the distinction from choosing a hard half |
| Reindexing arbitrary public orders | Conditional | Release and a sampled or worst-case auxiliary loss problem with the specified key assumptions | [Arbitrary](arbitrary.pdf), [improved threshold](bits.pdf) | Exact per-round collision probabilities, arbitrary fiber lists through four points | Keep the exponent strictly below 1/2 |
| A single lost bit suffices in the compact inverse case | Conditional | Private low-image membership, small relative inverse, release, inverse-capable transformed keys and auxiliary hardness | [Component argument](components.pdf) | All capped components through four points and full inverse swaps outside the active set | Keep. No implication from ordinary PRPs alone |
| Actual terminal hiding and public balanced hardness for modified trajectories | Conditional on two-class hardness | Shared randomness at specified positions | [Parity](parity.pdf), [join](join.pdf), [vanishing variation](near.pdf) | Marginal symmetries, exact integer counts and small reversible pairings | Keep the benchmark. Reject transfer by marginals alone |

## First remaining question

On the smaller domain in [the residual experiment](residual.pdf#page=2), can one realize a pair of reversible moves with the two matrix identities and exact signed counts, while retaining independently justified worst-case bit or search hardness? The [named binary space](layers.pdf) is a sufficient presentation. The search version uses the [specified matrix and amplification budget](layers.pdf#page=4). The signed counts are the only sampler-dependent hypothesis in this reduction. One cannot infer them merely from hard membership in an unrelated code. The projected hard-decision implication to B needs no program obfuscator. A separate use of the project's Boolean path and compiler results is required for iO.

## Reproduction

Run `bash verify.sh` in this directory. The checks use Python 3.14.4 and its standard library, no packages, no randomness and no seed. Each command below regenerates the same raw rows in standard output. Parameters and all loop bounds are fixed in the scripts. The script sends their output to a temporary directory for comparisons, rebuilds every document, checks PDF text and target page ranges, and compares this inventory with all files in the experiment. No production sampler or random generator is being benchmarked. Passing the enumerations proves only those finite identities.

| Command | Raw output | Rows |
| --- | --- | --- |
| `python3 -B check_bits.py > bits.jsonl` | [bits.jsonl](bits.jsonl) | 12 |
| `python3 -B check_classes.py > results.jsonl` | [results.jsonl](results.jsonl) | 22 |
| `python3 -B check_components.py > components.jsonl` | [components.jsonl](components.jsonl) | 19 |
| `python3 -B check_cosets.py > cosets.jsonl` | [cosets.jsonl](cosets.jsonl) | 12 |
| `python3 -B check_directions.py > directions.jsonl` | [directions.jsonl](directions.jsonl) | 17 |
| `python3 -B check_images.py > images.jsonl` | [images.jsonl](images.jsonl) | 7 |
| `python3 -B check_join.py > join.jsonl` | [join.jsonl](join.jsonl) | 25 |
| `python3 -B check_last.py > last.jsonl` | [last.jsonl](last.jsonl) | 7 |
| `python3 -B check_layers.py > layers.jsonl` | [layers.jsonl](layers.jsonl) | 9 |
| `python3 -B check_matching.py > matching.jsonl` | [matching.jsonl](matching.jsonl) | 13 |
| `python3 -B check_order.py > order.jsonl` | [order.jsonl](order.jsonl) | 12 |
| `python3 -B check_packing.py > packing.jsonl` | [packing.jsonl](packing.jsonl) | 19 |
| `python3 -B check_paths.py > paths.jsonl` | [paths.jsonl](paths.jsonl) | 27 |
| `python3 -B check_public.py > public.jsonl` | [public.jsonl](public.jsonl) | 8 |
| `python3 -B check_range.py > range.jsonl` | [range.jsonl](range.jsonl) | 6 |
| `python3 -B check_recognition.py > recognition.jsonl` | [recognition.jsonl](recognition.jsonl) | 9 |
| `python3 -B check_residual.py > residual.jsonl` | [residual.jsonl](residual.jsonl) | 18 |
| `python3 -B check_routing.py > routing.jsonl` | [routing.jsonl](routing.jsonl) | 11 |
| `python3 -B check_sparse.py > sparse.jsonl` | [sparse.jsonl](sparse.jsonl) | 28 |
| `python3 -B check_toffoli.py > toffoli.jsonl` | [toffoli.jsonl](toffoli.jsonl) | 12 |
| `python3 -B check_transport.py > transport.jsonl` | [transport.jsonl](transport.jsonl) | 24 |

These scripts emit 317 deterministic records in total. The per-row counts can represent many elementary cases. The check of source links inside local PDFs validates paths and page ranges. It does not certify external URLs or mathematical statements.

## File inventory

### Overview and reproduction (3)

[plan.md](plan.md) · [report.md](report.md) · [verify.sh](verify.sh)

### PDFs (32)

[actions.pdf](actions.pdf) · [aggregate.pdf](aggregate.pdf) · [arbitrary.pdf](arbitrary.pdf) · [bits.pdf](bits.pdf) · [classes.pdf](classes.pdf) · [components.pdf](components.pdf) · [constrained.pdf](constrained.pdf) · [cosets.pdf](cosets.pdf) · [directions.pdf](directions.pdf) · [group.pdf](group.pdf) · [guide.pdf](guide.pdf) · [images.pdf](images.pdf) · [join.pdf](join.pdf) · [last.pdf](last.pdf) · [layers.pdf](layers.pdf) · [matching.pdf](matching.pdf) · [near.pdf](near.pdf) · [order.pdf](order.pdf) · [packing.pdf](packing.pdf) · [parity.pdf](parity.pdf) · [paths.pdf](paths.pdf) · [public.pdf](public.pdf) · [range.pdf](range.pdf) · [recognition.pdf](recognition.pdf) · [residual.pdf](residual.pdf) · [routing.pdf](routing.pdf) · [separation.pdf](separation.pdf) · [spare.pdf](spare.pdf) · [sparse.pdf](sparse.pdf) · [tables.pdf](tables.pdf) · [toffoli.pdf](toffoli.pdf) · [transport.pdf](transport.pdf)

### LaTeX sources (33)

[actions.tex](actions.tex) · [aggregate.tex](aggregate.tex) · [arbitrary.tex](arbitrary.tex) · [bits.tex](bits.tex) · [classes.tex](classes.tex) · [components.tex](components.tex) · [constrained.tex](constrained.tex) · [cosets.tex](cosets.tex) · [directions.tex](directions.tex) · [group.tex](group.tex) · [guide.tex](guide.tex) · [images.tex](images.tex) · [join.tex](join.tex) · [last.tex](last.tex) · [layers.tex](layers.tex) · [matching.tex](matching.tex) · [near.tex](near.tex) · [order.tex](order.tex) · [packing.tex](packing.tex) · [parity.tex](parity.tex) · [paths.tex](paths.tex) · [preamble.tex](preamble.tex) · [public.tex](public.tex) · [range.tex](range.tex) · [recognition.tex](recognition.tex) · [residual.tex](residual.tex) · [routing.tex](routing.tex) · [separation.tex](separation.tex) · [spare.tex](spare.tex) · [sparse.tex](sparse.tex) · [tables.tex](tables.tex) · [toffoli.tex](toffoli.tex) · [transport.tex](transport.tex)

### Deterministic checks (21)

[check_bits.py](check_bits.py) · [check_classes.py](check_classes.py) · [check_components.py](check_components.py) · [check_cosets.py](check_cosets.py) · [check_directions.py](check_directions.py) · [check_images.py](check_images.py) · [check_join.py](check_join.py) · [check_last.py](check_last.py) · [check_layers.py](check_layers.py) · [check_matching.py](check_matching.py) · [check_order.py](check_order.py) · [check_packing.py](check_packing.py) · [check_paths.py](check_paths.py) · [check_public.py](check_public.py) · [check_range.py](check_range.py) · [check_recognition.py](check_recognition.py) · [check_residual.py](check_residual.py) · [check_routing.py](check_routing.py) · [check_sparse.py](check_sparse.py) · [check_toffoli.py](check_toffoli.py) · [check_transport.py](check_transport.py)

### Raw records (21)

[bits.jsonl](bits.jsonl) · [components.jsonl](components.jsonl) · [cosets.jsonl](cosets.jsonl) · [directions.jsonl](directions.jsonl) · [images.jsonl](images.jsonl) · [join.jsonl](join.jsonl) · [last.jsonl](last.jsonl) · [layers.jsonl](layers.jsonl) · [matching.jsonl](matching.jsonl) · [order.jsonl](order.jsonl) · [packing.jsonl](packing.jsonl) · [paths.jsonl](paths.jsonl) · [public.jsonl](public.jsonl) · [range.jsonl](range.jsonl) · [recognition.jsonl](recognition.jsonl) · [residual.jsonl](residual.jsonl) · [results.jsonl](results.jsonl) · [routing.jsonl](routing.jsonl) · [sparse.jsonl](sparse.jsonl) · [toffoli.jsonl](toffoli.jsonl) · [transport.jsonl](transport.jsonl)
