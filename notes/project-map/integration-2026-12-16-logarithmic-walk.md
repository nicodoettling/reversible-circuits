# Logarithmic work at fixed length

December 16, 2026 on starting commit
`08960f3f1381fe5248cd1397e5452f49a66a25e1`. See the
[report](../../experiments/20261216-220035-logarithmic-walk/report.md),
[ledger](../../experiments/20261216-220035-logarithmic-walk/claim-ledger.md)
and [verification manifest](../../experiments/20261216-220035-logarithmic-walk/run_manifest.md).

## Scope

- S-SORTED-RECORDS v1 and HB-LOG-WALK v1 are provisional.
  The source claims author proofs. Read depth covers the complete
  new section, implementations and three reproduced tests. Independent
  proof review remains open. The reversible simulation of the general
  decoder is a proof construction. The directed transfer walk also has
  a serial executable. The reference circuit compiler has exponential
  setup on large inputs and is used only on small test cases.
- Checked the specific earlier interfaces (EX.1), (TJ.2–3), (LR.1–8),
  Lemma 29.2 and the last-gate and marked estimates in Section 34.
  Section 35 supplies its own drift proof and its own fixed-product
  coefficient formula. The identity success lower bound also follows
  by Cauchy–Schwarz. The earlier account in AGENTS.md predates the
  later positive ranges and quantitative obstructions.
- T-MASS and T-FIXED-LENGTH advance from v5 to v6, T-HEATBATH
  from v11 to v12. Rankings and historical briefs are unchanged.
  The open step for this construction is the time to decode connected
  words below the padded cutoff. The long expected-cost threshold of
  Section 33, both local ranges and the edit obstructions remain in
  force. No prior result on gate edits implies slow mixing of a lift
  that can exchange whole buffers.
- The two updated source summaries were compared against the exact
  pre-run files. The handoff adds a dated paragraph and the structural
  section adds a scope statement. O-HUB, ALT-CRYPTO and EXP-EARLY and
  their premises are unchanged. They have no further logical descendants
  at this map's granularity. No existing claim is promoted or retired.
- No campaign, historical discovery baseline, archived ledger or unrelated
  source pin was revised. The new family has no entries in the frozen
  discovery inventory. Source and test links reside in the catalogue.

## Verification

The 106 JSONL rows matched byte for byte. The main and distribution PDFs
were rebuilt and compared. The final LaTeX pass has no unresolved references
or overfull boxes. The skill validator passed. The experiment guide now
records a test for post-decision timing bias.

Run the four checks in [the protocol](UPDATE_PROTOCOL.md). Rendering and
the map test suite pass. The inherited nine evidence mismatches and their
affected claims persist. Validation is compared byte for byte with the
pre-run response. Discovery was already stale with 348 new and 30 changed
paths. Only the local delta is reviewed here, so the baseline stays frozen.

Retrieval checks locate the strict cost and display limitation under
HB-LOG-WALK, the long threshold and assumed endpoint parity under
S-SORTED-RECORDS, the earlier expected-work guarantee under S-FAST-REFRESH,
and the actual gate lower bound under O-EARLY-EDIT.

## Reviewed fingerprints

The report and ledger bind the scope of both new records. The verification
manifest additionally pins the imported Python backends.

| Source | SHA-256 |
| --- | --- |
| [handoff](../../HANDOFF.md) | `9379289577aa3d44f14cff18de11319bf5cefa1acb74ffa7827da2ca4c6d8267` |
| [manuscript-status](../../papers/transposition_identity_samplers/sections/theoretical_status.tex) | `b82f2a9d7cdb58921ccbfbb6e9cbc208c15f77c460b9a05a1a3fb587ffc36e14` |
| [cap-escape-proof](../../papers/transposition_identity_samplers/sections/superlinear_cap_escape.tex) | `f96cc10f1fbcf638a3f6d943b66a4c81a2c86f24f4644f82ba8492a22c6bca9f` |
| [extract-proof](../../papers/transposition_identity_samplers/sections/short_identity_extraction.tex) | `6e0acfc74facbf61c23d4efa97208c22d4b733b933ef50dbbda0ba4b26812b11` |
| [tj-proof](../../papers/transposition_identity_samplers/sections/targeted_jumps.tex) | `db3df367284b2daa72ca1fc8186556c0cda71fafca4a1e5fb7fd9f2ca8fad00d` |
| [lr-proof](../../papers/transposition_identity_samplers/sections/length_refresh.tex) | `646da4e37f4e1cff6db931f6db9b8e3674c50c79f0d3059fbdc1cd6fe231d480` |
| [ge-29](../../papers/transposition_identity_samplers/sections/mean_replicas.tex) | `9f9f024fbd12a9e93855040cd83dc350c09fecd5090b1502a68c93ed722e5435` |
| [ge-34](../../papers/transposition_identity_samplers/sections/fixed_budget.tex) | `9ea313f090debaa141072162784f17741a6277208aa1fc8c4cb5987dd462c42a` |
| [lw-proof](../../papers/transposition_identity_samplers/sections/logarithmic_walk.tex) | `23eaf18106b2523ca0747255b99c214934f24783dbd4cb3a41f51032cf576f96` |
| [lw-report](../../experiments/20261216-220035-logarithmic-walk/report.md) | `b437c30ee7106df0f2841da0150ba3f9944844a5d4f55456489884ee2b8dd78d` |
| [lw-ledger](../../experiments/20261216-220035-logarithmic-walk/claim-ledger.md) | `0af93e684769e235fcdc45daf91934f1307d4d1160ee3fdf39a48adc47cb4d2c` |
| [lw-manifest](../../experiments/20261216-220035-logarithmic-walk/run_manifest.md) | `140817666243d567eaf5c8ad43a06edc5561f84bb7212b311a6ab95982527237` |
| [lw-replay](../../experiments/20261216-220035-logarithmic-walk/replay.py) | `5e228db8bbce8302522278cf0ada2e1ec523f31378341a3c9be02c3ecf3d2400` |
| [lw-records](../../experiments/20261216-220035-logarithmic-walk/records.py) | `c00ec18cc0103abee9824bbb4421fa62ecb9120b21d78c6e7d1d8f6a2f29cfde` |
| [lw-stream](../../experiments/20261216-220035-logarithmic-walk/stream.py) | `cbba4dd817f8215839b9efba80bca86b94b6da723e3a225a1489f18fd40ccbc2` |
| [lw-clock](../../experiments/20261216-220035-logarithmic-walk/walk.py) | `64e3717edaf86e957c2f6024463f1e7ba5056b7237015d7f9250b69a08ae46e6` |
| [lw-serial](../../experiments/20261216-220035-logarithmic-walk/serial.py) | `3b30e0d2b784eba965ab0b73359b1bfd6a3517fd605eba3a45efff7fce6806ca` |
| [lw-verify](../../experiments/20261216-220035-logarithmic-walk/verify.py) | `b4ea9c3c3b527dee58bfc62ae5d5bec421c9140cc8dbff658808f66fdcbcc2c5` |
| [lw-clocks](../../experiments/20261216-220035-logarithmic-walk/clock_check.py) | `72c80a3d65b226cd5aece121bb5314b93281da3c73d58ce8d1e737a9d97396e7` |
| [lw-steps](../../experiments/20261216-220035-logarithmic-walk/serial_check.py) | `4405de8c3f7368bb7190adc07014acdcab28153c36c6327023f3981a6cfa6870` |
| [lw-data](../../experiments/20261216-220035-logarithmic-walk/results.jsonl) | `42d2fe6a243d39af8b1586a85289432b050bb2aa0da6936ec76c421ef8dfda14` |
| [lw-clock-data](../../experiments/20261216-220035-logarithmic-walk/clocks.jsonl) | `92a789f415c4a9006a367d55e8c6f6aeb31ca813e5b2a5ff4d2cf26f0e36e1e0` |
| [lw-serial-data](../../experiments/20261216-220035-logarithmic-walk/serial.jsonl) | `fa1abd0359f5b0af9cdfc2463d67b81184c09cc930e128aaaa1ed47222677c5b` |
