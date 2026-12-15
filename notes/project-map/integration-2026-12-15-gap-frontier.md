# Gap-frontier integration receipt — 2026-12-15

Prior commit: ae4bfc43122cb495b03c754588730fa61727cf97 on main, previously synchronized with origin/main. The user authorized closing the fast/slow gap and committing/pushing results to main. Run: experiments/20261215-120622-gap-frontier, started 12:06:22 UTC. The no-progress allowance was two hours; substantial audited improvements were obtained before that limit.

## Reviewed delta and verdict

- HB-DENSE-MIDDLE v1: accepted-reviewed, proof-reviewed. Uniform arbitrary prescribed-word distance-two coupling in O(N³), genuine all-root synchronization in O(N^(7/2)log N), and full global pair/K345 mixing at that sufficient length. Gap improves to c/(m⁴d³), conductance to c/(m³d³).
- O-SUPERLINEAR-CAP-ESCAPE v1: accepted-reviewed, proof-reviewed. Explicit polynomial conditional escape from A_K when m−4N−2K>sqrt(2)N. This is a limitation of a named trap, not a global mixing theorem or an extension of the slow band.
- O-LOCAL-COLLAPSE-HYBRID v1: accepted-reviewed exact refutation of two structural shortcuts. An S5 common map collapses its entire initial even radius-two ball without synchronizing all roots; an explicit prefix then removes all even fixed roots.
- T-HEATBATH v6 replaces the previous target card. Preserve the N³log N all-root, quadratic, all-endpoint base, and sharp-transition questions. A b/N block-progress estimate alone would give N³log²N with the current phase schedule.
- HB-DENSE-FOREST and prior theorem statements retain their historical scope. Its manuscript conclusion now points to the later improvement. HANDOFF and manuscript-status receive only the reviewed new summary/reference delta.

The coordinator read both complete new manuscript sections, the reset and comparison derivations, the independent reset/cap audits, and named inherited interfaces. Exact literal-instruction, shared-coordinate density, physical-route, local triple-gap, connected-count and selected-flow checks were rerun. DYZ Proposition 1 (13), degree recurrence (17), normalization (19)–(20), and the genus-zero coefficient after (28) were reopened at the primary author-hosted PDF. No external asymptotic theorem was applied outside its stated range. The local triple-gap source was fully read at Sections 1–3 and its complete rational certificates reproduced.

Review is correlated internal mathematical review, not external referee review, independent statistical evidence or formalization. The optional general-star extension is retained separately and is not a promoted dependency. Earlier narrow cap variants and exact shortcut counterexamples are retained; no minority/negative finding is discarded.

## Dependencies and affected descendants

HB-DENSE-MIDDLE depends on the unchanged marked-forest theorem and the traced one-square/RS.5/smoothing interfaces. It covers the prior sufficient dense threshold and sharpens the quantitative comparison. The cap theorem has a separately checked exact counting dependency and does not imply global expansion. No new claim relies on an unresolved Hurwitz classification theorem. Changes do not assert polynomial complexity in log N wires.

The source hash for forest-proof is updated only after reviewing its complete proof and the small concluding pointer edit. The handoff and manuscript-status hashes are updated after reviewing this run's delta against their previously matched baselines. All new source hashes are bound in catalogue.json and listed below. No other old proof fingerprint is silently refreshed.

## Preserved drift and coverage exclusions

At pre-integration validation, nine unrelated source fingerprints were already stale: manuscript-dense, expander, references, window-proof, quadratic-proof, endpoint-buffer-proof, rare-cap-proof, revision-history-recovery, revision-crypto-hiding. They remain pending. The references file additionally receives the reviewed DYZ bibliography entry, but its earlier whole-file mismatch is not thereby cleared. Affected historical claims remain reported by validation.

The filesystem discovery baseline also predates the December 10–13 results already committed by the preceding task and other earlier source/PDF changes. This run records its own family and scoped evidence but does not blanket accept that wider discovery inventory. inventory.json remains unchanged; check-freshness therefore intentionally reports pending discovery. The candidate inventory was generated at /tmp/gap-frontier-map-candidate.json for inspection only; it is not proof evidence or a durable dependency.

## Checks

- Complete exact coordinator replays and source audits: run validation.json and claim-ledger.md.
- Map render --check and all 25 map unit tests pass.
- Map validate reports the nine retained historical source mismatches; no new reviewed source mismatch should remain.
- Manuscript builds with latexmk, no undefined references/citations; final PDF is 77 pages. The new dense and cap statements were visually inspected.
- Project skill validated after procedural lessons on unconditional auxiliary laws, hybrid counterexamples, conditional tensorization and logarithmic phase costs.
- Git diff whitespace check passes. Generated TeX auxiliaries and Python caches are removed before commit; both tracked PDFs are refreshed.

## Reviewed source bindings

| Source ID | SHA256 |
| --- | --- |
| handoff | `1ab5a3e95c7f214b848ec9502228e4daa85da9615fa22997ce2b8df8815f063a` |
| manuscript-status | `2a58955454ee97bfbfc4739fa70aa4438166c601411f993bf68cfa92d2b14f49` |
| forest-proof | `c2b14e45e350c73dc3b899daa396478303f0dc8949e7556809db685cf02420a2` |
| middle-proof | `180e3a378991a4c376a28420f422eb5a19dda932c997e34e1636d924e1ff9fc6` |
| cap-escape-proof | `f96cc10f1fbcf638a3f6d943b66a4c81a2c86f24f4644f82ba8492a22c6bca9f` |
| gap-frontier-report | `9b9194c7d4fb6da053ddff404b0a8a0e14b3f2acd62c6fa648b74416682390c6` |
| gap-frontier-ledger | `85f679d9dbcded4183478e6494990d705de5254e491ba40f2762f0ad8446c6c7` |
| gap-frontier-source-audit | `f68d3a839a707a50a697773b38886020fd0dc5a1d86a50cc758e3c0b790d6528` |
| middle-derivation | `3c2d5f5a5a9d143f4f07a57e4ea8e045800584449731fddc17da9cd4e53ae744` |
| middle-audit | `e80683033cae2b0b7fa7f89f24de9e1956530ce6a0a60efc43c338878e9d2993` |
| tensorized-derivation | `dee6392d36a88174d7bba57bde180390bae78dc03d652989682120af842032ad` |
| tensorized-check | `d58ca25b53a9a966b68293b2d031fd26b90eae2d45feac28f3497a33dacf8766` |
| tensorized-results | `97008e851d3af34dd346a85912c318b0b773ee5fb872644d6b2104c9af441b70` |
| middle-check | `bee54c8b5bd97c5d33c8cbbe7bc9c5c4e3fdf58ac529c533158a1228c930e72f` |
| middle-results | `18a3f77d4d7966f6f58c0ebfc98b54d9b3884bb79003f6250eae479219d78bca` |
| middle-independent-check | `d45f3b41c87aafb45031ca430cf436c1ea126872d87b45c1cf778aa67ad0113c` |
| middle-independent-results | `b6401924cd792d3bf82d1fa2ce0a47c8ff57f4a365a7c3d6bec7ce70c92d024c` |
| local-collapse-check | `fde5161503d46b8758a1239a036d8a443a8bdd465652e0758044be9f25815a6b` |
| local-collapse-results | `4a3aa33c7cae9a31782742471118ad540740dca41cb583d21d8350b9f0310f31` |
| cap-escape-derivation | `d8b44df2cc056cef309492d689fb085e7505538628c97f7276e830138492c2ef` |
| cap-escape-audit | `c5b63d3d69a67b2e526bf502fbb8d833636a7388f527854f9dee6a59fbaf76e7` |
| cap-escape-check | `b9ebef6c2ae9e19ead3c1fc079929250d4a4f73749dccad3626897547da7ac3b` |
| cap-escape-results | `e578162cb94971fe637b42b01190fc0e8e032ea5985acc7f94d3b2577eef3d44` |
| local-triple-gap-source | `16f1dc0fc2d68ee01487e190912452ed1b767cc2220e143f841718cbe2588374` |
| cap-escape-portal-check | `a154a3acf699f10003af24d18144b0ea4ef7e39fc416de9361d3c8fa3e4b9d03` |
| cap-escape-portal-results | `2a707844fc11366070a67247f6b802a38347c0d436bb3e1e83d031f0c7b50f98` |
| gap-frontier-manuscript-audit | `1718c2cc9d7d6c1673168d1e27f30de1ab21cc3036d7bbfd2eb750e627c62bfc` |
