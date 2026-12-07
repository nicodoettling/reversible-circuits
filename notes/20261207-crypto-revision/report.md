# Unified manuscript revision

Date: 2026-12-07. Baseline commit:
`4542d14cde85e722e3a1073540fb0a460a1b50f0`.
Verdict: **keep for human review**.

The primary deliverable is the existing
[main.pdf](../../papers/transposition_identity_samplers/main.pdf), now titled
*Reversible Identity Circuits: Sampling, Local Dynamics, and Cryptographic
Questions*. It combines the sampler manuscript with recent compact-circuit
results. The new [experiments.pdf](../../papers/transposition_identity_samplers/experiments.pdf)
contains the numerical evidence and reproducibility details.

## Presentation

The paper now has shared preliminaries and three parts: direct sampling,
local dynamics, and compact-circuit cryptography. Long explanatory sentences
were split. Local definitions were added before their technical use. The main
paper separates proved statements, conditional consequences, assumptions,
and open problems. Its theoretical arguments retain their original labels
and equation tags. The companion retains the numerical tables and negative
attack results, with the original finite kernel conventions made explicit.

The style review used identified passages from two Nico Döttling papers:
[Pseudorandom Obfuscation and Applications](https://eprint.iacr.org/2024/1742)
and [Factoring and Pairings Are Not Necessary for IO: Circular-Secure LWE Suffices](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2022.28).
The adopted patterns are definitions before security games, explicit theorem
premises, and separate syntax, correctness, and security arguments. No prose
was copied. [The style report](roles/style/report.md) identifies the passages
and the limits of that source inspection.

## Mathematical scope

The [claim ledger](claim-ledger.md) records accepted scope repairs and review
evidence. The new compact sections include the fixed interleaved-fault model,
unconditional recovery boundaries, endpoint counting, the conditional
one-way-function reduction, a faithful reversible compiler, and obfuscation
obstructions. Approximate computational iO is defined as a further target.
Neither its security nor growing-budget recovery hardness is claimed proved.

The explicit-transposition results remain polynomial in the permutation
degree where stated. They do not automatically become efficient compact
circuits. Additional direct-sampling regimes are traced to their separate
reviewed statements and source proofs. This revision is not a new complete
proof audit of the repository.

## Validation

Both PDFs compile with `make -C papers/transposition_identity_samplers`.
The main paper has 59 pages and the supplement has 10 pages. Final LaTeX logs
have no errors, unresolved references, warnings, or overfull boxes. Extracted
text and rendered pages were inspected, including the title, the transition
to compact circuits, and the recovery tables. The compatibility PDF matches
`main.pdf`.

All original section labels and explicit equation tags survive in the union
of main text and supplement. Worker checks additionally compare the displayed
estimates and moved tables. The fourteen preexisting untracked research files
match their original SHA-256 digests in `source-manifest.json`. No original
experiment script or raw result was overwritten. Bounded exact checks support
the editorial review; no new stochastic security experiment was launched.

The final check results are in [verification.json](verification.json).
The worker reports preserve independent checkpoints, final findings, proposed
copies, and limitations. The project-map integration receipt records the
reviewed evidence-pin changes; it does not promote the new recovery assumption.

## File inventory

[changed-files.md](changed-files.md) lists every modified or newly created
file, and separately identifies the preexisting untracked research files.
Ignored LaTeX intermediates are reproducible build cache. The temporary
standalone crypto draft was removed after integration into the existing paper.
