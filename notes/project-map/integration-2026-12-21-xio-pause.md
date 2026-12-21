# Direct comparison B: pause and transfer, 2026-12-21

The user stopped the goal and both workers. The fork at
`b3ef82a2c907346f164fef83bbc88cab12530208` adds 708 files relative to
`146675c22dcb914e4d32f24749e24661a7ba5658`. All are under
`experiments/20261219-xio-direct/`. The
[coordinator ledger](../../experiments/20261219-xio-direct/resume.md)
continues the [previous report](../../experiments/20261219-xio-direct/report.md).
Start at [Q240](../../experiments/20261219-xio-direct/resume.md#next-questions-at-q240).
The [five final worker drafts](../../experiments/20261219-xio-direct/resume.md#worker-drafts-at-pause)
are preserved without coordinator review.

## Review boundary

This is an inventory transfer, not proof acceptance. The ledger reports
partial and conditional results. It does not report a general construction.
The map retains the [prior review scope](integration-2026-12-20-xio-direct.md):
XIO-GENERAL stays open; XIO-PRINT, XIO-LISTS and XIO-RANK stay provisional.
No pinned source, record version, verdict, dependency, priority, or branch
disposition changed. No research was resumed.

The file list in the ledger matches the Git additions exactly: 458 Markdown
files, 129 Python files and 121 JSON outputs. Python syntax and JSON parsing
were checked at transfer. The earlier finite check runs are reported in the
ledger, not rerun or independently certified by this integration.

## Discovery scope

The fork's discovery delta consists solely of these additions, with no
missing or changed previous entries and no new ledger branches. The
inventory records their hashes. The main worktree already differed from
the fork at `f0ad17e` (39 new paths and three changed guides in discovery,
including local settings and build outputs among the new paths). This
receipt does not accept or copy those pre-existing differences.

The [four map checks](UPDATE_PROTOCOL.md#routine-check) passed in the
integration fork: validation, freshness, rendering and 25 unit tests.
The inventory grew from 5,578 to 6,286 entries; comparison of the parsed
snapshots confirmed all previous entries and all 920 branches unchanged.
In the main checkout compare freshness against its
pre-merge delta separately. Use `manage.py find --query XIO-GENERAL` for
the mapped question; the ledger, not the catalogue, indexes the new drafts.

In addition to the [708 experiment files](../../experiments/20261219-xio-direct/resume.md#file-inventory-at-q240),
the integration changes this receipt, [catalogue.json](catalogue.json),
[inventory.json](inventory.json), [COVERAGE.md](COVERAGE.md) and
[PROJECT_MAP.md](../../PROJECT_MAP.md).
