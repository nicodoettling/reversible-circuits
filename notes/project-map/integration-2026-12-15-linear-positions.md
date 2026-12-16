# Uniform successful positions at linear length

The run started on December 15, 2026 at 21:57 UTC, at commit
c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b with 47 changed files
already present. The manuscript, tests and ledgers use the research
start date. Integration finished after midnight in Berlin.
See the [report](../../experiments/20261215-220640-uniform-linear-subsequences/report.md),
[ledger](../../experiments/20261215-220640-uniform-linear-subsequences/claim-ledger.md)
and [complete working tree manifest](../../experiments/20261215-220640-uniform-linear-subsequences/changed-files.md).
This was a single-session author proof review. No independent
certification is claimed.

## New records and review scope

The new positions model counts sets of indices and keeps repeated
spellings distinct. All four records below are version 1 at
accepted-reviewed, proof-reviewed depth.

- S-LINEAR-SOURCE uses the upper tail from Proposition 22.6 and the
  cycle recurrence. Checked support ceilings, inclusion-exclusion on
  unused fixed points and the expected cost of deferred large tables.
  No connected-count literature input is needed.
- S-POSITION-COUNTS improves the moment and lower tail at linear m.
  Checked the repeated-label counting and that the exceptional host
  probability pays even for a factorial table. The wider range of
  Theorem 22.3 retains its original statement.
- S-EXACT-POSITIONS is Theorem 23.1. Checked the first-letter maximum,
  delimiter normalization, all insertion orders, integrated cap tail
  and active cutoff. Correct for each host. Running time is averaged
  over uniform identity hosts and coins.
- S-TYPICAL-POSITIONS is Theorem 23.2. Checked reverse branch sums
  separately from outgoing mass and used conditional density bounds
  only after fixing the planted data. Polynomial overhead excludes
  the ordinary short draws. The cap-one counterexample is retained.

Theorems 22.1 and 22.2, the fixed-size mixing results, the older
sparse obligations and the exact-sparse review status are unchanged.
The current handoff hash matched on entry and the sole change to
that file is the new dated opening section. The main text, overview,
next steps and PDFs now include Section 23. There are no earlier
proof edits or unsupported status changes. T-AUDIT v4 and
T-FIXED-LENGTH v3 retain their ranks and now prioritize the new
proof checks and remaining polynomial sampling step. No old campaign
was resumed.

## Tests and exclusions

The four scripts and their exact parameters are in the report.
Machine outputs matched on replay. The 101-page PDFs agree and the
build has no unresolved references or overfull boxes. Statement
and support-source pages were inspected. The skill validator passed
on the existing skill. Automatic approval for a procedural note in
its read-only reference timed out. The same guidance is in the
report and the reference is unchanged from the starting snapshot.

The pre-run inventory showed 241 new and 30 changed entries. It
remains unaccepted because unrelated discovery is still pending.
The nine preceding proof-hash mismatches remain on manuscript-dense,
expander, references, window-proof, quadratic-proof, endpoint-buffer-proof,
rare-cap-proof, revision-history-recovery and revision-crypto-hiding.
No affected historical verdict was upgraded. The before/after validation
diagnostics and discovery deltas were compared. Check commands included

~~~sh
python3 -B notes/project-map/manage.py render --check
python3 -B notes/project-map/manage.py validate
python3 -B notes/project-map/manage.py check-freshness
python3 -B -m unittest discover -s notes/project-map -p 'test_*.py'
python3 -B notes/project-map/manage.py find --query S-LINEAR-SOURCE
python3 -B notes/project-map/manage.py find --query S-POSITION-COUNTS
python3 -B notes/project-map/manage.py find --query S-EXACT-POSITIONS
python3 -B notes/project-map/manage.py find --query S-TYPICAL-POSITIONS
~~~

## Reviewed source bindings

| Source | SHA256 |
| --- | --- |
| handoff | `265b2172e33e7ff605b9aa63b20837c9ad180b245c5769fcbd6b05e43b6e3fda` |
| extract-proof | `6e0acfc74facbf61c23d4efa97208c22d4b733b933ef50dbbda0ba4b26812b11` |
| conductance-proof | `011c0b40a926c50fe9f0ee4d2bc2005cd32c54ad9236798a87b432d48bb85984` |
| extract-code | `744f1e273a0245d374727e8a8fac41b04087fdcf69bd42c48abf4e8d1e587a74` |
| positions-proof | `750ff499e2d27d4667719439b2bd6d74d2c9bd15d963a8caea854d68ab33dd9b` |
| positions-report | `b4e75d3376729c5b26290791c26e686834eb03e87d61bc38772d279c02f99396` |
| positions-ledger | `27b890522bb8c607b564f50e539d8b201188c8797d234e8e4d814c9c85b27d3d` |
| positions-code | `faec5c7f226de3c24039a4e647d78998ef9307f2eed06b2e3ef91a995c3e0414` |
| positions-check | `3bfcf59b0914f54d83b7b26d671d1ce45dfca4d0cfaf497b5a8e67816eed98b0` |
| positions-data | `48ef8564fa5542b3421218938815e6379a49bf8fd217e4d18e6212b2881f4cdc` |
| positions-support | `b1a27db0a22fee81b13260bd499cf5da114c83ce583f42381903b7cd4d16856d` |
| positions-support-data | `c8ff29d1617b9f4d1151aea8a2b256734551b0e0cd398e127c71accab2205e46` |
| positions-smoke | `5218a13bd3b9b8ecc610df0aa7c62d7adaf49a75b6c7f02200a197d708ee74eb` |
| positions-smoke-data | `1c38bed21dcb31bdec72ccf0c2c8350da02d3a5d33c3a4ee19f4262fd600f567` |
| positions-example | `919a41af138d6e380fc2cbe516404439547a84e9991d7f19ff60b1e0fb09d57d` |
| positions-example-data | `b42ec59fb26de3c43be17b97b94bcda74ce83efc8e13d519e97c2189898ccea5` |

Rendering, 25 map tests, all four retrieval checks and the whitespace
check passed. Validation diagnostics match the initial output byte for
byte. Discovery now reports 255 new entries and 30 changed entries.
The fourteen extra entries are the thirteen new experiment files and
Section 23. The map receipt itself is excluded by the existing policy.
No branches were added or lost.
