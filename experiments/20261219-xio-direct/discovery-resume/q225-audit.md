# Q225 independent review

21 December 2026 on 146675c with direct drafts.
[Q225](../narrow-transfer.md), [binary arcs](arc-issuer.md),
[Q220](../arc-balls.md). **No blocking error found**, including
the bound from the prescribed starts and the bypass. Proof
review only, no experiments. This concerns the mathematical
ideal minimal graph before any printing.

* With rightmost first, (0 2)(0 1)=(0 1 2). The X_1,X_4
  toggles turn the two zero tests for the left swap into
  positive controls. In the dirty cascade the two values of
  the last carried bit differ by the product of all d+2
  controls, and both cascades uncompute. The register count
  is 3d+5<=n. The two interchanged NOTs commute with each
  other but not with T: conjugating its (3 4) pair by X_1
  gives (2 5), and conjugating (0 1) by X_4 gives (4 5).
  Thus in either fixed slot ordering the two active histories
  differ already at the first differing optional bit. Their
  masks have Hamming distance four, so the Q220 route costs
  <=2s+6, not a path using a particular lucky site scan.
* The final D-bit suffix gives P S_A in displayed order.
  The conjugacy equation for completion is therefore exactly
  the one in Section 2. At x equal to the basis vector of a
  differing column, choose y=1^d+A x. One sheared conjugate
  acts there by C_low^(-1) T C_low and the other by T.
  These differ, for example on 2. No prefix independence or
  untargeted high bit is required. With k unfixed suffix bits
  there are still at most one completion among 2^k choices
  per fixed prefix.
* Active legal mirror flips fix the entire history, not
  just B. In the component described by Q220 the unused mask
  is free even after imposing the specified active history.
  The center is the only possible exit from A0 and always
  exits on a successful flip. Hence (225.2) is exact.
  Dividing the indicator Dirichlet form by its variance
  gives at most twice that ratio, as claimed.
* For the start bound, suppress transfers, retaining site
  draws and independent activation coins. On a dormant
  visit the fair toggle can instead be an independent reset,
  even on a revisit. Conditional on the sites before u,
  the k touched suffix bits are independent uniforms,
  independent of the other bits. The probability of an
  eligible attempted transfer at u is at most
  2^(-k)/(2(2m+1)). The true process agrees through its
  first attempted **successful** transfer; union bound in
  the suppressed process, not in the conditioned process.
  The time in k<D, counted before steps, has expected
  length (2m+1)/(D-k) without truncation. For k<floor(D/2)
  bound the denominator D-k by D/2 from below; on the
  remaining tail use 1. This gives exactly (225.3).
  Even the initially all-zero dormant mask and k=0 are
  covered. If the bound is e_t, A0 has mass >=1-e_t
  versus <=e_t. The parallel-refresh formula separately
  follows from the uniform successful dormant draw and the
  final refresh after the last attempted transfer.
* In the all-arcs graph move the enabled X_1 in list one
  to its disabled copy in list two, and move X_4 back in
  the same fashion. The intervening product for either
  move is a product of the two commuting NOTs or blanks;
  no later enabled gate is between endpoints. Do both in
  reverse-list order on the other arm. At intermediate
  times the two arms need not match, but the all-arcs
  test only asks that each individual edit preserve the
  action. Exactly four edits realize the indicated change
  with the centers fixed. This is not a transition in the
  minimal graph, nor a rate assertion about the enlarged one.

The proof applies to the specified optional ordering and
starts. It does not assert these particular words are outputs
of a prescribed Q134 preprocessing or give any bound for a
different algorithm on their action.
