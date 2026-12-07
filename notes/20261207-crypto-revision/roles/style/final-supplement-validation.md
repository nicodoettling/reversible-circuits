# Final supplement validation

Date: 2026-12-07. Verdict: **keep**, with two presentation clarifications
reported to the coordinator. No manuscript or original data was edited.

Reviewed `experiments.tex`, `sections/experimental_additions.tex`, and
`sections/cryptographic_experiments.tex`. The reproducible checker is
`validate_supplement.py`; its output is
`supplement-validation-results.json`. It imports no original experimental
module and executes none of the scripts that regenerate stored records.

Command:

```sh
python3 -B notes/20261207-crypto-revision/roles/style/validate_supplement.py
```

## Independent checks

1. Rebuilt the four-gate, two-wire alphabet from scalar NOT/CNOT definitions.
   Enumerated its length-two, length-three, and length-four same-product
   fibers independently. Replayed the stored cyclic-rank instructions for
   all three tiny programs. A new min-plus dynamic program permitted arbitrary
   substitutions after each internal instruction and none after the last.
   It reproduced the minimum-cost histograms:

   | Seed | Cost 0 | Cost 1 | Cost 2 | Cost 1 but terminal distance > 1 |
   | --- | ---: | ---: | ---: | ---: |
   | 7601 | 16 | 206 | 34 | 72 |
   | 7602 | 16 | 198 | 42 | 65 |
   | 7603 | 16 | 210 | 30 | 72 |

   Independently evaluated every clean source endpoint and its Hamming
   distance from every target. The terminal histograms are `(16,134,102,4)`,
   `(16,135,105)`, and `(16,138,102)`. Replayed all 768 stored certificates
   and checked their recorded costs against the independent minima.

2. Read all eleven larger NCT records. Seeds 7621/7622 record successful
   zero/one-fault decoding; the other nine record failure of that restricted
   decoder. The reported inverse-source distances 18 and 45 agree with those
   boundary records. Independently evaluated every stored endpoint using
   scalar gate operations. The growing-budget fixed-point counts are
   `[0,4,4,0,6,2]` at n=4 and `[9,16,9]` at n=5. Their means are exactly
   `1/6` and `17/48`. This check does not independently rerun the large decoder.

3. Independently replayed the three commuting recovered histories from their
   stored adjacent-swap programs. Each reaches its target. The recovered
   fault counts are 12, 11, and 13.

4. Recomputed the exact rational endpoint-volume sum for n=4,5,6,10,20.
   Verified both the intermediate simple bound and the asymptotic displayed
   bound, using a sixteenth-power comparison to avoid fractional powers.
   The rounded base-two logarithms are respectively `-38.411`, `-79.061`,
   `-141.326`, `-532.098`, and `-2932.424`, matching the supplement.

5. Summed the compiler raw-record state counts: 2,044 dirty-control cases,
   4,096 states from eight nine-wire examples, 16 zero-workspace states,
   and four padding-identity states. Total: 6,160. The record also lists
   three equivalent formula pairs. The supplement correctly says eight
   nine-wire examples; it does not repeat the erroneous earlier conversational
   number 64.

6. Matched the terminal-noise odd-count model thresholds and heldout counts
   to the frozen-model summary records: 815/1024, 489/512, and 127/128.
   Independently recomputed exact null acceptance using the recurrence for
   the number of symbols of odd multiplicity. From a count k, the next gate
   moves to k-1 with multiplicity k and to k+1 with multiplicity d-k.
   The resulting exact rational probabilities equal the stored fractions.
   Their percentages round to 25.2816412%, 3.5368317%, and 0.0383748%.

7. Matched the canonical chosen-pair counts to the replication raw summary:
   971/1024 at T=16, 564/1024 at T=256, and 540/1024 at T=1024, with n=5,m=16.

## Preservation of moved sampler tables

Read the original sections directly from Git HEAD. Compared their complete
`tabular` bodies against the integrated supplement, ignoring only whitespace.
All seven tables are preserved: one from `hurwitz_obstruction.tex`, three
from `conditional_block_sampling.tex`, and one each from `exact_small_cases.tex`,
`finite_spectral_evidence.tex`, and `scalable_diagnostics.tex`.
This compares every numerical row and header, not just selected entries.

The supplement explicitly keeps historical kernel normalizations separate
from the new main-paper half-lazy convention. In particular, a full refresh
has gap one before adding a half-hold. No conflict was found in that scope
statement.

## Presentation issues reported

- The tiny-endpoint table declares six numeric columns but supplies five
  fields in each row. Use five columns. This is a layout issue, not a data error.
- Calling both longer canonical-pair results “inconclusive” can obscure the
  finite evidence at T=256. Its stored Wilson 95% interval is
  `[0.52018177,0.58100115]`, above chance. At T=1024, the interval is
  `[0.49671997,0.55776314]`, which contains 1/2. Neither observation establishes
  growing-parameter security or an asymptotic attack. Recommend stating the
  finite distinction and then the shared asymptotic limitation.

## Data preservation and limits

SHA-256 digests of the principal interleaved results, audit output, and
compiler output were checked before and after validation and are unchanged.
All generated validation artifacts are inside this role directory.
No new random samples were drawn. The new tiny calculation verifies only
these finite programs. No larger decoder, compiler synthesis campaign, or
spectral computation was rerun.

Files added by this validation:

- `validate_supplement.py`
- `supplement-validation-results.json`
- `final-supplement-validation.md`
