# Cryptography exposition review

Date: 2026-12-07. Scope: editorial recommendations for
`experiments/20261206-interleaved-fault-recovery/proof.md`.
Verdict: **keep** the mathematical claims at their existing scope; revise
their order and presentation. This is a style review, not proof certification.

## Primary-source examples

1. Pedro Branco, Nico Döttling, Abhishek Jain, Giulio Malavolta, Surya
   Mathialagan, Spencer Peters, and Vinod Vaikuntanathan, *Pseudorandom
   Obfuscation and Applications*,
   [ePrint 2024/1742](https://eprint.iacr.org/2024/1742.pdf).
   The indexed full-version contents on p. 2 separates introductory results,
   technical overview, assumptions, and formal development. Section 2
   (indexed p. 22) introduces the security parameter, negligible functions,
   efficiency, and indistinguishability. Section 3, Definition 3.1 (indexed
   p. 30), gives algorithm inputs and outputs, then correctness, then security.
   Its construction section separates efficiency, correctness, and security
   arguments. These are useful organizational patterns, not mathematical
   dependencies for the fault-recovery proposal. Pagination changes between
   revisions; the section and definition identifiers are the stable locators.

2. Zvika Brakerski, Nico Döttling, Sanjam Garg, and Giulio Malavolta,
   *Factoring and Pairings Are Not Necessary for IO: Circular-Secure LWE
   Suffices*, ICALP 2022,
   [publisher record](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2022.28),
   [author-institution PDF](https://weizmann.elsevierpure.com/files/123931426/zb_ICALP2022_Factoring-PairingsAreNotNecessary_PV_2022.pdf).
   Section 1.1, Theorem 1 (printed p. 28:3; institution PDF p. 5), states the
   conditional result with its premises in the theorem. Section 2 and
   Definition 3 (printed p. 28:9; PDF p. 11) introduce security notation and
   separate functionality from indistinguishability. Section 4.1 (printed
   p. 28:14; PDF p. 16) describes construction steps by their purpose after
   specifying the input. This supports a readable sequence from syntax to
   execution to security. No claim about the present security status of that
   paper's assumptions is needed for this editorial use.

Both papers were inspected through primary-source PDF text indexed by the
web tool. Direct PDF opens failed. A local download failed at DNS resolution;
this worker did not escalate or install anything. Accordingly, the review
covers the identified passages, not a full-paper proof audit.

## Recommended organization for this draft

1. **Abstract.** State the recovery task, the explicit candidate, the easy
   regimes, and the conditional one-way-function consequence. End with the
   exact open claim. Do not present finite decoder failure as supporting
   computational security.
2. **Introduction.** Explain why public invertible updates make clean history
   recovery trivial and why interleaved faults change the relation. Give a
   short contributions paragraph. Use ordinary-language glosses here; put
   complete definitions before the first technical use in the formal sections.
3. **Preliminaries.** Define the security parameter, PPT, negligible functions,
   sampling notation, gate words, evaluation, and composition convention.
   Distinguish a circuit's literal description from the function it computes.
4. **Fault-recovery model.** Define source witnesses, public programs, admissible
   slots, replacement faults, execution, the generator, and the verifier in
   that order. Define a history as the source plus fault pattern, since nominal
   updates are already public. The verifier accepts any valid history.
5. **The compact candidate and assumption.** Define the gate alphabet and its
   ordering, palindrome source, same-product fiber, cyclic-rank update, and
   exact parameter schedule. Prove efficient execution. Only then state one
   numbered conjecture for this fixed ensemble.
6. **Unconditional analysis.** Present zero/constant-fault recovery, the
   commuting benchmark, and the transported-error identity as separate
   propositions. Give the endpoint-volume bound afterward. Each theorem
   names its additional hypotheses, especially efficient source recognition.
7. **Conditional consequences.** Prove the OWF implication under the named
   recovery assumption. Treat the optional stronger decision assumption as
   a separate hypothesis. The linear specialization is an explanatory
   proposition or appendix, not a reduction to a known hardness assumption.
8. **Limits and open questions.** State growing-budget recovery as open.
   If approximate iO is included, define correctness and equivalent-source
   indistinguishability separately. Label this as a prospective application
   requiring additional premises, without an implication from recovery alone.

For a short draft, combine items 1–2 and 7–8. The goal is a single sequence of
definitions and claims, not a large number of headings.

## Concrete editorial fixes

- Replace the audit-history opening with an abstract. Put provenance and
  claim-status bookkeeping in an editorial or evidence file. The paper should
  still say clearly which assumption is conjectured and which results are
  conditional.
- Use one symbol for a gate word and a separate symbol for its evaluation.
  Define `Exec`, `Gen`, and `Verify` once and use them consistently. Define
  `PPT`, `negl`, `NCT`, and any use of `OWF` before technical use. Spell out
  fixed-parameter running-time classifications or omit the acronyms.
- Keep the general model distinct from the fixed NCT instantiation. Do not
  switch between arbitrary source samplers and efficiently recognizable
  sources without an explicit theorem hypothesis.
- Split sentences when they introduce a model requirement, explain its
  purpose, and state a caveat together. Give each definition one role. Keep
  exceptions beside the relevant definition or theorem.
- Use a theorem statement for the guarantee and its parameter dependence;
  put the algorithm and proof in the proof paragraph. Move broad discussion
  after the proof. Avoid title-level strings of status labels.
- Preserve the adversary class. Replacing uniform PPT with nonuniform circuits
  is a mathematical strengthening, not a stylistic cleanup.
- Replace the long final boundary list with a compact paragraph or appendix
  of degenerate cases and a separate open-problems paragraph. Keep substantive
  limitations; remove repeated versions of the same limitation.

## Experiment separation

The experiment companion should own all seed-specific results, finite tables,
decoder success counts, semantic diagnostics, implementation limitations,
commands, versions, and links to raw data. Preserve the existing raw records
and scripts. The main text can cite the companion once where a finite
counterexample is relevant, and once for the candidate's empirical status.

The transported-fault identity remains theoretical. Its finite
non-equivalence examples belong in the companion. If the main text asserts
existence of a strict neighborhood difference, either include a complete
small certificate as a proposition or explicitly attribute that assertion to
the companion's exact finite computation. A bare experimental summary is
not a self-contained proof.

Do not silently expand the paper into an iO construction. The user asked for
a coherent revision; the documented result is a search assumption with
unconditional attacks and conditional cryptographic consequences.

## Expanded scope: revised sampler sections

After the user clarified the intended manuscript, the coordinator assigned
six sampler sections. Revised copies are now in `proposed/`. These are
integration-ready LaTeX fragments; manuscript originals remain untouched.

| File | Revision |
| --- | --- |
| `rank_recursive_sampler.tex` | Shorter explanatory sentences; definitions of rank, endpoint fiber, group-algebra coefficients, inversions, transitivity, parity classes, branch laws, and retained domain. All displayed formulas and tags preserved. |
| `graph_theoretic_interpretation.tex` | Defines the three graph views and weighted support data directly. Reconciles stale connectivity and mixing summaries with later theorems already in the manuscript. |
| `hurwitz_obstruction.tex` | Defines an orbit before use, explains invariant preservation, retains the obstruction proposition and proof, and moves the finite table. |
| `orbit_breaking_candidates.tex` | Defines same-product fibers, separates the two update mechanisms from the failed insertion proposal, and makes the block-selection premise explicit. |
| `conditional_block_sampling.tex` | Keeps exact algorithms and their counting arguments. Moves measured acceptance, validation, timing, and implementation records. |
| `square_refresh.tex` | Keeps the mathematical move and the reason its activation rate depends on adjacent repeats. Moves measured rates and the historical implementation verdict. |
| `experimental_additions.tex` | Collects empirical passages, provenance, all four original tables, and implementation details, with source-file comments. |

Main-text evidence links use `experiments.pdf`, as requested by the coordinator.
The role also supplies `revise_rank.py` and `extract_experiments.py`, which
write only these proposed copies. They must not be rerun after the coordinator
changes the source fragments unless the replacement assumptions are reviewed.

### Mathematical clarifications for coordinator review

1. The endpoint-feasibility statement (RR.1) is now explicitly for `r >= 2`.
   Rank one admits only the empty word. The old unrestricted wording did not
   state this exception. The display is unchanged.
2. The old/star spectral-radius values (RR.11), and the one-rank comparison
   lemma using them, now explicitly assume `r >= 5`. This is the range used
   by the recursion; the proof handles lower ranks exactly. Every displayed
   estimate remains unchanged.
3. The block heat-bath proposition explicitly requires a state-independent
   distribution over selected block positions and sizes. Its existing
   averaging proof requires this condition. The specified random-scan kernel
   satisfies it.
4. Hurwitz preservation of weighted support data is now explained by the
   disjoint-edge and triangle cases. The former empirical-only wording is
   stronger than necessary; this elementary invariant is exact for all words.
5. Graph and update summaries no longer present irreducibility as dependent
   on `H1_id`. They cite `lem:all-endpoint-pair-connectivity`. They also cite
   the existing slow and dense-fast theorems instead of asking whether any
   bottleneck exists. No new mixing theorem is asserted.
6. The graph section replaces the unsupported word “intractable” by a concrete
   statement: a table indexed by every permutation has factorial size. This
   avoids implying a hardness theorem for exact bridge sampling.

### Common-preliminaries dependencies

The coordinator should define total variation, stationary/reversible kernels,
detailed balance, spectral gap, and the exact lazy `K_{3,4,5}` probabilities.
The conditional-block section now refers to that kernel specification in the
problem formulation. Group-algebra coefficient notation is defined locally
before use in the rank section; no additional package is needed.

### Validation and limitations

A read-only comparison checked the six original fragments against the union
of proposed main text and experimental additions. Every original display
formula, equation tag, and label was retained (ignoring whitespace and terminal
display punctuation). All four moved tables were copied verbatim. This is
an editorial-preservation check, not a proof audit or a fresh experiment.
The coordinator must compile the integrated manuscript and supplement, resolve
cross-file references, and review the six explicit clarifications above.

## Files changed by this worker

- `notes/20261207-crypto-revision/roles/style/checkpoint.md`
- `notes/20261207-crypto-revision/roles/style/report.md`
- `notes/20261207-crypto-revision/roles/style/revise_rank.py`
- `notes/20261207-crypto-revision/roles/style/extract_experiments.py`
- Seven LaTeX fragments under `notes/20261207-crypto-revision/roles/style/proposed/`, listed above.

No shared manuscript, experiment data, project map, or handoff was edited.
