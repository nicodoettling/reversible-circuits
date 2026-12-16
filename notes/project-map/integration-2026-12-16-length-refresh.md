# Fixed and variable length refreshes, 2026-12-16

Based on c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b with prior worktree
changes. [Section 26](../../papers/transposition_identity_samplers/sections/length_refresh.tex),
[report](../../experiments/20261216-130439-length-refresh/report.md)
and [claim ledger](../../experiments/20261216-130439-length-refresh/claim-ledger.md)
bind the following decisions. These are author arguments and
same-session checks. An independent proof audit is pending.

## Review and decisions

- S-SPARSE-REFRESH v1 records the full fixed-fiber law with each
  word occurring at one index, a dyadic excess hold and a quarter
  attempt. Checked component assembly, switching on invalid descriptions,
  the entropy rate in (LR.7)-(LR.8), rounding and the finite examples.
  The two-buffer construction concerns auxiliary computation, with
  no bound on the number of displayed gates swapped. Inputs include
  (CB.3), (TJ.2)-(TJ.3) and optionally (UP.4).
- O-REFRESH-TRANSITION v1 records the cap threshold in Theorem 26.2
  and the failure of these proposals. Reconstructed the two spanning
  tree half-words lower bound, the matching upper bound, the greedy
  prefix obstruction (LR.9) and the stationary exit estimate. Used
  Theorem 24.4 and its small-component bound. Other possible global
  proposals remain open.
- S-BOUNDED-MEAN v1 records the length-law model of Theorem 26.3.
  Checked the finite cutoff test, mean root, log-convex interpolation
  at both ends, conditional fallback cost and relative length error
  at the balanced scale. Neither full support nor a prescribed mean
  guarantees usable probability at an intermediate fixed length.
- S-UNCAPPED-MEAN v1 records the alternative entropy law and its
  concentration at zero. Checked moment interpolation, algebraic
  selection, first and second moment bound and a linear-output use
  of (EX.5) on the final block with whole-trial restarts.
- Both length proofs use (SC.2) and the Section 22 sampler. Rechecked
  [Dubrovin, Yang and Zagier](https://people.mpim-bonn.mpg.de/zagier/files/tex/ClassicalHurwitz/HurwitzRevised.pdf)
  Proposition 1, (13), (17), (19), (20) and the following Frobenius
  formula. The identity product allows reversal. Labeled ordered counts
  restore both factorials. Historical Gibbs feasibility discussions
  now have these two qualified answers. The global fixed-length target
  remains unresolved.
- T-SPARSE-EXACT-AUDIT is now v2 at rank 1, requesting scrutiny of
  Section 26 separately from the still provisional October construction.
  T-MASS and T-FIXED-LENGTH advance from v3 to v4, T-HEATBATH from v9
  to v10 and T-ALTERNATIVES from its original entry to v2. Retained
  priorities and all earlier review requirements. Future steps include
  the large connected component at balance and controlling the total
  cost of all components. No new historical campaign or brief launched.

Read the full new section and experiment files and rechecked the
specific input interfaces in existing sources. Compared the handoff
and structural summary additions to their preceding matching hashes.
Their prior supporting text is retained. The older conditional
connectivity note in AGENTS.md predates the constructive proof.
No new claim needs an orbit classification or assumes rapid mixing
of the original local walk. Previous dependent claims keep their
statuses. No unrelated evidence fingerprints were updated.

source | path | SHA-256
---|---|---
| lr-proof | `papers/transposition_identity_samplers/sections/length_refresh.tex` | `646da4e37f4e1cff6db931f6db9b8e3674c50c79f0d3059fbdc1cd6fe231d480` |
| lr-report | `experiments/20261216-130439-length-refresh/report.md` | `65f3e4db65417d07e9cccac9ed42218b6d4f590fa3644f8903b48095e51908a4` |
| lr-ledger | `experiments/20261216-130439-length-refresh/claim-ledger.md` | `297dd5d25027f45a524f349f225e4c9ed1db38fa976622d967ac9d254e24a244` |
| lr-manifest | `experiments/20261216-130439-length-refresh/run_manifest.md` | `9c96d1cdd19d443f7b606d3826109605764ed592084ced814fec1285b29f3ad7` |
| lr-code | `experiments/20261216-130439-length-refresh/refresh.py` | `d6cf1cf2c85bf2fae3d2c6f72562183e91873112a92626355024e09da8039b9b` |
| lr-connected | `experiments/20261216-130439-length-refresh/connected.py` | `2fa8f3d29b89275a19374b937056a8947523923ca166209147f037c206805153` |
| lr-uncapped | `experiments/20261216-130439-length-refresh/unbounded.py` | `59fdc225355005fd98295043bec04c0aa78fb41db0351365b18ae52819c727a8` |
| lr-check | `experiments/20261216-130439-length-refresh/check.py` | `5523e46a0bc5b1d3f793e19cce8418212e44d5367cf358a5750cea6f5fb52890` |
| lr-data | `experiments/20261216-130439-length-refresh/results.jsonl` | `983913a3e0d7c2369c2eb2ac776f40ec1e4b8c1c286d2ad1c236033944d1989a` |
| lr-extra | `experiments/20261216-130439-length-refresh/extra.py` | `4404996e67b202b2c270ba8da647ecc2a2508d420451497d8ee53f8bfe57e741` |
| lr-timing | `experiments/20261216-130439-length-refresh/timing.py` | `6e2b8edb012d888cceee9bc2306a0af42f13c404a2f564f6365a473f0e1d6eb5` |
| lr-timing-data | `experiments/20261216-130439-length-refresh/timing.jsonl` | `42e547b7f963641fa4e87986124c6fb038a06649fa81407ea808728955cfe5fe` |
| lr-extra-data | `experiments/20261216-130439-length-refresh/extra.jsonl` | `ae2feb501dc4a4f3b711a88a0a64dddfa28c8e44d7b996c1b8f15a9433324e17` |
| handoff | `HANDOFF.md` | `62a3fbf54d6f2024df2647f0649df07150b5301dc54793b918cf1758bc9bcfaf` |
| manuscript-status | `papers/transposition_identity_samplers/sections/theoretical_status.tex` | `41d884bffe0dc352f57c1d78af36131027df923e6f97567ab1f6418aaaa9f049` |
| mw-proof | `papers/transposition_identity_samplers/sections/marked_windows.tex` | `8ba3143f017fe8def0936213575f28f4e3d465186b31c54eb241eb66b0e11f64` |
| conductance-proof | `papers/transposition_identity_samplers/sections/conductance_obstruction.tex` | `011c0b40a926c50fe9f0ee4d2bc2005cd32c54ad9236798a87b432d48bb85984` |
| cap-escape-proof | `papers/transposition_identity_samplers/sections/superlinear_cap_escape.tex` | `f96cc10f1fbcf638a3f6d943b66a4c81a2c86f24f4644f82ba8492a22c6bca9f` |
| positions-proof | `papers/transposition_identity_samplers/sections/uniform_positions.tex` | `750ff499e2d27d4667719439b2bd6d74d2c9bd15d963a8caea854d68ab33dd9b` |
| tj-proof | `papers/transposition_identity_samplers/sections/targeted_jumps.tex` | `db3df367284b2daa72ca1fc8186556c0cda71fafca4a1e5fb7fd9f2ca8fad00d` |
| tj-jump | `experiments/20261216-114740-reversible-cap-jump/jump.py` | `840dcc92d9c2ef388b9b84912f8d0fdd69ff8f735388bfeb1064ae065dc64153` |
| tj-support | `experiments/20261216-114740-reversible-cap-jump/small_support.py` | `9022ad39d0e6f2cb51dc8e7502f1afb73c05235b723a6e257bd5ee9f831f58b4` |
| tj-flagged | `experiments/20261216-114740-reversible-cap-jump/flagged.py` | `c730fd87e40f07fec066a711160023cbc615f3b1e050ed59af5b6fe337e2a871` |
| extract-proof | `papers/transposition_identity_samplers/sections/short_identity_extraction.tex` | `6e0acfc74facbf61c23d4efa97208c22d4b733b933ef50dbbda0ba4b26812b11` |
| extract-code | `experiments/20261215-184458-short-identity-extraction/sampler.py` | `744f1e273a0245d374727e8a8fac41b04087fdcf69bd42c48abf4e8d1e587a74` |

## Verification and outstanding items

Both deterministic check outputs were reproduced exactly. The example
ran successfully. A separate three-seed timing study is empirical.
The PDFs agreed, with no unresolved references or overfull boxes.
The project skill validator passed. Map rendering and 25 unit tests
passed. Queries for sparse binary refresh, greedy positions obstruction,
bounded Gibbs walk and uncapped Gibbs retrieved the intended records.

Initial and final validation returned the same nine pre-existing stale
fingerprints and affected cone. They remain pending review.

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

Discovery inventory was written outside the map. The initial check
found 286 new files and 30 changed. At completion there are 302 new
and 30 changed. The 16 additions are Section 26 and this experiment.
There are no missing files or branch changes. The discovery baseline
is unchanged pending review of unrelated material. The map and its
receipts are outside discovery under the existing exclusions.
