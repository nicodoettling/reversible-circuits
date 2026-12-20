# Claim ledger

Claim | Status | Assumptions | Evidence/artifact | Independent check | Action
--- | --- | --- | --- | --- | ---
Direct cycle fold preserves uniformity | proved in author argument | no marked-graph input | Proposition 39.4, fold.py | all reverse masses on listed fibers including all 72,315 states for (6,6) in fold.jsonl | keep for audit
The fold alone mixes for all lengths | refuted | six repetitions of one swap at (6,6) | Proposition 39.4 | 59,985 frozen words at (6,6) | reject
Two ancestral orders give (N!)² times each component count | conditional author proof | Section 36 counting identity | (FS.1–2) | parent maps, direct linear extension counts and literal fibers in forests.jsonl | keep for audit
The assembly opens and closes with the right law | conditional author proof | Section 36 marked bijection | (FS.3–5), circuit.py | separate length-four enumeration of the first decision, seeded round trips for other groups | audit the inverse
Gap ≥1/(8m) on words and constant profile escape | conditional author proof | conditional exposure above, m positive, N≥3 | (FS.6) | heat.jsonl checks a single group, moves.jsonl shows actual jumps | keep for audit
Weighted cards have the required masses, drift and escape | proved in author argument | positive integer weights | Lemma 39.3 | exact totals, tiny column flows and common directions in cards.jsonl | keep
Uniform stationary reading with bounded-work updates | conditional author proof | forward construction and indexed random access | Theorem 39.1 and coupling | results.jsonl and moves.jsonl are finite checks | keep for audit
Exact stop | conditional author proof | independent redraw version only | last paragraph on expected work | 15 seeded stops in moves.jsonl | keep separately
Few changed tree edges or packets can change arbitrarily many isolated pairs | refuted | unchanged edges retain packets | each affected pair meets a change | check the six-wire regrouping | include the first decision
Logarithmic arbitrary gate query or explicit reconstruction | unresolved | no such claim in Section 39 | reading can traverse the assembly | no runtime extrapolation | try minimum connected length

The author checked the statements against the indicated finite tests.
There has been no independent proof certification. The full proof of
the earlier marked bijection was not repeated here.
