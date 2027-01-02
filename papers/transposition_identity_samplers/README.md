# Randomizing Reversible Circuits Without Changing Their Function

[Main paper](main.pdf) · [Experimental supplement](experiments.pdf) · [Research map](../../PROJECT_MAP.md) · [Review of 1 January 2027](../../notes/20270101-manuscript-review/report.md)

The [introduction](main.pdf#page=1) begins with a public key that anyone can run and inspect. Indistinguishability obfuscation (iO) lets a security proof substitute a different implementation of that key. Every sender runs the published program, so each gate added by the compiler has a cost. We build on the proposal of Canetti, Chamon, Mucciolo and Ruckenstein to randomize a reversible circuit a few gates at a time. We study [rewrites that keep the gate count fixed](main.pdf#page=2).

For gates that exchange two states and fix all others, called **transpositions**, we compare direct sampling with repeated rewriting. The [four-gate example](main.pdf#page=3) shows why the sampler must choose how often labels interact. The [mixing argument](main.pdf#page=4) explains why local rewrites can take exponentially longer to achieve nearly the same distribution. Returning to obfuscation, the [two-gate example](main.pdf#page=5) shows what an observer can learn from the original and final lists together.

For the precise results, see the [cycle count and feasible lengths](main.pdf#page=6), [exact sampling ranges](main.pdf#page=13), [mixing-time table](main.pdf#page=34), [hiding experiment](main.pdf#page=235) and [compilation and evaluation costs](main.pdf#page=238). For reference, the [notation sheet](main.pdf#page=357), [glossary](main.pdf#page=358) and [contents](main.pdf#page=362) are at the end. PDF bookmarks extend to subsections. Equation numbers restart in each section. The [equation index](../../notes/20270101-manuscript-review/report.md#equation-index) translates references in earlier notes.

## Sampling and editing words of transpositions

The sampler receives a permutation and a length. It must give every word of that length computing the permutation the same probability. For the identity every even length is possible. For an arbitrary permutation, [Section 2.1](main.pdf#page=6) explains how to find the shortest length by counting cycles.

| Goal | Start in the paper | Proof or implementation |
|---|---|---|
| Sample a uniform identity word at any even length | [§36](main.pdf#page=176) | [Label removal](sections/all_length.tex), [standalone proof](../../experiments/20261216-224903-all-length/proof.pdf), [sampler](../../experiments/20261216-224903-all-length/report.md) |
| Sample a word for an arbitrary permutation | [Short lengths](main.pdf#page=27) and [long lengths](main.pdf#page=159) | [Exact samples by cycle type](sections/additional_sampling_regimes.tex) and [the long-length sampler](sections/fast_refresh.tex). The expected polynomial time bounds leave a gap between these ranges. |
| Sample a word for a prescribed full cycle | [Lemma 32.1](main.pdf#page=148) | [Counting completions](sections/tree_correction.tex) gives exact samples in expected polynomial time at every feasible length. |
| Use a bounded running time for an approximate sample | [§4](main.pdf#page=15) | [Rank recursion](sections/rank_recursive_sampler.tex) |
| Edit adjacent gates of a short or long list | [§37](main.pdf#page=186) and [§28](main.pdf#page=133) | [Short-length proof](../../experiments/20261217-124821-local-cycle-cuts/proof.pdf), [cut search](../../experiments/20261217-124821-local-cycle-cuts/report.md) and [long-length proof](sections/cut_preparation.tex) |
| Understand slow mixing at intermediate lengths | [§10](main.pdf#page=34) and [§27](main.pdf#page=127) | [Counting components](sections/conductance_obstruction.tex) and [bounds on edits](sections/length_edits.tex) |
| Update a stored code | [§38](main.pdf#page=197) | [Walk and examples](../../experiments/20261217-131323-implicit-single-code/report.md) and [standalone proof](../../experiments/20261217-131323-implicit-single-code/proof.pdf) |
| Reconnect subcircuits | [§39](main.pdf#page=203) | [Six-label explorer](../../experiments/20261217-140048-forest-splice/explore.html) and [checks and limitations](../../experiments/20261217-140048-forest-splice/report.md) |

[Part II](main.pdf#page=34) studies which sets of words are hard to leave and how to prove a bound valid from every start. [Part III](main.pdf#page=86) varies how many gates a step can change. [Part IV](main.pdf#page=148) studies the cost of each step. [§40](main.pdf#page=211) compares the guarantees. A small edit to a code can change the entire displayed word. The constructions in §§38–39 use the bijection of §36. The author arguments in §§36–39 still need independent review.

## Compact circuits and hiding

A compact gate acts on `n` wires. The underlying permutation has `2^n` states. [Part V](main.pdf#page=216) separates recovery of faults in a public program from hiding an edit when the observer sees both circuits. The latter is the premise of the proposed obfuscation construction. Recovery hardness alone is insufficient.

For the argument in [§53](main.pdf#page=233), read the [experiment](main.pdf#page=235), [Assumption B](main.pdf#page=236), the [reduction for a chosen edit](main.pdf#page=238) and the [conditional obfuscation theorem](main.pdf#page=240). **B remains open.** The compiler proof awaits independent review.

| Question | Results and remaining gaps |
|---|---|
| Where do equivalent implementations enter? | The [four-gate edits](main.pdf#page=241) and [Boolean compiler](main.pdf#page=244) give the paths used in the reduction. The [logical simulation](main.pdf#page=247) has [separate limits](main.pdf#page=253). |
| Is there a simpler experiment? | [Three snapshots](main.pdf#page=254) give an equivalent formulation. |
| What would justify B? | Hardness of deciding equivalence on the [specified pairs](main.pdf#page=255) would suffice by [Proposition 53.23](main.pdf#page=257). The [converse](main.pdf#page=257) has extra hypotheses. |
| Where does decisional Diffie–Hellman apply? | [Proposition 53.85](main.pdf#page=343) gives hiding for [gates on pairs of group elements](main.pdf#page=342). The Toffoli case remains open. |
| Can worst-case hardness justify B? | [Order and wire records](main.pdf#page=259) lead to a [sufficient program lower bound](main.pdf#page=263). Whether three raw wire records suffice at the original times is open. [Question 53.34](main.pdf#page=266) identifies a missing transfer. |
| Does reaching many different lists imply hiding? | [D₉](main.pdf#page=268) is conjectural. [Targets](main.pdf#page=274), [boundaries](main.pdf#page=281), [counts](main.pdf#page=290) and [parities](main.pdf#page=294) address restricted observations. |
| Which part of the walk is being predicted? | Compare the [first proposed location](main.pdf#page=316), [shortened records](main.pdf#page=325), [proposal history](main.pdf#page=328) and [one count modulo a chosen integer](main.pdf#page=334). |
| How sensitive are the results to the model? | See [other assumptions](main.pdf#page=341), [a different gate set](main.pdf#page=342), [spare pairs](main.pdf#page=345), [four versus five slots](main.pdf#page=350) and [open questions](main.pdf#page=355). |

Further reading includes the [compiler source](sections/stationary_rewrites.tex), [compiler checks](../../experiments/20261219-092532-b-padding-lift/report.md), [earlier comparisons](sections/stationary_evidence.tex), [order guide](../../experiments/20261224-112407-canonical-step-complexity/guide.pdf) and [spreading guide](../../experiments/20261226-192101-spreading-and-hiding/guide.pdf). The [graph and energy investigation](../../experiments/20261227-171008-graph-energy-hiding/report.md) remains a separate research draft.

## Build and check

Run these commands from the repository root with GNU Make, latexmk and pdfLaTeX installed. The optional audit also uses Python 3, Git and Poppler.

```sh
make -C papers/transposition_identity_samplers
python3 -B notes/20270101-manuscript-review/audit.py
```

[main.tex](main.tex) sets the reading order. [experiments.tex](experiments.tex) builds the supplement separately. Both use [preamble.tex](preamble.tex). Section 33 includes the longer calculations in [endpoint_estimates.tex](sections/endpoint_estimates.tex) and [endpoint_trace.tex](sections/endpoint_trace.tex). Build files stay in the ignored `build/` directory. The old [TeX entry point](identity_transposition_samplers.tex) still works and `make` copies the current paper to [its previous PDF name](identity_transposition_samplers.pdf).

## Evidence and revision history

The [January report](../../notes/20270101-manuscript-review/report.md) records which proofs changed and how the [finite checks](../../experiments/20270101-elementary-proof-checks/report.md) were run. The [December revision](../../notes/20261207-crypto-revision/report.md) and [notation pass](../../notes/20261207-sampling-notation/report.md) describe earlier changes.

The dated records for [equivalence](../../notes/project-map/integration-2026-12-21-stationary-evidence.md), [order](../../notes/project-map/integration-2026-12-24-stationary-order.md) and [spreading](../../notes/project-map/integration-2026-12-27-stationary-drift.md) identify reviewed statements, experiments and limits. For the earlier computational-moves work see the [archived audit](https://github.com/nicodoettling/reversible-circuits/blob/748d4f77d28ea9659b2ed50a3ebe0d913e6c216d/experiments/20261113-computational-moves/reviews/20261114-audit/reconciliation-v1.md). Historical page references describe those editions. Use the section numbers to find the corresponding arguments in this edition.
