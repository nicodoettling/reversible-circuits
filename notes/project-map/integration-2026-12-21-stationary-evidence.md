# What Assumption B would give

21 December 2026, Europe/Berlin. Starting revision
`2fd03c2d382715024983f6dbe1bc3a86f889259d`. The paper now puts the
[route to iO](../../papers/transposition_identity_samplers/main.pdf#page=198)
before [the experiment](../../papers/transposition_identity_samplers/main.pdf#page=200)
and [Assumption B](../../papers/transposition_identity_samplers/main.pdf#page=201).
The [compiler bound](../../papers/transposition_identity_samplers/main.pdf#page=204)
separates the path length from the probability of specifying the whole
inserted word. [Sections 53.11–53.13](../../papers/transposition_identity_samplers/main.pdf#page=217)
give two other formulations and identify the remaining security question.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| A prescribed padded edit reduces to one random marked update | Proved reduction | Ideal finite draws | Theorem 53.4 | Previously checked in the [December 19 integration](integration-2026-12-19-stationary-rewrites.md) | Keep |
| Boolean iO with exact correctness | Conditional | Quantitative B and the path bound of Theorem 53.6 | Theorem 53.7 | Width and loss accounting traced. Path review pending | Keep conditional |
| Guessing the middle snapshot characterizes B | Proved comparison in manuscript | Ordinary reversible walk at the stated horizon | Proposition 53.22 | Finite checks include ties and common first contacts | Review |
| Average-case equivalence hardness suffices for B | Proved reduction in manuscript | Specified balanced distribution with full lists | Proposition 53.23 | Checked weight moves, alignment and exact labels on finite cases | Review |
| Reverse implication for the smaller walk | Conditional | B at both widths, direct 3-CNF paths, almost-everywhere nondeterministic hardness of UNSAT | Proposition 53.24 | Parameter and distance checks. Independent proof review pending | Retain extra premises |
| Security of the full descriptions from independent hardness | Unresolved | No such implication obtained | Question 53.25 | Evaluation-only bound with the second list withheld | Leave open |

In B both products agree in both worlds. The second decision problem
has exactly half unequal pairs. The stronger worst-case premise in the
converse supplies long paths for all large widths. Replacing it by
NP differing from coNP gives intervals of widths in this argument.
The generator variant still uses B for the outer comparison. None of
these statements establishes the full-description hardness premise.

## Scope of review

The integration traces statements, the arguments used here and the scoped
author verdicts. There is no independent proof certification. The three
December 21 reports recommend mathematical review. The December 20
transport question remains inconclusive. Only its direct 3-CNF path
argument is a premise here. The original reports and proofs were already
untracked in this checkout and remain untouched. Coverage excludes the
other research directories and unrelated work in those notes.

| Source inspected | SHA-256 |
|---|---|
| [Section 53 through 53.10](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex) | `67a6df4f137c1890d209fdc49aaaf93fd0e5947768e6fda7255eea66937ea05f` |
| [Sections 53.11–53.13](../../papers/transposition_identity_samplers/sections/stationary_evidence.tex) | `c5bb3f578580deb4aedde5f801a4628e0ea65493d19051ea4e917cb6e044735c` |
| [Direct 3-CNF proof, Proposition 7](../../experiments/20261220-172938-additive-transport-bounds/proof.tex) | `7926e23634c5e529fad6c131a1d7a6926a5acc9f6d9f7d8e19df5a4f7fa8fc7d` |
| [Transport verdict](../../experiments/20261220-172938-additive-transport-bounds/report.md) | `34847437c4adef53e0f5c6e09a3236386e03d87d250a4c321b44a14404266def` |
| [Middle snapshot, Theorem 1](../../experiments/20261221-194133-middle-snapshot/proof.tex) | `f026dc0a394dc403c1afa931519628376247078ec5650aa2bc9380d1f7476c63` |
| [Snapshot verdict](../../experiments/20261221-194133-middle-snapshot/report.md) | `7ef2c77f7700791cb6eba2cd1c138f824f71a7fc1ba6066a346f76dc770d74ee` |
| [Path search, alignment, extraction and Proposition 6](../../experiments/20261221-195504-stationary-proof-search/proof.tex) | `d01745f6c1d7d6078cdf20c81bc69a3d562ac6e7ae74af6f87a72db3e5fe1301` |
| [Search verdict](../../experiments/20261221-195504-stationary-proof-search/report.md) | `5b7d08e43ca87c2d78eb1d991629ef31f2d6bd569d76d0b1f7bfa4bf755db9c8` |
| [Equivalence distribution, implications and oracle bound](../../experiments/20261221-200020-circuit-equivalence/proof.tex) | `bc9534ea2a8fbffd7b5d351328b19e5d679922c7e0da362196eb822455c0c715` |
| [Equivalence verdict](../../experiments/20261221-200020-circuit-equivalence/report.md) | `09f238a1d82953d05199c919e253e2857cc8261c4e1f0f61c5f595a15509aed1` |

## Records and verification

- The clarification of Sections 53.2 and 53.12 states the public inputs, private draws, order of quantifiers and success measures. B bounds an acceptance gap. The separate decision premise bounds excess success over one half. Both experiments and their parameters are unchanged.
- ALT-STATIONARY-EQUIVALENCE v1 records the reductions and conditional application. Their proofs do not need an unconditional resolution of B. The reverse implication lists B explicitly as a hypothesis.
- The previous fingerprint of sr-section matches the [December 19 receipt](integration-2026-12-19-stationary-rewrites.md). The changes explain the experiment, give the two costs and move the closing question into sr-evidence. The previous statements and proofs are unchanged. ALT-STATIONARY-B v1 stays open, ALT-TOFFOLI-IO v1 conditional and ALT-GUARDED-SWAPS v1 provisional. The logical walk remains separate.
- T-ALTERNATIVES v5 adds the two decision problems and preserves rank 7, scope and stop conditions. Historical launch briefs and sampler targets are unchanged.
- Under Python 3.14.4, running `python3 -B` on each December 21 directory's `check.py` from the repository root reproduced its `results.jsonl` byte for byte, with 38, 38 and 29 records respectively. These checks cover finite identities only.
- The main and compatibility PDFs build identically. The older loose line in the problem formulation remains. The deterministic views and 25 map tests pass. Retrieval covers the new record and Assumption B.
- The inventory remains frozen. Before editing, freshness listed 860 new paths and 31 changed paths. The only additional discovery is the new manuscript source. No paths or branches were lost. The same eight pre-existing fingerprint discrepancies affect the same seven records. No unrelated evidence was reclassified.

## Edited files

- In `papers/transposition_identity_samplers/` the files are `README.md`, `main.tex`, `sections/introduction.tex`, `sections/next_steps.tex`, `sections/stationary_rewrites.tex`, the new `sections/stationary_evidence.tex`, `main.pdf` and `identity_transposition_samplers.pdf`.
- Navigation changes are `PROJECT_MAP.md` and, in `notes/project-map/`, `catalogue.json`, `RESULTS.md`, `COVERAGE.md`, `TARGETS.md` and this new `integration-2026-12-21-stationary-evidence.md`.
