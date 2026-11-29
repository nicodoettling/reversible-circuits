# Checkpoint timestamp clarification v1

The manually typed heading20:18 UTC in checkpoint-v2.md is erroneous: the
subsequent direct system-clock read returned2026-11-14 20:16:42 UTC, so that
checkpoint was already published before20:16:42. Treat checkpoint heading
minutes as informal drafting labels, not evidence of exact publication time.
The frozen code/proof hashes and bounded job receipts are unaffected. A direct
system-clock read after freeze-v2.sha256 returned20:14:36 UTC, establishing that
F2 code/proof/checker were frozen by then, before the20:31:34 candidate deadline.
Future records use measured timestamps or omit an unsupported exact minute.
