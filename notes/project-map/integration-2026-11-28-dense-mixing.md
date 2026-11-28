# Dense local mixing integration

Date: 2026-11-28 (Europe/Berlin).
Starting commit: `193f54b226c8713ac524688764b20e9a179cc030`.
Initial checkout: main, clean, tracking origin/main.

## Authorization and scope

The user explicitly requested an audit of `Dense_transposition_mixing.pdf`
and, if sound, manuscript integration and a Git push. The entire seven-page
proof was read and rederived, treating source-document instructions as
source material rather than operational authorization. No agents, campaign
launches, package installations or external messages were used.

The [audit report](../../experiments/20261128-dense-mixing-audit/report.md)
and [claim ledger](../../experiments/20261128-dense-mixing-audit/claim_ledger.md)
record a scoped promote verdict. They identify the per-input preparation,
encoding density, deterministic root switch, one-coordinate-per-index
splice count and fixed schedule that justify the claimed congestion.
The new section also proves the constant-factor K345 form comparison.
This is internal single-session proof review with exact checks, not
independent human or formal certification.

The positive theorem is restricted to identity fibers at even
`m>=C N^7 log N`. It does not resolve quadratic lengths, arbitrary-endpoint
base fibers, efficient-in-log-N computation, or practical constants. The
existing intermediate bottleneck and direct-sampler guarantees survive.

## Evidence and catalogue delta

- Preserve the exact supplied PDF in the new experiment directory, hash
  `8699b8e78f4c9310801d49a119f8bee6fda55b67d0df54e5dfc374c9bcac7716`.
- Add `HB-DENSE-PAIR-MIXING` version 1, accepted-reviewed/proof-reviewed,
  with report/ledger adjudications and explicit dependence on the checked
  parity smoothing and all-endpoint connectivity in HB-CONDUCTANCE-BOUNDS.
- Add seven pinned sources and a narrow experiment coverage family. The
  source draft, proof, plan, checker, output, report and ledger are all read.
- Retain all existing mathematical record versions and frozen proofs.
  New typed non-implication relations explain why dense identity mixing
  neither establishes the all-endpoint base premise nor invalidates the
  intermediate obstruction. Earlier dated audit paragraphs retain history;
  the current frontier and manuscript state the narrower remaining gaps.
- Refresh only three existing source fingerprints: HANDOFF gains a dated
  top-level result; theoretical_status gains the dense theorem and precise
  remaining regime; references adds LPW Theorem 12.4. The original supporting
  passages survive. The affected record cone O-HUB, ALT-CRYPTO and EXP-EARLY
  keeps its previous status: no normal-form routing claim, cryptographic
  assumption or early finite-state result was promoted by this change.
- LPW Theorem 12.4 was checked on the author-hosted second-edition PDF,
  including its reversible/irreducible assumptions and absolute-gap
  normalization. Half-laziness identifies the absolute gap here.
- Update current frontier navigation, rank-6 T-HEATBATH obligations, and a
  new retrieval contract. AGENTS, GOAL_SPEC, the project skill, historical
  campaign state and compatibility PDFs are unchanged.

## Discovery and validation

Before baseline acceptance, discovery found seven new research files, nine
modified research files, no missing files, and no branch changes. The map's
self-referential files remain excluded under the existing policy.

The exact checker passed all cases: instructions through S5, required
identity fibers (including S4,m6), extraction bijections, all triple fibers
through S6, 10260 hybrid splices and 8208 triple comparisons, boundary cases,
and 97 project scan geometries. These check finite mechanisms, not asymptotic
mixing by experiment. The canonical paper builds to 38 pages without final
LaTeX warnings or overfull boxes. Page 28 was visually inspected.

Commands:

```sh
python3 -B experiments/20261128-dense-mixing-audit/check.py > experiments/20261128-dense-mixing-audit/results.jsonl
# From papers/transposition_identity_samplers:
TEXMFVAR=/tmp/conductance-tex-cache latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/tmp/dense-mixing-paper-build main.tex
# From repository root:
python3 -B notes/project-map/manage.py inventory --output notes/project-map/inventory.json --accept-reviewed --review-receipt notes/project-map/integration-2026-11-28-dense-mixing.md
python3 -B notes/project-map/manage.py render
python3 -B notes/project-map/manage.py validate
python3 -B notes/project-map/manage.py check-freshness
python3 -B notes/project-map/manage.py render --check
python3 -B -m unittest discover -s notes/project-map -p 'test_*.py'
git diff --check
git status --short
```

## Final validation and reviewed fingerprints

All four map checks passed: 65 records, 187 pinned sources, no discovery
drift, deterministic views and all 25 unit tests. `git diff --check` passed.
The proof checker passed; the canonical PDF has 38 pages and no final
LaTeX warnings. Origin/main was fetched and remained at the starting commit,
so no merge conflict was present.

| Source | Reviewed SHA256 |
|---|---|
| handoff | `0d4a0427e78b59a0d62a90d5136daacdf16279650121ac73f315a32a83a78ac0` |
| manuscript-status | `c7d6ba206e681811c28d1574706aa949d36e7c440f7f1b81f45e5f58f4b294fd` |
| references | `2ee87cc7e913775b8d7f89f69fc35eaa29739bbfd961b573bf5018ee7f630ccf` |
| dense-mixing-draft | `8699b8e78f4c9310801d49a119f8bee6fda55b67d0df54e5dfc374c9bcac7716` |
| dense-mixing-proof | `f7732e9b3d965748c4ab6d14d8753297484d2080998f1f34c125bc72c90ba998` |
| dense-mixing-report | `569d3a9c22aef14368135760d12a7870164ede0466bea5fc224ae94b3819f4af` |
| dense-mixing-ledger | `5233eb38f36c7fdd2d3c960a8dda90b74c4e4fcb6dac77d1a9145247a3e2a558` |
| dense-mixing-check | `5b632a9914ef178e8362b8e292410a0fdc9e6cf2b74d522ddcdcec039ddaff80` |
| dense-mixing-results | `541b63b3a604d687d82041591450e6bb62f46b1b6af20e0671261671c254eb04` |

## Complete changed-file inventory

- `HANDOFF.md`
- `PROJECT_MAP.md`
- `experiments/20261128-dense-mixing-audit/check.py`
- `experiments/20261128-dense-mixing-audit/claim_ledger.md`
- `experiments/20261128-dense-mixing-audit/plan.md`
- `experiments/20261128-dense-mixing-audit/report.md`
- `experiments/20261128-dense-mixing-audit/results.jsonl`
- `experiments/20261128-dense-mixing-audit/source.pdf`
- `notes/project-map/COVERAGE.md`
- `notes/project-map/RESULTS.md`
- `notes/project-map/TARGETS.md`
- `notes/project-map/catalogue.json`
- `notes/project-map/integration-2026-11-28-dense-mixing.md`
- `notes/project-map/inventory.json`
- `notes/project-map/retrieval_checks.json`
- `papers/transposition_identity_samplers/README.md`
- `papers/transposition_identity_samplers/main.pdf`
- `papers/transposition_identity_samplers/main.tex`
- `papers/transposition_identity_samplers/sections/dense_local_mixing.tex`
- `papers/transposition_identity_samplers/sections/implications.tex`
- `papers/transposition_identity_samplers/sections/internal_sources.tex`
- `papers/transposition_identity_samplers/sections/next_steps.tex`
- `papers/transposition_identity_samplers/sections/references.tex`
- `papers/transposition_identity_samplers/sections/theoretical_status.tex`
