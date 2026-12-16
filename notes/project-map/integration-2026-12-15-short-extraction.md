# Short identities from long uniform hosts

The prior commit was c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b with
34 changed files from the earlier all-endpoint mixing work. All earlier
proofs and run files remain intact. This integration is a single-session
author review with repeated exact checks. Independent review is pending.
See the [report](../../experiments/20261215-184458-short-identity-extraction/report.md),
[ledger](../../experiments/20261215-184458-short-identity-extraction/claim-ledger.md)
and [complete file manifest](../../experiments/20261215-184458-short-identity-extraction/changed-files.md).

## Scope and adjudication

- **S-MARKED-EXACT v1**, accepted-reviewed at proof-reviewed depth.
  Theorem 22.1 covers all endpoints of feasible parity above
  B=8N ceil(log2(N+1)). Reviewed each insertion, partner recovery,
  image orientation, count test and unnormalized output probability,
  including the exceptional bit costs. The retained stage midpoint
  test closes the original incomplete expected-cost argument. This
  improves the long fixed-accuracy range in S-DENSE by a factor of order
  N and gives exact sampling. Earlier explicit arithmetic and bounded-time
  estimates keep their separate scope.
- **S-LITERAL-EXTRACTION v1**, accepted-reviewed at proof-reviewed depth.
  Theorem 22.2 uses S-MARKED-EXACT, the ratio coin in Lemma 22.5 and
  EX.8. The earlier finite ratio example is separate from the asymptotic
  algorithm. Only the optional sparse application imports the existing
  error bound. No claim of independent retries with the same host.
- **S-WITNESS-MOMENT v1**, accepted-reviewed at proof-reviewed depth.
  Theorem 22.3 was checked from the overlap power inequality to the
  change of host measure. No dependence on the marking construction.
  The earlier finite planting evidence is compatible with a vanishing
  upper bound for these much longer hosts. This gives no security claim.
- **O-EXTRACTION-RUNS v1**, accepted-reviewed at proof-reviewed depth.
  Proposition 22.6 uses the last occurrence in an identity word to force
  a partner. Reviewed the denominator, both support tails and both
  adaptive union bounds. It excludes only the specified short-run-count
  strategy, independently of local mixing.

The endpoint estimate (CB.7) was traced directly in the unchanged
conductance proof. S-SHORT is the antecedent for full cycle counting.
The necessary recurrence and partition bound are also proved in the new
section. No claim uses the unresolved local base estimate, an extension
of the sparse regime or a conjectural connected sampler. The original
growing-window update lengths were checked as an application only.
HB-LAZY-CLOCK and its proof premises remain untouched. The handoff
received a leading section and the structural-status introduction now
distinguishes direct sampling at N log N from local mixing there. Both
previous evidence hashes matched on entry. The dating and scope of the
other claims remain unchanged.

T-MASS v3 now focuses below the new threshold. T-AUDIT v3 adds the
record inverse and cost tails. T-FIXED-LENGTH v2 retires the long
fixed-accuracy question and asks for a new regime including linear
lengths. The ranks are unchanged. No historical launch brief is resumed.
The sparse exact review remains provisional. The harder all-length
question and sharp local transition remain open.

## Verification and exclusions

The experiment report records the commands, versions, original parameters,
seeds and observed outputs. The three result files matched on replay.
Both main PDFs were rebuilt, with 94 pages, matching bytes and no
unresolved references or citations. The statement and witness-moment
pages were viewed. The project skill reference gained a reusable
record-inversion, fallback-cost and mask-weighting check. Its validator
passed. The map commands were run before and after the integration.

~~~sh
python3 -B notes/project-map/manage.py render --check
python3 -B notes/project-map/manage.py validate
python3 -B notes/project-map/manage.py check-freshness
python3 -B -m unittest discover -s notes/project-map -p 'test_*.py'
python3 -B notes/project-map/manage.py find --query S-MARKED-EXACT
python3 -B notes/project-map/manage.py find --query S-WITNESS-MOMENT
python3 -B notes/project-map/manage.py find --query S-LITERAL-EXTRACTION
python3 -B notes/project-map/manage.py find --query O-EXTRACTION-RUNS
~~~

Initial discovery showed 231 new files and 30 changed entries. The
pre-existing discovery differences remain pending, so the inventory
was not replaced. The nine earlier proof-hash mismatches remain for
manuscript-dense, expander, references, window-proof, quadratic-proof,
endpoint-buffer-proof, rare-cap-proof, revision-history-recovery and
revision-crypto-hiding. Their earlier affected claims remain flagged.
This integration neither refreshes these unmatched files nor relies on
the flagged conclusions to prove the new sampler.

## Source bindings

| Source | SHA256 |
| --- | --- |
| handoff | `8040374c9c499e5b585ceae8a47b84a57820d78b40817d5584982772c4adcf8f` |
| manuscript-status | `e0d6528504a749e9d2da92d0b3e1c0765346ed7941c62bb593e59aba29023ab0` |
| conductance-proof | `011c0b40a926c50fe9f0ee4d2bc2005cd32c54ad9236798a87b432d48bb85984` |
| short-statement | `2ef9e3bb86b8925c6fe8224ab38cdf7857b4c200af437041d886b95b4512e9d3` |
| extract-proof | `6e0acfc74facbf61c23d4efa97208c22d4b733b933ef50dbbda0ba4b26812b11` |
| extract-report | `4af1fe5a31d12105c0425b2017000880e2ea306005221b94590b75bed63bf48a` |
| extract-ledger | `28a8faf17e0c9640c07e498ca17a83e6693db7a32906596cfacbc8a235fc44d8` |
| extract-code | `744f1e273a0245d374727e8a8fac41b04087fdcf69bd42c48abf4e8d1e587a74` |
| extract-check | `b8fc93ca1fbc1d07b65bf7c4507ccc5fb3511af4c50649522b85008c137a23be` |
| extract-data | `a06ba9b761614812d6dab353f00da610ea7804bff470e79a41a97e541b5fe0bc` |
| extract-smoke | `22436bebc024c6b710593cfbd4188f10566e00b72f3d77640d433f996876f420` |
| extract-smoke-data | `bb25b5b620a507e39563f8a87999b0b275de6a3cdf9582d5e72c99927708396b` |
| extract-overlap | `4c880548b5cd33160594b5d7b66ddcef2370d723a1e8f57f609ddb8a7fa61592` |
| extract-overlap-data | `66ba391d90db0e3e91d80e35ce4be25bef9f839633736973525eca2965beae57` |

## Final check results

Deterministic rendering passed, all 25 unit tests passed and the four
retrieval queries returned the intended records. Validation diagnostics
matched the pre-run output byte for byte. Discovery after the run has 241
new entries, 30 changed entries and no missing or newly unreviewed branch
headings. Exactly ten run files and the new manuscript section account
for the eleven additions. Tracked whitespace checks and checks of all
thirteen new files passed.
