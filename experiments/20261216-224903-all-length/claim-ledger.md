# Claim ledger

The author proof is in [Section 36](../../papers/transposition_identity_samplers/sections/all_length.tex).
“Proved” here describes that argument. The map uses provisional status
pending an independent reader. The independent checks below are separate
methods within this run.

| Claim | Status | Assumptions | Evidence or artifact | Independent check | Action |
| --- | --- | --- | --- | --- | --- |
| Rooted count extension | Empirical | Listed finite endpoint classes | rooted.py and rooted.jsonl | ConnectedRanks comparison | Keep as exploratory only |
| Polynomial bound on signed seam length | Unresolved | Mixed matched cycles | seam.py and seam.jsonl | Small boundary inverse and seeded stress | Retain inconclusive |
| Ordered cycle graph encodes all gate choices | Proved | Rightmost factor first, named sinks and ports, holds tagged | Section 36.1 and cycles.py | Rebuild graphs after reading the literal words | Promote for review |
| Two marked models are in bijection preserving blocks | Proved | Nonzero integral increments summing to zero | Lemma 36.3 and current.py | Direct chronological generation of both fibers in check_diagrams.py | Promote for review |
| Removing one label gives (AL.1) | Proved | Identity product, connected upper graph, lower components with positive even holds | Lemma 36.2 and cycles.py | Cycle-type count recurrence and weighted literal enumeration | Promote for review |
| Full fixed-length sampler is exact with polynomial expected bit cost | Proved | All transpositions, fair bits, N at least two, even length | (AL.4–6), all_length.py, ranking.py and compact.py | Literal words, both inverse directions, inactive labels, near-minimal lengths | Promote for review |
| Lift mixes in polynomially many constant local tape steps | Proved | Polynomial setup, consistent states, address switch, copies extra | Theorem 36.1, Lemma 36.5 | Poincare comparison and small finite state exhaustions in check_clock.py | Promote for review |
| Exact word at an observable stopping time | Proved | Score only the step after first arrival from zero | Section 36.4 and clock.py | Enumerated all test passages with one full retrace and fresh final bits, plus three seeded stops | Promote for review |
| Fast mixing for every bounded gate-edit rule | Refuted for the earlier obstruction regimes | Worst start and literal gate edits as in Sections 27 and 31 | Earlier manuscript, unchanged | New lift can change every displayed position | Retain limitation |
| Same construction for arbitrary target permutations | Unresolved | Would require transport with other boundary weights | Both boundaries used in (AL.3) | Negative first increment can become feasible for large input weight | Outside claim |

## Internal proof audit

- At a split, right multiplication exchanges outgoing images. Starting
  at y, the new cycle goes to the old successor of x, then follows
  the original cycle back to y. Its weight is the old forward distance
  from x to y. This explains the choice of the first outgoing port.
- The graph dimension calculation uses n sources, n sinks, t internal
  vertices and (2n+3t-h)/2 edges when there are h holds. Free marking
  bits are chords of a spanning forest. This is valid for parallel
  edges. In the lower graph use n-1 labels in that formula.
- A swapped diagram cannot have two direct edges, or a direct edge
  without stubs. Both would force a positive first increment at the
  swapped pair. Single stubs occur only in the lower model. On fusion
  both the two-stub and single-stub reduced objects have two port
  choices. For zero net increment, a real crossing in an unrooted
  cycle must be indexed in that cycle separately. Using just the
  total crossing count would not prove preservation of connectedness.
- On the lower side a component without a path has no hold. Even an
  isolated untagged label therefore fails the connectivity test. If
  the root contains no site, its upper source-sink edge is isolated
  and at least one ordinary label remains. The empty root cannot
  accidentally pass this test. Disconnected top words instead use
  (AL.4), explicitly allowing isolates.
- Equal preimage count is proved on pairs of word and auxiliary index.
  The output auxiliary index includes the untouched quotient. Starting
  from either side the next radix is already determined by the current
  node. Repacking the digits can be postponed until the tree is known.
  A connected-only sampler follows by starting with the connected index
  instead of the global assembly.
- Invalid inputs are part of the working register. Only the displayed
  register is conditioned to be valid. The factor 1/p in (AL.7) pays
  for conditioning the other register in a variance comparison. The
  opposite-selector comparison controls both the difference of the
  means and the variance within each selector. The stationary mass is
  measured at every tick, including incomplete and rejected proposals.
  The final kernel replaces the earlier separate flip action with
  resampling during both directions of the scan. Use the same probability
  to restore the previous bit in reverse. The comparison passage goes
  up and then down without a switch. Every working input along the path
  is marginally uniform and the final one is conditionally independent
  of the initial one. The hitting-time calculation concerns the actual
  clock, whose direction choices are independent of input values.

No conjectural lemma or unverified literature input is needed for
Theorem 36.1. Independent proof review is outstanding. If the task is
strengthened to editing few literal positions or to requiring the word
itself to be the entire Markov state, this lift does not supply that
stronger conclusion. The current research guide predates both the
later local lower bounds and these global constructions.
