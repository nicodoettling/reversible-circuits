# Integration of gate edits and fixed-length guarantees

December 16, 2026. Starting local commit
`bacd09c0a5a5f3603dfffbab317d9be2c8368f04`. The
[report](../../experiments/20261216-133428-gate-edits/report.md),
[claim ledger](../../experiments/20261216-133428-gate-edits/claim-ledger.md)
and [verification manifest](../../experiments/20261216-133428-gate-edits/run_manifest.md)
bind the ten new v1 records. These are single-session internal proof
checks and finite replays. Independent mathematical review is pending.

## Decisions and dependencies

- HB-CUT-PREP uses (EX.1) and the precise (MW.3–6) comparison after
  replacing the preparation. It covers the earlier asymptotic long
  range and removes the exceptional starts of HB-TYPICAL-WINDOWS at
  sufficiently large constant. Rate and finite thresholds differ.
  The specific base length in the earlier reductions remains separate.
  HB-SPARSE-PAIR uses the weighted release argument for short identities.
  HB-STACK transfers either result to the uniform capped union.
- O-EARLY-EDIT and O-LENGTH-EDIT cover different regimes. The latter
  uses the actual conditional-uniform law and only a finite mean. It
  rederives the needed (RC.4) estimate from (CB.2–4). The older
  rare-cap source still has inherited drift. No new claim uses its
  stale fingerprint to establish acceptance.
- S-MEAN-REPLICAS uses HB-CUT-PREP and HB-STACK. The optional
  concentration argument also uses Section 26. The displayed process
  can change all its gates. Neither this result nor S-BOUNDED-MEAN
  gives an efficient conditioning argument at a fixed hard length.
- S-FULL-CYCLE supplies the primitive in O-TREE-CORRECTION.
  The corrected independence walk is slow. The greedy rank count
  (TC.4) in that same proof is a positive input to HB-FIXED-BUDGET.
- S-FAST-REFRESH reaches N ln N plus a linear allowance. The older
  finite thresholds are retained. The Pieri induction formula in
  [Snowden, Section 2.2, page 15](https://websites.umich.edu/~asnowden/msri19/course.pdf#page=15)
  was checked for horizontal strips, the trivial second factor,
  and the coset trace used in (FR.6). HB-FIXED-BUDGET gives a computable rate for every
  fixed length. Its thinning fails above balance, leaving G-ALL open.
- T-HEATBATH advances from v10 to v11, T-MASS and T-FIXED-LENGTH
  from v4 to v5 and T-ALTERNATIVES from v2 to v3. Ranks are unchanged.
  The priorities now include reviewing the local arguments and replacing
  the partition cost under true component weights. Earlier campaign
  outcomes and provisional review decisions are retained. Historical
  open questions in AGENTS.md predate constructive pair connectivity
  and the new length ranges. No campaign or historical brief resumed.

Read the full new sections, check programs and reports. Rechecked
the named proof interfaces and the additions to the two summary
sources against their previous pinned bytes. Earlier supporting text
and conclusions retain their prior scope. No existing logical premise
was withdrawn or changed. The new family has no stale descendant.
The map's internal status is navigation, not a second proof audit.

source | path | SHA-256
---|---|---
ge-27 | `papers/transposition_identity_samplers/sections/length_edits.tex` | `6dd5de1620ab0f98283b1a08ee7e091302fa3a48063c947601ee6fce7aa432a7`
ge-28 | `papers/transposition_identity_samplers/sections/cut_preparation.tex` | `86730e0d32d197143bcd38ca75757292832324c7de28cb0566b9c55653143ed8`
ge-29 | `papers/transposition_identity_samplers/sections/mean_replicas.tex` | `9f9f024fbd12a9e93855040cd83dc350c09fecd5090b1502a68c93ed722e5435`
ge-30 | `papers/transposition_identity_samplers/sections/sparse_pair_paths.tex` | `f7dcc57d29b43aca6eb5aad7928e256c35816f0db931dd6f3532173fdc16a76f`
ge-31 | `papers/transposition_identity_samplers/sections/linear_length_cap.tex` | `c77a71b8032898b2fb511e7fb846ba4ca3b2f0d52724a2862176f780a491d030`
ge-32 | `papers/transposition_identity_samplers/sections/tree_correction.tex` | `ec76d5f25a37549dc124c9b122d952c7e830e318b5f1078641fb77dc2edc0246`
ge-33 | `papers/transposition_identity_samplers/sections/fast_refresh.tex` | `a490d64981f3ed3925ee3cf8a694af1a73a95d2507f267585e907bb269b0fd58`
ge-34 | `papers/transposition_identity_samplers/sections/fixed_budget.tex` | `9ea313f090debaa141072162784f17741a6277208aa1fc8c4cb5987dd462c42a`
ge-report | `experiments/20261216-133428-gate-edits/report.md` | `da3a1449f664c705add4e175d4ae266d39de95d18b6eddcf2a33852a3b7a6993`
ge-ledger | `experiments/20261216-133428-gate-edits/claim-ledger.md` | `b6755c15701a1777695008d24311d3eeeccc8862aee64bc6697fc2718c86a075`
ge-manifest | `experiments/20261216-133428-gate-edits/run_manifest.md` | `599d8f61dc77b9f71622ac98a8cef4cb769e257baa8b2a4eb4fce9ee47e96d45`
ge-replay | `experiments/20261216-133428-gate-edits/replay.py` | `752b1f28a287064eee1a2f0ba67781e71a4547c7ec4835cb603f9cb5da1292b0`
ge-stack | `experiments/20261216-133428-gate-edits/stack.py` | `487f816b493fa92c74aa4653c4aa871feb595728a84f379e091e6b2f42942d65`
ge-replicas | `experiments/20261216-133428-gate-edits/replicas.py` | `ca7e58bec0b0964da229d0a0c35913c166ddbe46857761464ee9cbe2ed630c36`
ge-trees | `experiments/20261216-133428-gate-edits/tree_walk.py` | `448a7085d539728bfd680c19941da66e031a3afb95a8bb2ca73d1f71b48a6241`
ge-survivors | `experiments/20261216-133428-gate-edits/survivors.py` | `789916b9d1967dc3000fc91faeec992ee1ae32c1b6e2fd3101cd4c304783fa23`
ge-long | `experiments/20261216-133428-gate-edits/long_refresh.py` | `e9e6169db44516b4969bedba254aa8b6bd4fea01b19c831543647c9b1e91d93d`
ge-linear | `experiments/20261216-133428-gate-edits/linear_refresh.py` | `23eec75491181869ea25f83325e9b799148861a159d5d1a2fbe4e600371c352a`
ge-fixed | `experiments/20261216-133428-gate-edits/fixed.py` | `5dc556f3b9a69098bc8a0c036da9dfa19d99f3a4e7782db3c4450fdb1fe6fcdc`
ge-results-test | `experiments/20261216-133428-gate-edits/check.py` | `2c78eb61e42c43a3100487fa1f1507d67a0b73089dc328fce7aed44f0db545bf`
ge-results-data | `experiments/20261216-133428-gate-edits/results.jsonl` | `d9625663e26e301022965dc570be7159f15eb159e064359d3c666c0d3d023ca9`
ge-carrier-test | `experiments/20261216-133428-gate-edits/carrier.py` | `dc0d12bb8c948e8af0f02d95283b9690abf7b63a746bfef47c4c8eab15b467c8`
ge-carrier-data | `experiments/20261216-133428-gate-edits/carrier.jsonl` | `57c5ae896e57afe1322636d225257ceb71f21382f91caca3fbf346534118ee26`
ge-replicas-test | `experiments/20261216-133428-gate-edits/replica_check.py` | `5847e8ee02b0409f9912120b48c1dd09c6f4603c2aa1bc3e84acc132fdeb2cf1`
ge-replicas-data | `experiments/20261216-133428-gate-edits/replicas.jsonl` | `d5193d344fd6433b985c6a11d2ed1b07a2a262fb1c60bea1a5a174790ab3c73b`
ge-release-test | `experiments/20261216-133428-gate-edits/release.py` | `5091a9a37fbe4d124fac69387db77491bd35bb9ff1061332e33a88e90cb27b27`
ge-release-data | `experiments/20261216-133428-gate-edits/release.jsonl` | `0feb03d816e511d433e0ece300882767cb12806dfe8c935a0d9ec8a244659664`
ge-reverse-test | `experiments/20261216-133428-gate-edits/reverse_check.py` | `d075b4a28265a926009eb411e6ce846a3a7cf5cfb4663859092f42eba2c65e33`
ge-reverse-data | `experiments/20261216-133428-gate-edits/reverse.jsonl` | `8021dcbb7c2a30bb1856d8bd1364b703efe8d880aae74a29369666f95d6028ae`
ge-profiles-test | `experiments/20261216-133428-gate-edits/profiles.py` | `199e30483687c72da7a86f981470a6e3abb3024d40af39085b554215b46020d8`
ge-profiles-data | `experiments/20261216-133428-gate-edits/profiles.jsonl` | `ebe364629b0e6c73b4bae7bcfe64190664d32bad9473a93ee35f3295b8a2c871`
ge-tree-test | `experiments/20261216-133428-gate-edits/tree_check.py` | `0aeac572e6f99248365d193d175ecde88896f6d52915e97896fb63d7fc54b419`
ge-tree-data | `experiments/20261216-133428-gate-edits/tree.jsonl` | `97eae48e8bfba07e19fb6578aee9d3abda4dc624326feb782eefdb7049db111a`
ge-survivors-test | `experiments/20261216-133428-gate-edits/survivor_check.py` | `75398636fcb8c29e1c8c829146ea64ec8546eae90272be5d9d7af1f1aa307716`
ge-survivors-data | `experiments/20261216-133428-gate-edits/survivors.jsonl` | `38ede5902be7de4ea0225e0e9f41036d717de2e44208d880d5138eeae74f3101`
ge-long-test | `experiments/20261216-133428-gate-edits/long_check.py` | `eb5c2d68aa290d363c5bfb78cba6af3bacdb2c0eb5a0a6a8a9c663c0831c722b`
ge-long-data | `experiments/20261216-133428-gate-edits/long.jsonl` | `355ad0413d1ab9c3861298f5d7e0896616947f5fec06e6cf3ba4cb102b4d1ef3`
ge-spectrum-test | `experiments/20261216-133428-gate-edits/spectrum.py` | `3125976a9819ec8327cd8a383df461c23f451f4a60ebad9ac0891c21d65d817b`
ge-spectrum-data | `experiments/20261216-133428-gate-edits/spectrum.jsonl` | `57a78b320fe420ca168348f1ed1ece0c571c35bfeb72215114ed7b034d397c8f`
ge-linear-test | `experiments/20261216-133428-gate-edits/linear_check.py` | `19d17e1bf8148657fce9f70db9b796896d4ac14f73d3186592b49ad74cb9de39`
ge-linear-data | `experiments/20261216-133428-gate-edits/linear.jsonl` | `23d674a196b728acc4f6b1a8c5568fb7c617fbbc81a99c7bc73262bb07fd213b`
ge-fixed-test | `experiments/20261216-133428-gate-edits/fixed_check.py` | `f91ff5dd11697674198655efff28d83ccc6482d7a985b795f8273d352c217908`
ge-fixed-data | `experiments/20261216-133428-gate-edits/fixed.jsonl` | `f56d687c343af0814fc8da6c786a53db4ef6400cac3a1a9ea09c10703912a79f`
handoff | `HANDOFF.md` | `fc143c81120e7eaeac7645792e647407ec95c92ef65415fd6fb82f3cf57ea265`
manuscript-status | `papers/transposition_identity_samplers/sections/theoretical_status.tex` | `cde4fd881c158a979aae21f7821fe6959a49529917179ce0b7a827eca14e5c35`
lr-proof | `papers/transposition_identity_samplers/sections/length_refresh.tex` | `646da4e37f4e1cff6db931f6db9b8e3674c50c79f0d3059fbdc1cd6fe231d480`
mw-proof | `papers/transposition_identity_samplers/sections/marked_windows.tex` | `8ba3143f017fe8def0936213575f28f4e3d465186b31c54eb241eb66b0e11f64`
conductance-proof | `papers/transposition_identity_samplers/sections/conductance_obstruction.tex` | `011c0b40a926c50fe9f0ee4d2bc2005cd32c54ad9236798a87b432d48bb85984`
cap-escape-proof | `papers/transposition_identity_samplers/sections/superlinear_cap_escape.tex` | `f96cc10f1fbcf638a3f6d943b66a4c81a2c86f24f4644f82ba8492a22c6bca9f`
tj-proof | `papers/transposition_identity_samplers/sections/targeted_jumps.tex` | `db3df367284b2daa72ca1fc8186556c0cda71fafca4a1e5fb7fd9f2ca8fad00d`
extract-proof | `papers/transposition_identity_samplers/sections/short_identity_extraction.tex` | `6e0acfc74facbf61c23d4efa97208c22d4b733b933ef50dbbda0ba4b26812b11`
extract-code | `experiments/20261215-184458-short-identity-extraction/sampler.py` | `744f1e273a0245d374727e8a8fac41b04087fdcf69bd42c48abf4e8d1e587a74`

## Verification

The verification replay matched all twelve logs. The report example
ran successfully. Both 159-page PDF outputs agree, with no unresolved
references or overfull boxes. The skill validator passed. Deterministic
map rendering and all 25 unit tests passed. Retrieval queries included
stationary cut preparation, prescribed mean buffers, fixed refresh
certificate, doubled star trap and early component barrier.

Validation has the same nine pre-existing changed evidence fingerprints
and affected cone as on entry. The following items are pending review.

```text
evidence drift: manuscript-dense: papers/transposition_identity_samplers/sections/rank_recursive_sampler.tex
evidence drift: expander: papers/transposition_identity_samplers/sections/expander_gate_sets.tex
evidence drift: references: papers/transposition_identity_samplers/sections/references.tex
evidence drift: window-proof: papers/transposition_identity_samplers/sections/growing_windows.tex
evidence drift: quadratic-proof: papers/transposition_identity_samplers/sections/quadratic_diagnostics.tex
evidence drift: endpoint-buffer-proof: papers/transposition_identity_samplers/sections/endpoint_buffer_routes.tex
evidence drift: rare-cap-proof: papers/transposition_identity_samplers/sections/rare_cap_mixing.tex
evidence drift: revision-history-recovery: papers/transposition_identity_samplers/sections/cryptographic_history_recovery.tex
evidence drift: revision-crypto-hiding: papers/transposition_identity_samplers/sections/cryptographic_hiding.tex
affected claims (recheck, not automatic refutation): ALT-EXPANDER, ALT-INTERLEAVED-FAULT-RECOVERY, HB-ENDPOINT-BUFFER, HB-QUADRATIC-REDUCTIONS, HB-WINDOW-REDUCTIONS, O-RARE-CAP-SLOW, S-DENSE-OLD
```

The candidate inventory was generated outside the map. At entry
discovery reported 302 new and 30 changed paths. At completion it
reports 348 new and 30 changed paths. The 46 additions are
the eight sections and this experiment. No files are missing and there
are no branch changes. Existing exclusions cover the map itself.
The discovery baseline remains unchanged pending unrelated reviews.
