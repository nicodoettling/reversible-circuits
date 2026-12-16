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
