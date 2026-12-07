# Style checkpoint

Date: 2026-12-07. Role: primary-source exposition review only.

Read the current interleaved-fault proof note and project navigation. The
user's current manuscript request supplies the scope; the historical
mixing-only goal is not the target of this editorial review.

The first useful exemplar is Branco, Döttling, Jain, Malavolta, Mathialagan,
Peters, and Vaikuntanathan, *Pseudorandom Obfuscation and Applications*,
[ePrint 2024/1742](https://eprint.iacr.org/2024/1742.pdf). In the indexed
full-version text, Section 2 (p. 22) introduces security notation. Section 3,
Definition 3.1 (p. 30), presents syntax, correctness, and security separately.
Its table of contents also separates construction, efficiency, correctness,
and security arguments. Pagination varies across revisions; identify the
section and definition, not just a page.

Preliminary recommendation: write the fault-recovery model and the experiment
before stating the assumption. Then separate unconditional attacks from
conditional cryptographic consequences. Put every extra premise in the
theorem that uses it. Move measured outcomes, seed-specific observations,
implementation details, and reproducibility instructions into the experimental
companion. Retain one link to that companion in the main text.

Direct PDF opens failed in the web tool. A sandboxed download also failed at
DNS resolution. No escalation or installation was requested by this worker;
primary-source indexed text remains available for the assigned style task.

The second exemplar under review is Brakerski, Döttling, Garg, and Malavolta,
*Factoring and Pairings Are Not Necessary for IO: Circular-Secure LWE Suffices*,
[ICALP 2022](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2022.28).

No shared manuscript or experiment files were edited.

## Expanded manuscript scope

The user clarified that the revision should combine the existing results,
including the sampler manuscript. This role now prepares revised copies of
six sampler sections in `proposed/`: rank recursion, graph interpretation,
Hurwitz obstruction, orbit-breaking updates, conditional block sampling, and
square refresh. The manuscript originals remain coordinator-owned.

The proposed revisions preserve displayed mathematical content and existing
labels. Empirical passages and tables move to `experimental_additions.tex`.
Two narrative summaries need reconciliation: graph interpretation and
orbit-breaking updates still describe irreducibility as conditional and the
existence of a bottleneck as open. Later sections already prove unconditional
pair connectivity and an asymptotic bottleneck. Those summaries will cite the
existing results. The rank-recursion spectral-radius formula is only used
for ranks at least five; that range will be made explicit.
