# Reversible circuits

A compiler can replace a few consecutive gates of a reversible circuit without changing its length or its function. We study how long it takes to randomize the whole circuit this way and what an observer can still learn about the original program.

For gates that exchange two states and fix all others, called **transpositions**, sampling a fresh circuit directly can be exponentially faster than repeated local rewrites. We also study **Toffoli gates**, which flip one bit when two specified others are both one. For these gates our obfuscation result depends on an assumption about hiding one early rewrite.

**[Read the paper](papers/transposition_identity_samplers/main.pdf)** · [Guide to the proofs](papers/transposition_identity_samplers/README.md) · [Glossary](papers/transposition_identity_samplers/main.pdf#page=358) · [Experimental supplement](papers/transposition_identity_samplers/experiments.pdf) · [Research map](PROJECT_MAP.md)

## Choose a question

| Question | Start here |
|---|---|
| How does the exact sampler work? | [Section 36](papers/transposition_identity_samplers/sections/all_length.tex) and the [implementation and finite checks](experiments/20261216-224903-all-length/report.md) |
| Which edits mix quickly? | [Part II on local mixing](papers/transposition_identity_samplers/main.pdf#page=34) and [Section 40](papers/transposition_identity_samplers/sections/theoretical_status.tex) |
| How can one change to an encoding affect many gates? | [Cursor animation](experiments/20261217-131323-implicit-single-code/trace.html) and [six-label forest example](experiments/20261217-140048-forest-splice/explore.html) |
| What does hiding a rewrite mean? | [The three experiments](papers/transposition_identity_samplers/sections/implications.tex) and [Assumption B](papers/transposition_identity_samplers/sections/stationary_rewrites.tex) |
| Which claims still need proof or review? | [Open questions](papers/transposition_identity_samplers/sections/next_steps.tex), [research map](PROJECT_MAP.md) and [scope of the manuscript review](notes/20270101-manuscript-review/report.md) |

On `n` wires there are `N = 2^n` states. A single Toffoli gate can exchange many pairs of these states. A polynomial bound in the number of states can be exponential in the wire count. The proposed obfuscation result depends on a computational hiding assumption that remains open.

## Build and verify

From the repository root, with GNU Make, latexmk and pdfLaTeX installed, run

```sh
make -C papers/transposition_identity_samplers
```

The [paper directory](papers/transposition_identity_samplers/) contains both PDFs, the TeX entry points and the section files. The [experiments](experiments/) directory contains dated research records, scripts and raw data. The [map protocol](notes/project-map/UPDATE_PROTOCOL.md) explains how claims are tied to those records and how review status is assigned. Historical plans describe the questions at the time they were written. Use the dated proof and review records to check subsequent changes.
