# One local step and the worst-case question for B

24 December 2026, Europe/Berlin. Starting revision
`8772fa6603d446f1e4d009fa31aace190d821bcc`.
[Sections 53.14–53.17](../../papers/transposition_identity_samplers/main.pdf#page=222)
extend Section 53. The [experiment and B](../../papers/transposition_identity_samplers/main.pdf#page=200),
including the length, horizon, public mark, full gate lists and nonuniform classical budget, are unchanged.
The [guide](../../experiments/20261224-112407-canonical-step-complexity/guide.pdf) and
[run ledger](../../experiments/20261224-112407-canonical-step-complexity/report.md#claim-ledger) contain the longer arguments and checks.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| An order test on full words at 0, 1, 1+T characterizes B | Proved reduction | Stationary uniform root, half hold, redraw including self | Proposition 53.26 | Both comparisons use an unbiased hold label even if the words coincide | Keep |
| Two extremes suffice per wire record | Conditional on the referenced author arguments | Whole-record comparison with independent filling, restricted mixing and short-seed approximation | Proposition 53.27 and equation (22) | Replayed the tie and representative checks. Traced the sign of the correction | Keep the pure record case open |
| Strict posterior comparison on supported triples is PP-hard and in PP | Author proof awaiting review | Ideal law, counting and weighted-probe constructions | Section 53.15 and the linked counting proofs | Replayed single, majority and retraction checks | No average-security inference |
| Worst-case program hardness implies B | Proved reduction | Assumption 53.29 or its fixed-list version. The compressed version also uses Proposition 53.27 | Theorem 53.30 and Corollary 53.31 | Verified the score centering, the public quantifier and the polynomial-space choice for each fixed budget | Keep the lower bound open |
| The zero-list problem equals short paths versus disagreement | Proved reduction | Binary draws with full legal support, Boolean promise without further proof requirements | Propositions 53.32 and 53.33 | Replayed the four projected support checks and 512 mask cancellations. Checked the first-record union bound | Keep Question 53.34 open |
| Conditional converse for the program lower bound | Conditional | B, small-bias SAT hardness and the compiler and path results | Section 53.17 | Traced the two widths, parameter order and robust-interval scaling | Separate from Proposition 53.24, which uses a different sampler |

## Review scope

ALT-STATIONARY-ORDER v1 records the implications and the open transfer.
T-ALTERNATIVES v6 retains rank 7 and its existing scope and stop conditions.
The first check for the new question is the number of distinct first records.
The auxiliary hypothesis concerning robustly-often NP can eliminate the SAT
premise **given B** and the compiler results. No standalone implication from a
standard hardness assumption to B was obtained. The map adds no claim about
mixing in the transposition model.

The comparison on December 23 drew the near neighbor from a fresh filling.
The uninterrupted walk on December 24 uses an extra bit on ties. The two
experiments have different conditional laws. The circuit lower bound for one
prescribed list uses public advice. Hardness on an unspecified list does
not supply that statement. No earlier proof fingerprints or verdicts were
replaced and no logical descendants require reclassification.

This is a statement and verdict trace with a local replay, not an independent
referee report. The integration covers the classical implications in the
manuscript. Other investigations in the run retain their original scope,
including the quantum variants, auxiliary samplers and inconclusive branches.
The named inputs below are bound to their source bytes. Additional dependencies
are identified in the proofs.

| Source | SHA-256 |
|---|---|
| [sr-section](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex) | `67a6df4f137c1890d209fdc49aaaf93fd0e5947768e6fda7255eea66937ea05f` |
| [sr-evidence](../../papers/transposition_identity_samplers/sections/stationary_evidence.tex) | `c5bb3f578580deb4aedde5f801a4628e0ea65493d19051ea4e917cb6e044735c` |
| [sr-order](../../papers/transposition_identity_samplers/sections/stationary_order.tex) | `2a718847dac4f1a2bd5408be7ab95d19cb4469f312e9d1d74dc4ec75730a2f5b` |
| [sr-whole](../../experiments/20261223-104404-quantitative-hiding-and-search/whole.tex) | `b3ac676afaca798f84e2734adb553850b3513180b8c10da4d8b44ff392c4072c` |
| [sr-representatives](../../experiments/20261224-112407-canonical-step-complexity/retraction.tex) | `203788cd6e36f4af649b5921cd8efd318001c125824889667f37ced7333f4df4` |
| [sr-program](../../experiments/20261224-112407-canonical-step-complexity/boolean.tex) | `0927199a818b95d27c5b881c42b662e57c17abf3478cd97af9e1860f6b276b33` |
| [sr-public](../../experiments/20261224-112407-canonical-step-complexity/public.tex) | `baf35011ef3ed36446f460d15e757317ff3aa861577731b69fa1ce0ccd41cbfa` |
| [sr-two-width](../../experiments/20261224-112407-canonical-step-complexity/compiler.tex) | `b9a6bb498156eb89dd4f7085aee507a5dcb8a7f56dfe5750be08922207d059bb` |
| [sr-robust](../../experiments/20261224-112407-canonical-step-complexity/robust.tex) | `c60a39ede0d88832bfcf8a502c339b434becdf132e979220cfea4b3f50820c58` |
| [sr-order-ledger](../../experiments/20261224-112407-canonical-step-complexity/report.md) | `34dab9d6385b87c67691c9ab606201ae88f76ac45e303cd7ab8ef6da976aac5c` |
| [single.tex](../../experiments/20261224-112407-canonical-step-complexity/single.tex) | `ed679311cad15f9250da2f0d861e9229917a435f7958c953f3246bec47fe5110` |
| [majority.tex](../../experiments/20261224-112407-canonical-step-complexity/majority.tex) | `88e89b1e31ead7d7d783d77a338e642e103d2355bb630b90cc86a124916f051f` |
| [ties.tex](../../experiments/20261224-112407-canonical-step-complexity/ties.tex) | `5da0cdc14492151eab8f854bb1207972d18dd0f3055f62e366deaecabd9c5b37` |
| [sre.tex](../../experiments/20261224-112407-canonical-step-complexity/sre.tex) | `1367f91cfa6a3cdbc99fb1ac1a8895af1b40e0833e558d290d98a339faa3f7af` |
| [verify.sh](../../experiments/20261224-112407-canonical-step-complexity/verify.sh) | `52d29f8ffefc8a7a9bc8504d605cb9c7baeeac8e1adc71dc01bff19c73ca8550` |

## Verification and coverage

- Ran `bash verify.sh` in the December 24 experiment. All 68 deterministic checks reproduced 945 JSONL rows. All 70 PDFs rebuilt with matching extracted text and passed the script's log checks.
- Built the main and compatibility PDFs with the manuscript Makefile. They match byte for byte. The pre-existing loose line in the problem formulation remains. Checked the new references, page destinations and representative page layouts.
- Re-ran the deterministic map rendering, retrieval and unit tests. The eight pre-existing fingerprint discrepancies affect the same seven records as before this integration. The discovery baseline remains frozen. Freshness saw 1,505 new and 31 changed paths before manuscript edits, including the 279 run files. Only the new section source was added to that discovery difference. No files or mission branches disappeared. No unrelated evidence was accepted.
- The [run inventory](../../experiments/20261224-112407-canonical-step-complexity/report.md#file-inventory) names all 279 supporting files. The manuscript files are `README.md`, `main.tex`, `main.pdf`, `identity_transposition_samplers.pdf`, `sections/introduction.tex`, `sections/stationary_order.tex` and `sections/next_steps.tex` in `papers/transposition_identity_samplers/`. The navigation files are `PROJECT_MAP.md` and `catalogue.json`, `RESULTS.md`, `COVERAGE.md`, `TARGETS.md` and this receipt in `notes/project-map/`.
