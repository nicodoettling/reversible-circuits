# Computational Hurwitz and heat-bath moves: interim report and handover

## Subsequent Review: 2026-11-14

This handoff was committed as733b264 before the user-requested audit. Its
historical findings and review statuses below are not current acceptance.
Read the [full reconciliation](reviews/20261114-audit/reconciliation-v1.md)
and current claim ledger first. All three full reviews now exist. The general
bridge lemmas survive scoped review; the abelian package and source audit
contain refuted overclaims, not merely missing referee reports. In particular,
the t<=M-n quiet-budget claim and literal unique-word claim must not be used.
The original source/code versions are preserved. Proposed repairs remain
separately labeled until fresh exact-version recheck. No sampler candidate,
new cryptographic reduction or resumed loop has been produced by this audit.

## Historical Handoff at Intake

Date: 2026-11-13. Base commit `3299ecd` (`main`). Work commit `660cb72` on
branch `research/computational-moves-20261113`; this report and the
corrections below were made after that commit. The run is not on `main` and
not in the project map.

**Status: paused after 3 of 12 planned iterations and handed over. Verdict:
inconclusive (in progress).** No sampler candidate has been built, so the
experiment standard's sampler table is empty. Every claim below is the
previous agent's own work; review status is given per item.

## The question

From the user (2026-11-13): explore computational analogues of the project's
statistical samplers, in particular of Hurwitz and heat-bath moves, grounded
on an assumption that generalizes the one in `Literature/2603.19110v1.pdf`
(sympLPN/LSN). Target: a construction running in time sublinear in `N`,
ultimately polylogarithmic in `N`. The user expects this to require a gate
set very different from transpositions. The run brief is `plan.md`, the work
queue `STATE.md`, the claims `claim-ledger.md`.

## Findings so far

| # | Finding | Status | Where |
| --- | --- | --- | --- |
| F1 | Definitions as games: computational heat-bath = computational stationarity + forgetting (the exact heat bath is the only kernel with both); computational Hurwitz = pseudo-mixing of a public law-preserving chain; assumption template D3 | definitions | `definitions.md` |
| F2 | C-dense: once the base walk is mixed at block length `r`, a uniform identity word is close to an iid prefix plus a uniform length-`r` completion (exact formula, two bounds); every cyclic window is equally close to iid | proved (author); numerically confirmed by the R1 checker | `proofs/c-dense.md` |
| F3 | Counting bound: the dense regime needs `m >= 2 log(\|G_0\|/(1+eps^2))/log\|S\|`. Any polynomial-size library generating `S_N` or `A_N`, including wire-local gates on `log N` wires, needs `m = Omega(N)` there; dense words of polylog length need `log\|G\| = polylog N`. This is the precise form of "transpositions are too local" | proved (author); numerically confirmed | `proofs/c-dense.md`, Prop. N, Cor. N1 |
| F4 | The computational C-dense statement is an equivalence (sampler secure iff game PF holds), a restatement, not a grounding. Whether the no-sample game PF0 implies PF1 is open. Against unbounded distinguishers the two errors coincide, both equal to `E_h TV(F(h), U_S(r;h))` (observed by the R1 checker; `h` is a function of the word), so the gap is purely computational | proved (author) / unresolved | `proofs/c-dense.md`, Thm. C, Prop. C2, Remark C3 |
| F5 | Abelian case `(F_2)^n`: the single-wire NOT library has an exact `poly(log N, m)` sampler. Over a public random library any sampler or factorizer finds light codewords, so a decoding assumption forbids samplers rather than enabling them. Hurwitz and short-block moves are confined. Up to `M - n` planted identity words are statistically hidden | proved (author); the no-sampler conclusion is conditional on light-codeword hardness; **not reviewed** | `proofs/l0-abelian.md` |
| F6 | sympLPN lives on the abelian group `F_2^{2n}`: a keyed library with one asymptotically unique planted word, the opposite regime to the dense target. None of the paper's proof steps is a move on words. Bridge: Pauli vectors label symplectic transvections, on which Hurwitz moves act linearly. Public generators that are single transvections are decoded via `rank(Z - 1)` below the diameter | audit by inspection; dictionary proved and checked for `n <= 3`; peeling empirical; **not reviewed** | `source-audit.md` |

## Corrections made after the stop

The R1 reviewer's checker refuted two sentences in `proofs/c-dense.md`; both
are corrected in place and marked:

- Remark C3: `(B, iota(B'))` has law `Q_{2r,r}`, not exactly `U_S(2r; id)`,
  so PU2 captures sampler security only up to `TV(U_S(2r;id), Q_{2r,r})`
  (for example 2/15 for `S_4`, `r = 2`). Ledger row L8 updated.
- Section 5: `(B, B')` is exchangeable, but not uniform on pairs with equal
  product, as was previously stated.

## Review status

| Review | Scope | State |
| --- | --- | --- |
| R1 | `proofs/c-dense.md`, `scripts/check_cdense.py` | Reviewer cut off by an API rate limit before writing a report. Its independent checker `reviews/R1_check.py` was run afterwards (`reviews/R1_check.out.txt`): 179,119 checks pass, 10 fail, all from the two corrected sentences. No proof reading recorded |
| R2 | `proofs/l0-abelian.md`, `scripts/check_l0.py` | stopped before producing anything |
| R3 | `source-audit.md` against the PDF | never launched |

Same-model reviews are correlated; none of this is external certification.

## Open decisions for the user

Do not settle these without asking (details in `STATE.md`):

1. **Nontriviality criterion.** The run counts only the dense regime, which
   by F3 rules out sublinear time for any polynomial-size library generating
   `S_N` or `A_N`. Should regimes that are only computationally
   pseudorandom count?
2. **Track A or B first.** Track A: small groups (linear and Clifford-type
   gates, `log|G| = polylog N`). Track B: Toffoli-type gates generating
   `A_(2^n)`. The run proceeds with Track A by default.
3. **Shape I or II.** Shape I: the sampler also produces a keyed library
   with planted relations; this is what LPN-type assumptions support. Shape
   II: a fixed public simple library; this is how the user's goal reads, and
   no instance has been found yet.

## Next work, in order

1. Reviews, each by a fresh worker given the artifacts but not the
   conclusions: R1 proof reading of `proofs/c-dense.md` (numerics done), R2,
   R3. Record each in `reviews/` and update the ledger.
2. WP3 model table for the transvection groups (`GL_n(F_2)`, `Sp_2n(F_2)`,
   affine transvections) against the other models; ledger rows C1, E1, W5,
   W6 are its first tests.
3. WP4 statistical controls; WP5 candidates (queued: C0 mirror plus free
   moves, C1 planted library, assumption shapes GA, GB, GC); WP6 attacks;
   WP7 final report and `map-delta-proposal.md`.
4. Integrate into the project map only after review, following
   `notes/project-map/UPDATE_PROTOCOL.md`. Until then
   `manage.py check-freshness` lists this directory as new; that is
   expected.

## Working notes

- `plan.md`'s iteration protocol still applies except step 6, which was
  Claude-specific loop scheduling. Its guardrails stand: work inside this
  directory; do not edit `HANDOFF.md`, `AGENTS.md`, `GOAL_SPEC.md`, the
  manuscript, the project skill or the map; no commit or push unless the
  user asks.
- Checks (Python 3.12.3, standard library, run from the repository root):

  | Command | Time |
  | --- | ---: |
  | `python3 -B experiments/20261113-computational-moves/scripts/check_cdense.py --out <file>` | 11 s |
  | `python3 -B experiments/20261113-computational-moves/scripts/check_l0.py --out <file>` | 3 s |
  | `python3 -B experiments/20261113-computational-moves/scripts/check_wp2.py --out <file>` | 3 s |
  | `python3 -B experiments/20261113-computational-moves/reviews/R1_check.py` | 12 s |

  The three author checkers append to `--out`. Pass a scratch file when only
  verifying; otherwise `results.jsonl` gets duplicate records.
- PDFs: `mutool draw -F txt` works; `pdftotext` and `pdftoppm` are not
  installed.

## Starter prompt for Codex

```text
Read AGENTS.md. Then read experiments/20261113-computational-moves/report.md,
STATE.md and claim-ledger.md in that directory; plan.md is the run brief. The
run is on branch research/computational-moves-20261113, not on main and not in
the project map. All claims are the previous agent's own work; only
proofs/c-dense.md has independent (numerical) confirmation. Start with the
reviews under "Next work" (R1 proof reading, R2, R3), each by a fresh worker
given the artifacts but not the conclusions; record them in reviews/ and update
claim-ledger.md and STATE.md. Then continue with WP3. Do not decide the three
open questions in report.md yourself; ask me. Do not integrate into the project
map, commit, or push unless I ask.
```
