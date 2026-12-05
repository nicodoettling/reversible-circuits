# Finite attacks on the actual public noisy local-rewrite code

**Verdict: reject the tested small parameters as secure examples. The growing
computational conjecture remains unresolved.** A cheap literal gate-count
statistic distinguishes the planted and null laws strongly, without reading
the public program. This is unfavorable evidence for the frozen proposal;
finite samples are not an asymptotic break.

## Definition and implementation

The tested distribution is exactly the frozen 2026-12-04 program law, simulated
with recorded Python pseudorandom seeds: distinct positive-control NCT gates,
rightmost-first products, m=2n^2, T=m^2, t=floor(m/16), half-lazy program steps,
uniform r in {2,3,4,5}, uniform nonwrapping window and b-bit public offset where
b=n+ceil(log2 T)+ceil(log2(d^5))+40. Each step cyclically shifts the rank in the
complete lexicographically sorted same-product fiber. Every sample has an
independent fresh program. Noise replaces t distinct positions by independent
uniform gates, including coincident replacements.

For every fixed program, the clean target is uniform on the image of the
uniform palindrome source. It is not asserted to be uniform on all identity
circuits. Null samples have the same program law and an independent uniform
gate list. The code uses full truth tables for finite exact fibers. That
backend is exponential in n; the strongest distinguishing statistic itself
needs only literal gate counts and is polynomial-time in the compact input.

## Heldout results

Define O(Y) as the number of distinct gate symbols whose multiplicity in Y is
odd. A palindrome starts with O=0. Local moves can change O, so this is not an
exact invariant; nevertheless a large finite bias survives the frozen schedule
and noise.

Training chooses one threshold/direction separately for each predeclared
feature. All thresholds are frozen before test generation. Independent
confirmation uses seed offset 40,000,000 and does not refit. The headline
confirmation results are:

| n | m,T,t | rule predicting planted | correct / heldout | accuracy; Wilson 95% interval |
|---|---|---|---|---|
| 4 | 32,1024,2 | O<=10 | 815/1024 | 79.59%; 77.01–81.95% |
| 5 | 50,2500,3 | O<=16 | 489/512 | 95.51%; 93.35–96.99% |
| 6 | 72,5184,4 | O<=22 | 127/128 | 99.22%; 95.71–99.86% |

The original pilot heldouts gave 216/256 at n=4 and 119/128 at n=5 for these
same rules. The lower n=4 confirmation estimate is retained. The n=6 pilot
uses m=72,T=5184,t=4, with eight training pairs and two independent sixteen-pair
test batches. O<=22 and distinct-symbol-count<=42 both scored 64/64 in that
pilot. Their independent confirmation scored 127/128 for both rules, split
63/64 and 64/64 across the two batches. For O<=22, 63/64 planted words and
0/64 null words were accepted as planted. The one planted failure is retained.

Mean O in confirmation was planted 8.039 versus null 12.883 at n=4 and planted
11.750 versus null 23.383 at n=5. Before noise the planted means were 6.438 and
8.617. At n=6 the corresponding noisy means were planted 14.406 versus null
37.219, with clean planted mean 8.938. Every clean sample evaluated to identity. The count gap is substantially
larger than a small deviation of a single gate coordinate.

## Other tests and negative findings

On fresh n=4 confirmation, the training-best endpoint-cycle threshold scored
852/1024 (83.20%). It requires a full permutation table in this implementation
and is not an efficient asymptotic attack. Testing only whether Y(0)=0 scored
695/1024 (67.87%); this feature is efficiently computable on the compact circuit.
At n=5 the corresponding fixed-zero test scored 331/512 (64.65%).

Applying the public inverse and testing odd multiplicities gave 765/1024 at
n=4 and 466/512 at n=5. Public-inverse mirror matches were weaker, 572/1024 and
346/512. The explicit inverse is expensive but polynomial under the frozen
constant-window enumeration convention. These tests are not stronger than the
direct odd-count attack in these samples.

NOT-only parity was inconclusive: 540/1024 at n=4 and 276/512 at n=5; both
Wilson intervals include one half. CNOT-only parity was likewise inconclusive:
499/1024 and 278/512. At n=6 the training-selected NOT and CNOT parity rules
scored 61/128 and 68/128, also inconclusive. These negative results are retained. The report does not
claim additive invariance or use a parity shortcut in place of the actual
kernel.

## Transition diagnostics

Independent runs record every move that changes the gate-count parity vector.
From their complete local before/after blocks one can reconstruct each signed
global change in O. In 32 trajectories at n=4, 32 at n=5 and 16 at n=6, the
mean number of parity-vector-changing moves was 54.66, 74.53 and 85.50;
the corresponding final clean O means were 5.438, 8.063 and 8.000. Thus many
parity changes cancel; merely bounding their total number does not explain the
observed gap sharply. No r=2 update changed the parity vector in these runs.

Mean NOT-parity-changing moves fell from 7.72 to 5.53 to 1.375. This suggests
a separate rarity calculation worth examining, but the diagnostic is finite
and supplies no bound as n grows. `diagnostic-summary.json` retains all signed
change histograms, split by block size, and exact null odd-count moments.

## Validation and reproduction

The implementation enumerates all 1,360 n=2 words of lengths 2 through 5 and
checks every full same-product fiber against direct enumeration. Strengthened
validation checks all r=2,3 words at n=4 (22,736 words) and n=5 (169,400 words)
against independently assembled direct-product buckets, with exact lex ranks.
Sampled longer fibers have all products checked. Three full-program arbitrary
word round trips at each n validate inversion and endpoint preservation.
The n=6 pilot also passed sampled fibers and three full round trips. Its
confirmation additionally checked all 893,952 words of lengths 2 and 3.

| candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict |
|---|---|---|---|---|---|
| public noisy NCT rewrite code | conditional uniform Code_R, then stated replacement noise | all clean words yes; noisy words need not | not a Hurwitz-orbit claim | complete short fibers, round trips, frozen heldout attacks | reject tested finite security; asymptotic unresolved |

All raw files retain the complete sampled word, clean word and source when
planted, inverse when computed, exact program seed, hash of the full step list,
noise positions, feature values and split label. Programs regenerate from
their seed and b. Seeds are defined in `attack.py`; the two heldout families
use separate bases. `*-summary.json` records exact commands, parameters,
repository commit and Python version. `diagnose.py` and `summarize.py` require
only Python 3.12.3 standard-library modules. No dependencies were installed.

**Scope:** these results test the actual proposed distribution and identify a
very cheap attack, but they neither prove growing-regime insecurity nor provide
evidence for any secure replacement schedule. The first unproved step is a
growing-n bound for the planted distribution of O or another efficient feature.

## File inventory

Only this role directory was edited. Source/document files: `plan.md`,
`checkpoint.md`, `report.md`, `attack.py`, `diagnose.py`, `summarize.py`.
Validation/aggregate files: `validation.json`, `diagnostic-summary.json`.
Transition raw files: `diagnostics-n4.jsonl`, `diagnostics-n5.jsonl`,
`diagnostics-n6.jsonl`. Each of `main-n4`, `main-n5`, `pilot-n6`, `confirm-n4`,
`confirm-n5`, `confirm-n6` has `.jsonl`, `-models.json`, and `-summary.json`
artifacts. Total 29 files, approximately 3.3 MiB. No commit, push or package
installation was performed. Final `git status --short -- <role-directory>`
reports this new directory only.
