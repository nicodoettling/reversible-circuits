# Loop state

## Current Foreground Audit Update: 2026-11-14

The five pending handoff/correction files were first committed as733b264.
The subsequently authorized foreground audit completed all three full reviews;
see reviews/20261114-audit/reconciliation-v1.md and the current section of
claim-ledger.md. This is not an autonomous loop resumption or a new iteration.

R1's qualified general probability/game lemmas survive scoped review, including
a proof-blind reconstruction. R2 rejects the abelian package as a whole while
retaining exact counts, bridge laws, quantitative reductions and the finite
planting inequalities. The claimed universal quiet budget is false. R3 rejects
the source audit as written; its restricted additive dictionary and transvection
algebra survive, but literal unique words, exact flooding and blanket L0
transfers do not. All original proof/code/raw inputs remain frozen at733b264;
new corrections and raw counterexamples are separate audit artifacts.

The review tasks listed as pending in the historical queue below are now
performed, not awaiting a restart. Their proposed repairs still need the
specified exact-version rechecks. No candidate, new hardness assumption or
WP3 model table has been produced. No statement is promoted just because a
checker passed. No map/manuscript/skill integration was performed.

Next: resolve the two user-preference questions sent during the audit, adopt
the scoped corrections, then explicitly select a new investigation. The
coordinator recommends a fixed public library as primary, setup-generated
libraries as distinct alternatives, and no blanket statistical-density
requirement. These recommendations do not silently override the original
instruction to ask about target choices. No further research is running.

## Historical Loop Queue and Handoff

Brief: `plan.md`. Ledger: `claim-ledger.md`. Raw output: `results.jsonl`.
Base commit `3299ecd`. Iteration cap: 12.

## Iterations completed: 3

| # | Date | Unit | Outcome |
| --- | --- | --- | --- |
| 1 | 2026-11-13 | bootstrap + WP1a (definitions, C-dense, nontriviality) | `definitions.md`, `proofs/c-dense.md`, `scripts/check_cdense.py`; all exact assertions pass; review R1 launched |
| 2 | 2026-11-13 | WP1b (L0, `G = (F_2)^n`) | `proofs/l0-abelian.md`, `scripts/check_l0.py`; all exact assertions pass; review R2 launched. R1 had not reported when this unit started |
| 3 | 2026-11-13 | WP2 (source audit of the sympLPN paper) | `source-audit.md`, `scripts/check_wp2.py`; the paper's group is abelian, its assumption is Shape I in the unique-decoding regime, none of its steps is a word move; transvection dictionary verified for `n <= 3`. R1, R2 still not reported |

## Work units, in order

- [x] **WP1a** Definitions D0-D4 as games; C-dense proved with exact checks;
      nontriviality criterion replaced by the `eps`-dense regime; two-track
      split recorded.
- [x] **WP1b** L0 instantiation. Standard library: exact `poly(log N, m)`
      sampler (statistical control). Public random library: sampler or
      factorizer implies light-codeword search, so none exists in the hard
      window (conditional on `LCS`); Hurwitz and small-block moves are
      confined. Planting is statistical for up to `M - n` words. D3 at L0 is
      decoding a random code. Every definition is non-vacuous at L0.
- [ ] **R1** Record the review of `proofs/c-dense.md` /
      `scripts/check_cdense.py` (`reviews/R1-cdense.md`) when it exists; fix
      or downgrade ledger rows L1-L12, N1, N2 accordingly.
- [ ] **R2** Record the review of `proofs/l0-abelian.md` /
      `scripts/check_l0.py` (`reviews/R2-l0.md`) when it exists; fix or
      downgrade ledger rows A1-A10 accordingly.
      (R1 and R2 are handled at the start of whichever firing first finds
      their files; they do not block the next unit.)
      **Status 2026-11-13: paused after iteration 3 at the user's request
      and handed over to Codex; see `report.md`.** R1 was cut off by an API
      rate limit before writing a report. Its independent checker
      `reviews/R1_check.py` was run afterwards (`reviews/R1_check.out.txt`):
      every numbered statement of `proofs/c-dense.md` confirmed numerically,
      two sentences refuted and corrected (ledger row L8). No proof reading
      exists for any file. R2 was stopped before writing anything; R3 was
      never launched. Next units: R1 proof reading, R2
      (`proofs/l0-abelian.md`), R3 (`source-audit.md`), then WP3.
- [x] **WP2** Source audit done (`source-audit.md`). sympLPN is D3 on the
      abelian group `F_2^{2n}` with a promise on the code and a qubit-weight
      noise metric; Shape I; planted word asymptotically unique, so its
      regime is opposite to the dense target; no step of the paper is a
      computational move on words. Bridge to L2: the transvection
      dictionary. Three obstructions to naive multiplicative transfers
      (O1 empirical, O2 proved inequality, O3 conjectured). Three candidate
      assumption shapes GA, GB, GC queued for WP5.
- [ ] **R3** Launch, together with the WP3 artifacts, one fresh review of
      `source-audit.md` against the PDF text and of the WP3 proofs; record
      it in `reviews/R3-*.md`.
- [ ] **WP3** Model table. Split if needed:
      (a) finite facts by computation: `Sp_4(2) ≅ S_6` and `GL_4(2) ≅ A_8`
      cross-checks against the transposition harness counts; transvection
      classes of `GL_n(F_2)`, `Sp_2n(F_2)` and the affine transvection class
      (which contains L0 and L1 as length-two words); conjugacy-class counts
      and dense onset for `n = 5, 6` by characters (Magma); Hurwitz orbits
      and invariants of transvection identity words in small cases; typical
      `rank(g-1)` (ledger W5); the bi-invariance ladder on small cases;
      L1 with phases as a group of affine circuits on `n+1` wires.
      (b) literature leads, each tied to a ledger row (C1, E1, W5, W6):
      random-transvection mixing, transvection length, Hurwitz action on
      reflection factorizations, word problem for Toffoli-type circuits.
      Output `model-table.md` with one row per model: description size,
      conjugation closure, product cost, group size, diameter, dense onset,
      class count, visible invariants, which milestone is conceivable.
- [ ] **WP4** Statistical controls: what is free without assumptions
      (L0 standard library: done; full-group library: trivial; S1
      class-chain bridge; S2; short transposition words; libraries
      bi-invariant under a large subgroup) with exact small-case checks.
- [ ] **WP5** Candidates, one at a time. Queue so far:
      **C0 mirror + free moves** (Shape II; `iota`-mirror start followed by
      Hurwitz and rotation moves in a conjugation-closed succinct model;
      security is pseudo-mixing from the mirror start);
      **C1 planted library** (Shape I; nonabelian analogue of Theorem A7:
      random library of group elements with planted identity words; first
      question is what remains after the statistical statement, i.e.
      unbounded samples or a simple fixed library);
      **GA, GB, GC** (assumption shapes from `source-audit.md` section 6,
      to be paired with a construction before they count as candidates);
      further candidates to be named from WP3-WP4.
- [ ] **WP6** Attack battery on each candidate before any `keep`.
- [ ] **WP7** `report.md`, `map-delta-proposal.md`.

## Open decisions for the user (not blocking yet)

1. **Nontriviality criterion.** The run counts a regime only if it is
   `eps`-dense (`definitions.md` section 6). By counting, this rules out
   sublinear time for any polynomial-size library generating `S_N` or
   `A_N`, including wire-local gates on `log N` wires. If sub-dense regimes
   that are only computationally pseudorandom should count, say so.
2. **Track A or Track B first.** Track A (small groups: linear and
   Clifford-type gates) fits the definitions as written. Track B
   (Toffoli-type gates generating `A_(2^n)`) is product-opaque and never
   statistically dense at `poly(n)` gates. The run proceeds with Track A
   through WP4 unless told otherwise.
3. **Which shape is wanted** (new, from L0; `proofs/l0-abelian.md`
   section 8). Shape I: the sampler also produces the gate library, with
   planted relations, and the claim is relative to that library. Shape II: a
   fixed public simple library. At L0 a decoding-type assumption on a public
   library *forbids* a sampler over it, so LPN-like assumptions point to
   Shape I. The user's stated goal reads like Shape II. The run will examine
   both in WP3-WP5. After WP2: the paper's structure supports Shape I
   only, in a regime (unique planted word) opposite to the dense target;
   it contains no non-commutative assumption. A non-commutative
   generalization is a new assumption (shapes GA, GB, GC), linked to the
   paper only through the transvection dictionary. If that is not the kind
   of grounding wanted, say so before WP5.

## Seeds added by this iteration (all conjectured; test in WP3/WP4)

- **Bi-invariance ladder.** If a library satisfies `S = H S H` for a
  subgroup `H`, the gauge group `H^(m-1)` acts freely on words and the
  problem reduces to a bridge on the double cosets `H \ G / H`. `H = G` is
  the trivial full-group library; a maximal parabolic in `GL_n(F_2)` gives
  two double cosets (easy); the Borel subgroup gives a bridge on `S_n` with
  `n = log N`; `H = 1` is the general case. The transvection class has no
  such gauge. Test: where between these does difficulty start, and are the
  gate sets with small double-coset spaces acceptable as "gates"?
- **Three length scales** seen at L0 (trivial, dense onset, saturation of
  the library) and the analogy with the transposition model's intermediate
  regime. Test in WP3 whether the transvection library has the same three
  scales and how far apart they are (finite data: dense onset about `2n`,
  diameter `n`).

## Notes for the next firing

- PDFs: `mutool draw -F txt` works; `pdftotext` and `pdftoppm` do not exist.
  A text dump of the paper may be regenerated into the scratchpad.
- `scripts/check_cdense.py` about 11 s; `scripts/check_l0.py` about 3 s.
- Literature leads remain unverified; none has been used in a proof.
