# Integration: direct comparison B (2026-12-20)

## Scope and evidence

The fork `research/xio-direct-20261220` advanced from `55749c9` to
`14fc7f83cbae722dea21e53d1d8bee079c1a2496`. The latter contains
[597 changed paths](../../experiments/20261219-xio-direct/report.md#fork-changes-since-55749c9),
checked against the Git diff, including the two role directories. The
integration changes one stale count in the report introduction (103 to
104), not the proofs or check outputs. The experiment
[plan](../../experiments/20261219-xio-direct/plan.md) records the original
base and the comparison B contract. No separate campaign was restarted.

The new catalogue records are version 1. Exact file hashes, statement
locators and read scopes are in the `xio-*` sources of
[catalogue.json](catalogue.json). The effective status is **provisional**
for the three restricted records and **open** for the general question.
These are statement traces, not a fresh audit of the dependency chain.
Internal reviews can be correlated. In particular the two reviews of the
Q133 argument predate its final writeup.

## Retrieval and limits

Use `python3 -B notes/project-map/manage.py find --query XIO`, or substitute
any of the four IDs below. Check the indicated sources, not just titles.

- [XIO-PRINT](RESULTS.md#xio-print): what is supplied? Q129 Section 1
  starts with triangular rules; Q130 Section 1 starts with a formula.
  Printing these on uninitialized bits is not formula discovery.
- [XIO-LISTS](RESULTS.md#xio-lists): which two lists suffice? Q131
  Sections 1-2 also require low-degree equations defining the entire graph.
  The lists do not have to identify the same intermediate cut. This is
  not a result for all two-pass circuits. The Q129 portion of XIO-PRINT
  and Q124 are inputs; Q130's general formula version is not required.
- [XIO-RANK](RESULTS.md#xio-rank): what changed from Q132 to Q133?
  Compare the scalar statements and Q133 Section 5. More rank flexibility
  costs stronger separation. The application via Q32 needs the promises
  on the specified cosets in both directions. Neither the global table
  alone nor an arbitrary source satisfies them by definition.
- [XIO-GENERAL](RESULTS.md#xio-general): what remains? Q121 Sections 1
  and 4 and Q130 Section 6 give a sufficient prediction problem, not an
  algorithm for arbitrary sources. Compare whole answers, failures included.
  The earlier conditional route uses excluded premises. No claim concerns
  uniform sampling at the endpoint.

The 104 deterministic checks in [Tests](../../experiments/20261219-xio-direct/report.md#tests)
were rerun with `python3 -B` using the listed scripts. Parsed JSON outputs
matched the corresponding recorded results. These are finite checks, not
evidence of a general asymptotic guarantee. No other microclaim is promoted.
The first target in [TARGETS.md](TARGETS.md) is a proposal, not authority to
launch. Older rankings apply within their original transposition programme.

## Discovery and preservation

The old live scope and handoff links triggered drift on HB-IRRED and
ALT-CRYPTO. [Historical scope](history/1650532/GOAL_SPEC.md) and
[historical handoff](history/1650532/HANDOFF.md) are exact copies from
`1650532de223436eb09abb363e3a09efd6a44aba`. Both match the existing SHA-256
values and locators, unchanged. They are evidence only, not current
instructions. No old claim, verdict or dependent record was upgraded.

The reviewed discovery baseline uses the integration checkout: 5,578
entries, 920 mission or ledger branches, no branch changes. Of 1,006
additions since the prior baseline, 619 paths belong to the direct
experiment. The other 387 are inventory only: three earlier experiment
directories (56, 120 and 179 files), 13 campaign files and 19 notes.
See [COVERAGE.md](COVERAGE.md) for the pending disposition. The remaining
differences are the three changed top-level guides and the absence of a
host-local settings file. Do not copy host settings or uncommitted material
from the receiving checkout into this baseline. Its local work can still
trigger freshness warnings until separately integrated.

Integration files in addition to the experiment inventory: `HANDOFF.md`,
`PROJECT_MAP.md` and, under `notes/project-map/`, this receipt,
`history/1650532/GOAL_SPEC.md`, `history/1650532/HANDOFF.md`,
`catalogue.json`, `inventory.json`, `COVERAGE.md`, `RESULTS.md` and
`TARGETS.md`. Reproduce the four checks in
[UPDATE_PROTOCOL.md](UPDATE_PROTOCOL.md#routine-check).
