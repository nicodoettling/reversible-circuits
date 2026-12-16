# Marked windows and the linear budget obstruction

Started at `c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b` with pre-existing
modifications and untracked research files. The [file list](../../experiments/20261216-105420-marked-window-mixing/changed-files.md)
separates this run from the initial state. The [report](../../experiments/20261216-105420-marked-window-mixing/report.md)
and [claim ledger](../../experiments/20261216-105420-marked-window-mixing/claim-ledger.md)
bind the verdicts below. Single-session author review only.

## Delta and dependency review

- HB-MARKED-WINDOWS v1 promotes Theorem 24.1. Read the full new
  [section](../../papers/transposition_identity_samplers/sections/marked_windows.tex),
  the Section 21 stationary column and intermediate density bounds,
  and Section 22's single-group assignment proof. Rechecked the
  count estimate (CB.7) and bounded-alphabet connectivity. The new
  proof only needs Lemma 21.3 with the strengthened weighted cycle
  bound. It bypasses the constant placement interval in Proposition
  21.7. Neither the old rate nor that limitation is withdrawn.
- HB-TYPICAL-WINDOWS v1 promotes Theorem 24.3. It uses only the path
  comparison part of Theorem 24.1, with a different preparation.
  Checked the exponential tail, individual-start quantifier and
  perturbation cost over the entire run. The indicator test reduces worst-case conductance to minimum escape over exceptional subsets. No worst-case base gap follows.
- O-LINEAR-WINDOW-BUDGET v1 promotes Theorem 24.4. Rechecked (CB.2–4),
  the switching proof with the exact quotient, the moment bound
  following (SC.2) and the existing DYZ normalization audit. The
  component recurrence is inherited from that audit. Reproduced its
  normalization by independent permutation counts on small ranks.
  The theorem relies on the moment estimate in the cap-escape proof,
  independently of that proof's escape conclusion. The earlier sparse
  results on other ranges and direct samplers retain their scope.
- T-HEATBATH v8 retains rank six. The base-length priority is now
  exceptional words and worst-case marking. A separate open issue is
  the all-length budget gap. The historical guide's connectivity and
  open mixing discussion predate the later results. No launch or
  campaign disposition changed.

Both handoff and manuscript-status matched their pinned sources before
this delta. The handoff adds one opening entry. The status section
updates its opening scope. No previous proof input was replaced. The
earlier overlapping scan sometimes redraws a whole short word. The
new fixed-width comparison has a different scan and polynomial rate.

## Checks and exclusions

See the [manifest](../../experiments/20261216-105420-marked-window-mixing/run_manifest.md).
All three new exact outputs and the existing supply JSON reproduced.
The paper built to 109 pages without warnings. The two tracked PDFs
match. The paired record, exceptional-proposal and connected-count
checks test proof obligations without providing asymptotic evidence
on their own. The project skill validator, deterministic rendering
and all 25 map unit tests passed. Retrieved all three IDs using find.

Before integration, validate reported nine mismatched sources, covering
manuscript-dense, expander, references, window-proof, quadratic-proof,
endpoint-buffer-proof, rare-cap-proof, revision-history-recovery and
revision-crypto-hiding. These historical discrepancies remain pending.
No altered source hash was accepted to clear a mismatch. The current
proof rederives the exit argument directly from switching and stationarity.
The baseline had 255 new entries and 30 changed entries before this run.
The final validation output is byte-identical to initial validation.
Freshness adds the twelve experiment files and the new proof, for 268 new
and 30 changed entries. The inventory stays unchanged pending review of unrelated drift.
The [full file list](../../experiments/20261216-105420-marked-window-mixing/changed-files.md)
records the new delta.

## Reviewed source bindings

| Source | SHA256 |
| --- | --- |
| handoff | `b8656f5f57b6a7e87fd08804ee4aa0b3f2f1e65b898ce05cd8360584fdcfe030` |
| manuscript-status | `ca0f3bd09c7197889e5865919910ab51425e620f0f8b4b9274dc310112e454f1` |
| clock-proof | `7098615d20e15b225cbe94d862291391f50e2eb68fc1a807f4261f39d5078589` |
| extract-proof | `6e0acfc74facbf61c23d4efa97208c22d4b733b933ef50dbbda0ba4b26812b11` |
| conductance-proof | `011c0b40a926c50fe9f0ee4d2bc2005cd32c54ad9236798a87b432d48bb85984` |
| cap-escape-proof | `f96cc10f1fbcf638a3f6d943b66a4c81a2c86f24f4644f82ba8492a22c6bca9f` |
| gap-frontier-source-audit | `f68d3a839a707a50a697773b38886020fd0dc5a1d86a50cc758e3c0b790d6528` |
| mw-proof | `8ba3143f017fe8def0936213575f28f4e3d465186b31c54eb241eb66b0e11f64` |
| mw-report | `602d40145f84b3c113d78f3be70f1b20f95731eb419e3d0b62dbc82320d1c533` |
| mw-ledger | `ee1e432d68055c59d223560e6c18c31c006c01af8df8ec9142d4a9e4306ac5d7` |
| mw-manifest | `185e200dc5a5be293e4f6090442f259c0386b410070d25729eefd63e6a31b8a1` |
| mw-check | `84e6ccb4287947b596ad3785b724a6fbf34fa60850f880705a742328b5a3731f` |
| mw-data | `bf59ff1bc4737c7b03c5ec6e502495df908df44e95fd67015a8d32b04a631fbf` |
| mw-counts | `a6387be050dfcaebd89f7ef26832d49732a3b05b85dcfebc82328661edd15b12` |
| mw-counts-data | `7f00c403404a05e5fc5f08f801f957b8acb81bb7252228c7cded56549ec0828c` |
| mw-transfer | `d802ef4ad931b897c001c518532b199baf707cd96bcc0a4bc5a3a1cf9ca6518b` |
| mw-transfer-data | `e3f3bc4d47c2f42289923f751b0c7a3f4427705dc22631f0e9bd4f7eef8aff18` |
