# Claim ledger

Proof status is the author's assessment. Every new asymptotic result
is provisional for project integration until independent review.

| Claim | Status | Assumptions | Evidence or artifact | Independent check | Action |
|---|---|---|---|---|---|
| Uniform law and logarithmic dyadic step | Proved | Explicit array, random access, polynomial m in N for O(log N) | Section 37 opening and local.py | Exhaustive product fibers, all columns and dyadic bit choices on small nontrivial cases | Promote |
| Polynomial worst-start pair mixing under (LCu.1) | Proved by author argument | All unordered transpositions, fixed even identity length, uniform law | Theorem 37.1 in proof.pdf | Internal reverse counts, tests below, no independent referee | Promote for review |
| Reweighting gains at most 4L on any cut | Proved | Uniform stationary display and only L specified slot sets | Proposition 37.2 | Bounding rows and columns per exterior requires no reversibility of the policy | Keep |
| Tail bound (LCu.6) | Proved by author argument | Exclude isolated doubled components, use fair independent carrier choices | Lemma 37.3 and check_fold.py | Literal bit strings, equal pairs, degree counts, lost-label uniqueness, exact squared inequality | Audit |
| Cycle multiplicity and rewrite | Proved by author argument | Simple support graph after folding, ordered slots | Lemma 37.4 and (LCu.7–8) | Time criterion, ordered path spellings, inverse of gap conjugation and each physical step in check_surgery.py | Audit |
| All lengths by reweighting adjacent moves | Refuted | Stationary uniform, worst starts | Section 27 Theorem 27.2 | Existing theorem applies with two edits per update at its transition lengths | Reject |
| Exact stationary flow of q unions and approximation of the restricted optimum | Proved by author argument | Stationary unrounded pair heat bath | Proposition 37.5 and cuts.py | Literal directed transitions on tiny states, brute-force minimum in small profiles | Keep |
| Thresholds always achieve the best q cut | Refuted | Same kernel | levels.jsonl | Exact cycle-type counts and exhaustive subsets at (100,20) and (196,28) | Retain counterexamples |
| Macroscopic fast mixing from escaping identified q cuts alone | Unresolved as a sufficient criterion | Would require control of cuts splitting levels | No global comparison from q alone | The positive proof instead routes between arbitrary words | Keep separate |
| Larger finite scan | Exact calculations conditional on connected recurrence | (AL.1) from Section 36 for integer counts | scan.jsonl | Small cases verified by a second algorithm without (AL.1) | Do not extrapolate |

## Audit notes

- The small components excluded from the active list must include
  four-letter connected identities on three labels. Otherwise the
  surviving endpoint after a label loss may be on an isolated pair.
  At the meeting set the number of triples need only be bounded.
- With a lost label z, the carrier spans the first and last z gates.
  Its intermediate emitted gates must avoid z. Discarding the less
  likely single-particle path costs at most the square root of the
  corresponding losing mass. The tail estimate uses the retaining
  mass only after this exclusion. The suffix experiment and the
  unfolded carrier have different starting slots.
- In the path-pair count the second path may have additional
  intersections. Stopping at the first new intersection on the
  first path produces internally disjoint arcs. The longer arc
  contains a full segment with two rises and two falls.
- String transpositions are involutions. The conjugation in each
  gap depends on the change in its selected prefix. Total degree
  on selected vertices stays bounded until recoloring. At the final
  word count two paths using distinct continuation vertices, even
  if some individual degrees have increased.
- Empty and degree-two singleton cases, odd lengths, length two,
  and minimal four-gate triples are separate. Canonicalization
  occurs on bounded blocks or on a selected cycle with a polynomial
  inverse count. No route through a single full-word hub is used.
- The prototype scripts for diagnostics may spend substantial time
  enumerating pairs, tape choices or levels. Only pair_step is the
  actual dyadic update. No experimental result establishes the
  asymptotic comparison constants or a practical stopping rule.
