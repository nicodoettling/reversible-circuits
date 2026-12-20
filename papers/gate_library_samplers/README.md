# Identity bridges across reversible gate libraries

[Read the PDF](main.pdf) or open the [LaTeX entry point](main.tex).
This is a standalone companion to the [transposition manuscript](../transposition_identity_samplers/).
It summarizes the project as of 19 December 2026. A report's inclusion is
not an independent proof certification or a merge of its campaign branch.

The main distinction is between **making a word close** and **giving every
closing word the right probability**. In the signed-rotation and C1 examples,
pseudorandomness lowers a storage or access cost. In S2 and S3 the proposed
advantage is instead about the time to sample a deliberately encoded family,
subject to separate assumptions about indistinguishability and statistical
sampling. It is not a typical-length result.

## Reading guide

For one example end to end, read pages 2, 6 and 8. For the latest campaign,
read pages 9-13 in sequence. The PDF has bookmarks and clickable overview rows.

| Pages | Source | Subject |
| --- | --- | --- |
| 1 | [Overview](main.tex) | Comparison table and conventions for the document |
| 2 | [Target](sections/target.tex) | Counting completions, full-word tests and cost models |
| 3 | [Transpositions](sections/transpositions.tex) | Four swaps, cycle types, components and rank recursion |
| 4 | [CNOT](sections/cnot.tex) | Star symmetry and triangular row constraints |
| 5 | [K144](sections/k144.tex) | Short-word rejection and the separate question of mixing |
| 6 | [Signed rotations](sections/rotations.tex) | Exact sampler and a six-gate example |
| 7 | [Affine gates](sections/affine.tex) | C1 at one turn and many turns |
| 8 | [LWE](sections/lwe.tex) | Replay, compressed intermediate vectors and private cell reads |
| 9 | [Signs](sections/signs.tex) | What S2 and S3 admit and how to count addresses |
| 10-11 | [Verifier gates](sections/verifier.tex) | T1, V4 and V5 at one prescribed length |
| 12 | [Hidden signs](sections/hidden.tex) | Sampling, weighting and the two residuosity premises |
| 13 | [Limits](sections/limits.tex) | Statistical implications, exceptions and the S2 advice bit |
| 14 | [Sources](sections/sources.tex) | Review priorities, revision summary and external references |

## Build

From this directory, with pdfLaTeX and latexmk installed:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

This produces `main.pdf` without reading any campaign directory.
[.gitignore](.gitignore) excludes auxiliary files and the optional
`.build/` preview directory. The PDF is intended to accompany the source.

## Evidence index

The paths below are relative to the repository root, with the indicated
directory prefix where given. Use the pinned revision, not the current
branch tip. For instance, from the repository root:

```sh
git show 95b7c66:experiments/20261213-hidden-fiber-bridges/report.md
git show 64993b2:papers/transposition_identity_samplers/sections/conductance_obstruction.tex
```

Some revisions are on separate branches and may not be present in a fresh
clone. In particular, the project map at `1172f72` lists the all-length local
mixing problem as open. The obstruction and dense mixing results cited in
the companion come from `64993b2`, not that map. Neither is used to justify
the direct samplers. For S2 and S3, consult the review decisions alongside
the report: earlier implementation checks do not certify the revised gates.

### Transposition samplers

`research/alt-generator-hardness-20261120` at `1172f72`.

- `notes/project-map/RESULTS.md`
- `papers/transposition_identity_samplers/sections/rank_recursive_sampler.tex`
- `experiments/20260905-bridge-length-phase-diagram/roles/r2-dense-threshold/report.md`
- `experiments/20260922-sparse-boundary/proof.md`

### Local walks

`master/main` at `64993b2`. Paths under `papers/transposition_identity_samplers/sections/`:

- `conductance_obstruction.tex`
- `dense_local_mixing.tex`

### K144 alphabet and generation

`campaign/alt-hardness-5h-20261128` at `0148aee`. Paths under `experiments/20261128-alternative-generator-hardness/`:

- `r1-model/model-v1.md`
- `r1-model/proof-v1.md`
- `report.md`

### K144 sampler

`campaign/k144-positive-20261129` at `251c5e6`. Paths under `experiments/20261129-k144-positive/`:

- `report.md`
- `coordinator/column-proof-v1.md`

### Star and triangular gates

`campaign/triangular-cnot-bridges-20261201` at `f647387`. Paths under `experiments/20261201-triangular-cnot-bridges/`:

- `report.md`
- `coordinator/integrated-theorem-v1.md`
- `r1-star/star-v1.md`
- `bridge_sampler.py`

### C1 at one turn

`campaign/orbit-lwe-bridges-20261212` at `dea2475`. Paths under `experiments/20261212-orbit-lwe-bridges/`:

- `report.md`

### Signed rotations, C1 and storage bounds

`campaign/quadratic-lwe-bridges-20261213` at `8aa18d0`. Paths under `experiments/20261213-quadratic-lwe-bridges/`:

- `report.md`
- `w1/freeze-law-01.md`
- `coordinator/C1-core-v1.md`
- `coordinator/C1R-proof-v1.md`
- `coordinator/C1-small-proof-v1.md`
- `coordinator/C1P-proof-v2.1.md`
- `coordinator/probe-bounds-v2.md`
- `w2/proof-f2q-01.md`
- `w2/proof-f2q-s-01.md`

### S2 and S3

`campaign/hidden-fiber-bridges-20261213` at `95b7c66`. Paths under `experiments/20261213-hidden-fiber-bridges/`:

- `report.md`
- `coordinator/theorem-a2-v2.md`
- `coordinator/target-s2-v1.md`
- `coordinator/target-s3-v1.md`
- `coordinator/repair-proof-a2-v1.md`
- `coordinator/transitive-a2-v1.md`
- `coordinator/degree-a2-v1.md`
- `coordinator/statistical-v2.md`
- `coordinator/security-v2.md`
- `w2/review2-collision-01.md`

### S2 and S3 review decisions

`campaign/hidden-fiber-bridges-20261213` at `95b7c66`. Paths under `research-campaigns/hidden-fiber-bridges-20261213/`:

- `reconciliation-a2.md`
- `reconciliation-supplements-a2.md`
- `reconciliation-actions-a2.md`
