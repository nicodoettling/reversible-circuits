# December 27 integration of spreading and hiding

Base commit `33810ef56aab5bf147e8f9d96dc4f1376206af8e`. The user requested an extension of the earlier D9 and target results and their inclusion in the main manuscript. Read the [ten-page guide](../../experiments/20261226-192101-spreading-and-hiding/guide.pdf) or go to [Section 53.18](../../papers/transposition_identity_samplers/main.pdf#page=229). The [claim ledger and replay](../../experiments/20261226-192101-spreading-and-hiding/report.md) give the conditions, checks and limitations.

## New records and status

| Record | Effective status | Scope and remaining question |
|---|---|---|
| ALT-STATIONARY-DRIFT v1 | Conditional | The earlier-clock comparison, D9, and the original B have a specified implication order. The independent-source proof uses reflections. The construction for individual positive Toffolis is open. |
| ALT-STATIONARY-SPREAD v1 | Provisional | Simultaneous avoidance, boundary restrictions, extraction, count and wire results. The relative-boundary proof now charges deviations on two intervals. |
| ALT-STATIONARY-LOCATION v1 | Conditional | Equivalences at the original clock including one actual first location bit with certain compressed records. Many linear combinations of starts are fresh. This does not include the first start. |
| ALT-STATIONARY-RESIDUE v1 | Provisional | At h=n⁴, hiding a single plus count modulo n² at stretched computational precision is equivalent to B. The independent reference is binomial. A deterministic fair bit of the exact count over n⁴−1 attempts also suffices. The exact count admits a statistical upper bound of order (ln n)/n². |
| ALT-STATIONARY-STABILIZED v1 | Provisional | Classification allowing adjacent spare pairs, finite algebraic inputs, averaged convergence for very long words, and isolated identities at fixed length. |
| ALT-STATIONARY-FIVE v1 | Provisional | An exact finite dependency supplies the seven-pair upper bound, and a different computation proves a lower bound of three. Security transfer for ordinary four- and five-letter walks changes the clock. |

T-ALTERNATIVES v7 keeps rank 7 and its existing scope and stop conditions. It adds checks on residual tests, the count reference and the clock. The residue record uses the location record. No earlier logical descendant or verdict changed. There is no new acceptance of a security conjecture, the Boolean compiler, or polynomial mixing for the explicit transposition chain.

## Distinctions and review depth

The earlier spontaneous-order experiment uses three displayed times. The actual first-location comparison needs just two endpoints and the location is private. The proposed-location histogram refers to attempts, including holds. Terminal gate counts refer to the letters printed in the last word. Their projection and parity statements have different conditions. The supplied spin manuscript permits gates and edits beyond the positive four-letter model. The new presentation has separate finite dependencies. The averaged all-test bound is insufficient in the compact regime and at M=2ⁿ.

These are author proofs, a statement and verdict trace, and same-run deterministic replays. The checks are not independent certification. The earlier untracked drift study is left in place. The statements used here were written with their proofs in the new sources. The other December 25 and 26 investigations and the legacy branch dispositions remain outside the scope of this delta.

## Bindings

The following sources are bound to their actual bytes for this integration. The verdicts, including negative searches and corrected checks, are in the ledger. The driver records the full replay commands. Supporting code and intermediate witnesses are listed in the [file inventory](../../experiments/20261226-192101-spreading-and-hiding/report.md#file-inventory).

| Source | SHA-256 |
|---|---|
| [sr27-drift](../../papers/transposition_identity_samplers/sections/stationary_drift.tex) | `c8e30e9417c76ae2dd732159b101d43205f78d4a59ad2aee0d76e61f2d7db81f` |
| [sr27-targets](../../papers/transposition_identity_samplers/sections/stationary_targets.tex) | `d04101ef0bfad20d38b88cf4d044155ff1ff78c67e8d2988fed313ec67000f5b` |
| [sr27-erasure](../../papers/transposition_identity_samplers/sections/stationary_erasure.tex) | `7c9b1d8be16dc8ddbf7bebc154f8776e398dcff4f76f162f33cd7559dc2ada45` |
| [sr27-averaging](../../papers/transposition_identity_samplers/sections/stationary_averaging.tex) | `4d96edc11304bdbf85ca95c6e97c4ec0386f491311b57061c84c8e38342a8284` |
| [sr27-extract](../../papers/transposition_identity_samplers/sections/stationary_extract.tex) | `45cf7f2a06a4f80fb3ed6fc4487e87801db4a0199d3212496cd117028d2a9727` |
| [sr27-counts](../../papers/transposition_identity_samplers/sections/stationary_counts.tex) | `6e677dfb04e14bbaafa7c67ee7feb6354dc94ce007d5d7054b0236dbfada0c90` |
| [sr27-parity](../../papers/transposition_identity_samplers/sections/stationary_parity.tex) | `2b04d77d21434e1beedb63e1d787435ea964050f0de5cff71f5012411e35ab4e` |
| [sr27-projected_targets](../../papers/transposition_identity_samplers/sections/stationary_projected_targets.tex) | `787cc90cb87b30c0901f26d424986588652cca9ddc239d91dcfc5c7d426a9744` |
| [sr27-mask](../../papers/transposition_identity_samplers/sections/stationary_mask.tex) | `419b1e608da42feaa93e45cea72f3886a7652306760a53c215106e962eeeb3b2` |
| [sr27-product_step](../../papers/transposition_identity_samplers/sections/stationary_product_step.tex) | `262d29597c3c4b989249ab57eca237ef6da9a6cd1956b628e0f99d013d85467b` |
| [sr27-record_drift](../../papers/transposition_identity_samplers/sections/stationary_record_drift.tex) | `64ef2c98a647ae4151457a36f25b68dc39fdc9121e7b8c2e491367cdcf425034` |
| [sr27-wire_bit](../../papers/transposition_identity_samplers/sections/stationary_wire_bit.tex) | `05a96c75e617536aa9293cbff308559423d933726dc3de5525b82b64956425b2` |
| [sr27-unmarked](../../papers/transposition_identity_samplers/sections/stationary_unmarked.tex) | `3c3a86903cea63fa5cd802fa559c978ba8031470966a8aae205b707d169c2594` |
| [sr27-record_chain](../../papers/transposition_identity_samplers/sections/stationary_record_chain.tex) | `892fc2058d99d36486de990e1113bf93e9a4d10b2cbbd5141f31a1ed113a234c` |
| [sr27-critical](../../papers/transposition_identity_samplers/sections/stationary_critical.tex) | `c13cf3069c9ecd1c16f5977a9ee24fddf02dec1ea0e074cd43fbf1425dc81d41` |
| [sr27-location](../../papers/transposition_identity_samplers/sections/stationary_location.tex) | `a80abcca341a5e9553069dc103246343b2e774e28f771deb89762fcfb49f1248` |
| [sr27-two_deletions](../../papers/transposition_identity_samplers/sections/stationary_two_deletions.tex) | `2eb70486c20331014e8a26a339a4b2d9d0111bc309c7b0407bf9a4fe12c2f348` |
| [sr27-location_records](../../papers/transposition_identity_samplers/sections/stationary_location_records.tex) | `5a4ef6bbd10a15f5ec5eec58be61a1b6893fedde991bf74454815a03fb234f11` |
| [sr27-trace](../../papers/transposition_identity_samplers/sections/stationary_trace.tex) | `f6de9c1a2e823bdf96b1d06c7fc4b0d13ce2e4624482db569b50ba19fb55e84e` |
| [sr27-residue](../../papers/transposition_identity_samplers/sections/stationary_residue.tex) | `a5a7d7618baee3afb0702095bc2a157a76a1c310344767b668e09e564da0b677` |
| [sr27-histogram](../../papers/transposition_identity_samplers/sections/stationary_histogram.tex) | `faf2c79c063f2d1470d0f2b7010831c565148cfac095030ec4e466c37c76d788` |
| [sr27-source](../../papers/transposition_identity_samplers/sections/stationary_source.tex) | `46b1b2cde79d4b19f3497f73fc6c1b8a839098f92fb8d42e3f1ac01d4b003c0b` |
| [sr27-benchmark](../../papers/transposition_identity_samplers/sections/stationary_benchmark.tex) | `51c3c0e55e8c734da070b8223f6ebcd13cd08cd1033c577ea13c0746cc1906de` |
| [sr27-stabilization](../../papers/transposition_identity_samplers/sections/stationary_stabilization.tex) | `9d4935f622b3105f50a9246cb1a61ffbcf69054d68520483318e888152837957` |
| [sr27-five](../../papers/transposition_identity_samplers/sections/stationary_five.tex) | `fda40e5b5d765d4499bbd05ee717b5b1f44aa4fdf29860c8df0846fd480f6224` |
| [sr27-examples](../../papers/transposition_identity_samplers/sections/stationary_examples.tex) | `7dcff5a630c55fe35478d151f6a0b04c3e39236732927257c5ff8a80d5e07e3a` |
| [sr27-rotation](../../experiments/20261226-192101-spreading-and-hiding/rotation.tex) | `3082ffd2b5c063040222aba439459cd1e1d24d896714a29067e9dc03d20d486f` |
| [sr27-dense](../../experiments/20261226-192101-spreading-and-hiding/dense.tex) | `88e59649a0fc9546d40f8497d6d06e8ee9e2388846bf4251bcd4d72cf4ad89a3` |
| [sr27-presentation](../../experiments/20261226-192101-spreading-and-hiding/presentation.tex) | `ad7895423601188d7a4014a12cd3587bb08d87268f2e036e76b2eea102ac37b4` |
| [sr27-fixed](../../experiments/20261226-192101-spreading-and-hiding/fixed.tex) | `eb0229d5271de231cc2e6a56f4f13bd12304c66f9a1cb81c2544c1bf9c1118b0` |
| [sr27-uniform](../../experiments/20261226-192101-spreading-and-hiding/uniform.tex) | `9c40736341baced06caba49109f508575603e08ad34d321a8582214e85730413` |
| [sr27-workspace](../../experiments/20261226-192101-spreading-and-hiding/workspace.tex) | `d9498ef55a30df2d2be4b0323bbb258d3a11b95c3d777ba0f0746e5373c82e3f` |
| [sr27-seven](../../experiments/20261226-192101-spreading-and-hiding/seven.tex) | `5cc1717384b5f6b68732019e794d71ae8d24c6f6453d1e067c863026af6375c1` |
| [sr27-colors](../../experiments/20261226-192101-spreading-and-hiding/colors.tex) | `d423f1589ce504d2ec77c1d0e882b4e32eb820339a70c729edd0b76ea4a3832b` |
| [sr27-inversions](../../experiments/20261226-192101-spreading-and-hiding/inversions.tex) | `4f2a5de43080e8236cc6f0c0638e5828a32ffdb7c0ff3c701cd6a4547083cdb6` |
| [sr27-triples](../../experiments/20261226-192101-spreading-and-hiding/triples.tex) | `28b3c65f139d61db9742c58a8a357183edfb3df21aeb6076c24879119beca941` |
| [sr27-ledger](../../experiments/20261226-192101-spreading-and-hiding/report.md) | `5f79f525a6cd2b940c881b8b534237010cdfa4599760592cc258ca4a66aa2896` |
| [sr27-run](../../experiments/20261226-192101-spreading-and-hiding/reproduce.sh) | `b11e4a750298ad05fda3cad0ab20d006e7c5742760e31dd2de218e31564bb6af` |
| [sr27-programs](../../experiments/20261226-192101-spreading-and-hiding/proof_paths.py) | `2cce4fd588bfcf407234d212f39d7c717e24574bccfbba9bfae5162ea9b5e05e` |
| [sr27-check-orbits](../../experiments/20261226-192101-spreading-and-hiding/orbits.jsonl) | `3e395df57c17d835ff5a9b4a5271f6c4962f47a4984d6a1361767a08819718bb` |
| [sr27-check-inventory](../../experiments/20261226-192101-spreading-and-hiding/inventory.jsonl) | `d43936736eeafb0d88dc36806483cec7d29362e626cffb3d6e01d2284258a4ad` |
| [sr27-check-proof_paths19](../../experiments/20261226-192101-spreading-and-hiding/proof_paths19.jsonl) | `2fd5ae0389901408b5c3335c807d10986010d1218bf4c95f9171f7cfb2e1ed1e` |
| [sr27-check-histogram](../../experiments/20261226-192101-spreading-and-hiding/histogram.jsonl) | `0211afe998c619264d44a71e0734666e66b1a129ee49e7a889e9b9fe8827e356` |
| [sr27-check-residue](../../experiments/20261226-192101-spreading-and-hiding/residue.jsonl) | `941693c535a26f3b925d3a7b30868d7c30e58c5f89a224479750aa10ea35d90e` |
| [sr27-check-boundary](../../experiments/20261226-192101-spreading-and-hiding/boundary.jsonl) | `2d2b70216b365a87d7eb5741150b9b1b33f783c877c425600b26bb8bd06483a2` |
| [sr27-check-rounding](../../experiments/20261226-192101-spreading-and-hiding/rounding.jsonl) | `c5ad1643c794849aff213b5cc783f1332cb9240e8429570a5a1be3c9a73da693` |
| [sr27-check-scalar](../../experiments/20261226-192101-spreading-and-hiding/scalar.jsonl) | `a7d436ffaa4efa74108e587eb9a01ebd46f5a2845060c2aaf4ffe1098f87203f` |

## Checks and unresolved discovery

- The combined replay matched all 793 rows of 74 raw JSONL files byte for byte. The 29 ledger entries are separate summaries. Replayed the final 19-slot table with both bit-plane and separate scalar action checks. Rebuilt the algebra, closure and separating-set checks with GNU library assertions and the undefined-behavior sanitizer. Rebuilt 11 research PDFs and checked the extracted text. Both copies of the 310-page manuscript match byte for byte. There is a pre-existing loose line, with no new overfull line or unresolved reference. Checked the page destinations and representative layouts.
- A fresh manuscript build from the TeX sources alone reproduced the extracted text. The supplementary PDF, algebra and model checks also passed with the interpreter hash seed fixed at 314159. The research calculations themselves are deterministic. For the late scalar check, `bash reproduce.sh scalar "$work"` follows a completed main stage. The assertion build is available with `bash reproduce.sh assertions "$work"`.
- Queried the catalogue for one-step drift, relative boundary, first location, square root modulus, stabilized spin, seven spare pairs and the earlier prescribed public list. Checked that every returned target has the intended primary paths.
- The deterministic view check and 25 unit tests passed. The validator lists exactly the same eight source drifts and seven affected records as before integration. No unrelated source hash was refreshed. The affected records are ALT-EXPANDER, ALT-INTERLEAVED-FAULT-RECOVERY, HB-ENDPOINT-BUFFER, HB-QUADRATIC-REDUCTIONS, HB-WINDOW-REDUCTIONS, O-RARE-CAP-SLOW and S-DENSE-OLD.
- The candidate inventory and before and after differences were inspected outside the map. The existing inventory was left frozen because the much larger discovery backlog has no new review. Freshness saw 1,867 new and 31 changed paths before this run, then 2,070 new and 31 changed. The 203 additional entries are the 177 files of this run and the 26 new manuscript sections. No paths or mission branches disappeared. No mission or historical brief was reclassified.
