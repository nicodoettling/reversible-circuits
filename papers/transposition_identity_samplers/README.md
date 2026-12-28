# Reversible Identity Circuits

This directory contains the unified paper **Sampling, Local Dynamics, and
Cryptographic Questions** and its separate experimental supplement.

- [main.pdf](main.pdf) contains definitions, statements, proofs, assumptions,
  and open problems. Its source is [main.tex](main.tex).
- [experiments.pdf](experiments.pdf) contains finite enumeration, spectral
  calculations, attack results, seeds, and links to the original records.
  Its source is [experiments.tex](experiments.tex).
- [preamble.tex](preamble.tex) supplies shared notation and formatting.
  Both documents use the section files in `sections/`.

[Section 36](sections/all_length.tex) gives an author proof of exact
uniform sampling for every feasible identity length and polynomial
mixing of a reversible walk with auxiliary memory. One local tape
instruction can switch the full displayed word. See the [standalone
proof](../../experiments/20261216-224903-all-length/proof.pdf) and
[runnable sampler](../../experiments/20261216-224903-all-length/report.md).
Independent review is pending.

[Section 37](sections/local_cycle_cuts.tex) gives an author proof
of worst-start polynomial mixing for adjacent pairs through every
fixed exponent below two thirds. Each step reads and rewrites just
two adjacent gates. See the [standalone proof](../../experiments/20261217-124821-local-cycle-cuts/proof.pdf)
and [cut search](../../experiments/20261217-124821-local-cycle-cuts/report.md).
Independent review is pending.

[Section 38](sections/implicit_cursor.tex) gives a walk on a single
implicit code. Its persistent version takes O(m) moves at constant
error, and its reversible version takes O(m²). Each move uses
O(log(N+m)) bit work. See the [walk and examples](../../experiments/20261217-131323-implicit-single-code/report.md)
and [standalone proof](../../experiments/20261217-131323-implicit-single-code/proof.pdf).
Both depend on the Section 36 bijection. Independent review is pending.

[Section 39](sections/forest_splice.tex) reuses the same shuffles of wires
and gate times to reconnect a forest of subcircuits. The word walk has
gap at least $1/(8m)$ at positive even length for $N\ge3$. A related
walk has logarithmic steps on stored instructions. Both use Section 36.
[Six-wire explorer](../../experiments/20261217-140048-forest-splice/explore.html)
· [checks and limitations](../../experiments/20261217-140048-forest-splice/report.md).

[Section 53](main.pdf#page=198) asks whether a single extra rewrite can
be detected when the original random Toffoli word, the location and
the entire final word are public. Read [the experiment](main.pdf#page=200)
and [Assumption B](main.pdf#page=201) for the observer's task and its
required success bound. [The conditional iO theorem](main.pdf#page=203)
explains [the two costs in the reduction](main.pdf#page=204).
[The three-snapshot experiment](main.pdf#page=217) is equivalent to B.
[The average-case circuit equivalence assumption](main.pdf#page=219)
would suffice for B.

[Sections 53.14–53.17](main.pdf#page=222) ask which of two consecutive
snapshots came closer to a later word. The [wire representation](main.pdf#page=223)
keeps at most one extra bit per record. The [Boolean circuit promise and
lower bound](main.pdf#page=225) give a sufficient worst-case assumption.
[Question 53.34](main.pdf#page=227) asks whether hardness for short paths
versus disagreement transfers to that promise. [The converse](main.pdf#page=228)
already uses B. Security and the transfer remain open, and the proofs
await independent review.
[Section source](sections/stationary_order.tex)
· [Eight-page guide](../../experiments/20261224-112407-canonical-step-complexity/guide.pdf)
· [Proofs and checks](../../experiments/20261224-112407-canonical-step-complexity/report.md)
· [December 24 review scope](../../notes/project-map/integration-2026-12-24-stationary-order.md)

For the new results, start with the [ten-page guide](../../experiments/20261226-192101-spreading-and-hiding/guide.pdf).
The question is how a walk can reach many different descriptions
of a circuit and still leave a trace of its first move.

| What to read | What it establishes |
|---|---|
| [D₉](main.pdf#page=229) and [two independent trials](main.pdf#page=233) | Each proposed one-step bound would imply B. The bounds remain conjectures. |
| [Targets](main.pdf#page=234) and [decision boundaries](main.pdf#page=240) | The same exterior randomness works simultaneously for connected alternatives. Some large accepting and rejecting regions can be handled without a computational assumption. |
| [Dense decisions](main.pdf#page=243), [counts](main.pdf#page=248) and [parities](main.pdf#page=252) | Unconditional guarantees for specified observations of the terminal word. |
| [First location](main.pdf#page=272) and [two shortened records](main.pdf#page=280) | One fair bit of an ordinary walk gives an equivalent formulation of B at its original time. |
| [The actual proposal history](main.pdf#page=283) | Almost all coordinates of a fixed change of basis of the first M−3 proposed starts look statistically fresh given the endpoints and the first start. The first start itself remains outside this guarantee. |
| [One count modulo q](main.pdf#page=289), [the exact count](main.pdf#page=292) and [one fair bit of a count](main.pdf#page=294) | Hiding the plus count among n⁴ proposals modulo n² is equivalent to B at stretched precision. Smaller moduli admit statistical proofs with a fixed power saving. One deterministic bit of the count over n⁴−1 proposals also suffices. |
| [Independent assumptions](main.pdf#page=295), [DDH for a different alphabet](main.pdf#page=296) and [remaining tests](main.pdf#page=307) | Precise sufficient conditions and the unresolved step. |
| [Spin and spare pairs](main.pdf#page=298) and [four versus five slots](main.pdf#page=303) | Stabilized classification, comparison with longer words and a finite proof of reserve bounds. |

These are author proofs awaiting independent review. The all-test
bound at long lengths is insufficient in the compact regime of B.
See the [claims, limitations and replay](../../experiments/20261226-192101-spreading-and-hiding/report.md)
and [December 27 review scope](../../notes/project-map/integration-2026-12-27-stationary-drift.md).

[Compiler source](sections/stationary_rewrites.tex)
· [Earlier comparisons](sections/stationary_evidence.tex)
· [December 21 review scope](../../notes/project-map/integration-2026-12-21-stationary-evidence.md)
· [Verification record](../../experiments/20261219-092532-b-padding-lift/report.md)
· [Earlier computational-moves audit](https://github.com/nicodoettling/reversible-circuits/blob/748d4f77d28ea9659b2ed50a3ebe0d913e6c216d/experiments/20261113-computational-moves/reviews/20261114-audit/reconciliation-v1.md).

The main paper has three parts. The first presents direct sampling in the
explicit transposition model, including the rank-recursive sampler and the
other reviewed sampling regimes. The second develops local dynamics:
irreducibility, intermediate-length slow mixing, dense rapid mixing, and
conditional reductions for the remaining regimes. The third treats compact
circuits: interleaved-fault recovery, its conditional one-way-function
consequence, canonical compilation, hiding obstructions, and the additional
requirements for approximate obfuscation.

The two input models remain distinct. A running time polynomial in the
permutation degree `N` need not be polynomial in the wire count `n=log2 N`.
The growing-budget recovery assumption is unresolved. Equivalent-description
hiding is a separate premise; no computational iO construction follows from
recovery hardness alone. Finite experiments do not establish asymptotic
security or polynomial mixing.

## Build

With `latexmk`, pdfLaTeX, and the standard LaTeX packages installed, run:

```sh
make -C papers/transposition_identity_samplers
```

This produces both PDFs and updates `identity_transposition_samplers.pdf`,
the compatibility copy of `main.pdf`. The historical
`identity_transposition_samplers.tex` wrapper still inputs `main.tex`.
Intermediate files are written to the ignored `build/` directory.

## Evidence and revision history

Original research reports, scripts, and raw data remain in `experiments/`
at the repository root. The supplement links the relevant source records.
The [project map](../../PROJECT_MAP.md) records the current scoped statuses
and dependencies. Its acceptance labels denote internal review, not external
referee certification.

The December 7 revision preserves the existing sampler proofs, introduces
shared preliminaries, shortens the exposition, and integrates the recent
cryptographic results. Numerical results have moved to the supplement.
The [revision report](../../notes/20261207-crypto-revision/report.md) records
scope repairs, validation, style references, and the complete file inventory.

The subsequent [notation revision](../../notes/20261207-sampling-notation/report.md)
replaces formal sums of transpositions with integer word counts and explicit
sampling probabilities. It expands the direct-sampling proof and clarifies
matrix and probability notation throughout the paper.
